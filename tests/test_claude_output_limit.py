"""Admitted Claude limits reach only the intended native child process."""

from __future__ import annotations

import asyncio
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from typing import cast
from unittest.mock import AsyncMock, patch

from pydantic import JsonValue
from test_claude_subscription import encoded, events, request

from mos_eisley.core.ports import ProviderError
from mos_eisley.providers import claude_subscription as claude
from mos_eisley.providers.codex_subscription import invoke


class ClaudeOutputAdmissionTests(unittest.IsolatedAsyncioTestCase):
    def test_empty_command_metadata_preserves_response_checks(self) -> None:
        event: dict[str, JsonValue] = {
            "type": "system",
            "subtype": "commands_changed",
            "session_id": "fixture-session",
            "uuid": "fixture-command-event",
            "commands": [],
        }
        value = events()
        value.insert(1, event)
        self.assertEqual(claude.parse_result(encoded(value), request()).usage.output, 3)
        mutations: tuple[dict[str, JsonValue], ...] = (
            {"commands": ["synthetic-command"]},
            {"commands": None},
            {"session_id": "other-session"},
            {"uuid": ""},
            {"uuid": "x" * 201},
            {"uuid": True},
            {"unexpected": "field"},
        )
        for changes in mutations:
            with self.subTest(changes=changes):
                invalid = events()
                invalid.insert(1, {**event, **changes})
                with self.assertRaises(claude.ClaudeProtocolError):
                    claude.parse_result(encoded(invalid), request())
        for value in (
            [event, *events()],
            [*events(), event],
            [events()[0], *([event] * 4097), *events()[1:]],
        ):
            with self.assertRaises(claude.ClaudeProtocolError):
                claude.parse_result(encoded(value), request())
        with self.assertRaises(claude.ClaudeProtocolError) as caught:
            claude.parse_result(
                encoded([events()[0], event, *events()[1:]]),
                request().model_copy(update={"max_output_tokens": 2}),
            )
        self.assertEqual(caught.exception.reason, "output_ceiling")

    async def test_exact_request_limit_is_forwarded_and_receipted(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for limit in (1, 1024, 8192):
                with self.subTest(limit=limit):
                    attempt = root / str(limit)
                    client = claude.ClaudeSubscriptionClient(
                        root / "fixture-client",
                        attempt,
                        allow_data_transfer=True,
                        allow_subscription_usage=True,
                    )
                    with (
                        patch.object(
                            claude,
                            "status",
                            AsyncMock(
                                return_value={
                                    "client_version_supported": True,
                                    "subscription_signed_in": True,
                                }
                            ),
                        ),
                        patch.object(
                            claude,
                            "invoke",
                            AsyncMock(return_value=(1, b"synthetic refusal", b"")),
                        ) as native,
                        self.assertRaises(ProviderError),
                    ):
                        await client.complete(
                            request().model_copy(update={"max_output_tokens": limit})
                        )
                    self.assertEqual(native.await_count, 1)
                    self.assertEqual(
                        native.call_args.kwargs["claude_max_output_tokens"], limit
                    )
                    for name in ("request.json", "dispatch.json"):
                        receipt = json.loads((attempt / name).read_text())
                        self.assertEqual(receipt["native_max_output_tokens"], limit)
                    self.assertFalse((attempt / "completion.json").exists())

    async def test_invalid_or_missing_limit_refuses_before_auth_or_dispatch(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for value in (None, True, False, 0, -1, 8193, "8192", "1\nINJECT=x"):
                with self.subTest(value=value):
                    client = claude.ClaudeSubscriptionClient(
                        root / "unused",
                        root / "uncreated-attempt",
                        allow_data_transfer=True,
                        allow_subscription_usage=True,
                    )
                    with (
                        patch.object(claude, "status", AsyncMock()) as status,
                        patch.object(claude, "invoke", AsyncMock()) as native,
                        self.assertRaises(ProviderError),
                    ):
                        await client.complete(
                            request().model_copy(update={"max_output_tokens": value})
                        )
                    status.assert_not_awaited()
                    native.assert_not_awaited()
                    self.assertFalse((root / "uncreated-attempt").exists())

    async def test_native_over_budget_answer_remains_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            client = claude.ClaudeSubscriptionClient(
                root / "unused",
                root / "attempt",
                allow_data_transfer=True,
                allow_subscription_usage=True,
            )
            with (
                patch.object(
                    claude,
                    "status",
                    AsyncMock(
                        return_value={
                            "client_version_supported": True,
                            "subscription_signed_in": True,
                        }
                    ),
                ),
                patch.object(
                    claude,
                    "invoke",
                    AsyncMock(return_value=(0, encoded(events()), b"")),
                ),
                self.assertRaises(claude.ClaudeProtocolError) as raised,
            ):
                await client.complete(
                    request().model_copy(update={"max_output_tokens": 2})
                )
            self.assertEqual(raised.exception.reason, "output_ceiling")
            self.assertFalse((root / "attempt/completion.json").exists())


@unittest.skipUnless(os.name == "posix", "owned native processes require POSIX")
class NativeLimitEnvironmentTests(unittest.IsolatedAsyncioTestCase):
    async def test_scoped_caps_override_ambient_values_without_leaking(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            child = root / "environment-fixture"
            child.write_text(
                f"#!{sys.executable}\n"
                "import json, os\n"
                "print(json.dumps({k:os.environ.get(k) for k in "
                "['CLAUDE_CODE_MAX_OUTPUT_TOKENS','MAX_THINKING_TOKENS',"
                "'CLAUDE_CODE_MAX_RETRIES','ANTHROPIC_API_KEY','ANTHROPIC_BASE_URL']}))\n"
            )
            child.chmod(0o700)
            with patch.dict(
                os.environ,
                {
                    "CLAUDE_CODE_MAX_OUTPUT_TOKENS": "999999\nINJECT=x",
                    "MAX_THINKING_TOKENS": "999999",
                    "CLAUDE_CODE_MAX_RETRIES": "15",
                    "ANTHROPIC_API_KEY": "synthetic-secret",
                    "ANTHROPIC_BASE_URL": "https://invalid.example",
                },
            ):
                results = await asyncio.gather(
                    invoke(child, (), root, claude_max_output_tokens=1024),
                    invoke(child, (), root, claude_max_output_tokens=8192),
                    invoke(child, (), root),
                )
                for (code, output, _), expected in zip(
                    results, ("1024", "8192", None), strict=True
                ):
                    self.assertEqual(code, 0)
                    body = json.loads(output)
                    self.assertEqual(
                        body.pop("CLAUDE_CODE_MAX_OUTPUT_TOKENS"), expected
                    )
                    self.assertTrue(all(value is None for value in body.values()))
                self.assertEqual(
                    os.environ["CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "999999\nINJECT=x"
                )

    async def test_invalid_override_never_spawns_a_child(self) -> None:
        with patch("asyncio.create_subprocess_exec", AsyncMock()) as spawn:
            for value in (True, False, 0, -1, 8193, 1.0, "8192", "1\nINJECT=x"):
                with self.subTest(value=value), self.assertRaises(ValueError):
                    await invoke(
                        Path("/unused"),
                        (),
                        Path("/"),
                        claude_max_output_tokens=cast(int, value),
                    )
        spawn.assert_not_awaited()
