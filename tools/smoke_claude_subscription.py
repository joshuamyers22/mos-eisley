"""Native Claude protocol/control fixture, with synthetic API auth and loopback only."""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import os
import tempfile
import threading
from collections.abc import Callable
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch

from pydantic import JsonValue, TypeAdapter

from mos_eisley.core.protocol import JsonSchemaOutput, ModelRequest, TextBlock, Turn
from mos_eisley.providers import claude_subscription as adapter
from mos_eisley.providers import codex_subscription as native


async def qualify(
    client: Path, *, limit: int = 8192, response: str = "complete"
) -> dict[str, JsonValue]:
    expected_failure = {
        "complete": None,
        "over_budget": "output_ceiling",
        "truncated_json": "malformed_events",
    }[response]
    observed: dict[str, JsonValue] = {
        "requests": 0,
        "auth_is_fixture": False,
        "limit": limit,
        "response": response,
    }

    class Fixture(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: object) -> None:
            pass

        def do_POST(self) -> None:
            count = observed["requests"]
            assert isinstance(count, int)
            observed["requests"] = count + 1
            auth = (
                self.headers.get("x-api-key") == "fixture-only"
                and self.headers.get("Authorization") is None
            )
            observed["auth_is_fixture"] = auth
            size = int(self.headers.get("Content-Length", "0"))
            if (
                self.path.split("?")[0] != "/v1/messages"
                or count != 0
                or not auth
                or not 0 < size <= 1_000_000
            ):
                self.send_error(403)
                return
            request = TypeAdapter[dict[str, JsonValue]](
                dict[str, JsonValue]
            ).validate_json(self.rfile.read(size))
            observed["upstream_max_tokens"] = request.get("max_tokens")
            observed["requested_limit_preserved"] = request.get("max_tokens") == limit
            observed["empty_tool_inventory"] = request.get("tools", []) == []
            observed["requested_model_preserved"] = (
                request.get("model") == "claude-sonnet-5"
            )
            config = request.get("output_config")
            observed["requested_effort_preserved"] = (
                isinstance(config, dict) and config.get("effort") == "high"
            )
            message: dict[str, JsonValue] = {
                "id": "msg_fixture",
                "type": "message",
                "role": "assistant",
                "model": "claude-sonnet-5",
                "content": [],
                "stop_reason": None,
                "stop_sequence": None,
                "usage": {
                    "input_tokens": 20,
                    "output_tokens": 0,
                    "cache_read_input_tokens": 0,
                    "cache_creation_input_tokens": 0,
                },
            }
            events: list[dict[str, JsonValue]] = [
                {"type": "message_start", "message": message},
                {
                    "type": "content_block_start",
                    "index": 0,
                    "content_block": {"type": "text", "text": ""},
                },
                {
                    "type": "content_block_delta",
                    "index": 0,
                    "delta": {
                        "type": "text_delta",
                        "text": '{"ok":'
                        if response == "truncated_json"
                        else "Offline fixture response",
                    },
                },
                {"type": "content_block_stop", "index": 0},
                {
                    "type": "message_delta",
                    "delta": {"stop_reason": "end_turn", "stop_sequence": None},
                    "usage": {
                        "output_tokens": limit + 1 if response == "over_budget" else 5
                    },
                },
                {"type": "message_stop"},
            ]
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.end_headers()
            self.wfile.write(
                "".join(
                    "event: "
                    + str(event["type"])
                    + "\ndata: "
                    + json.dumps(event)
                    + "\n\n"
                    for event in events
                ).encode()
            )

    server = ThreadingHTTPServer(("127.0.0.1", 0), Fixture)
    worker = threading.Thread(target=server.serve_forever, daemon=True)
    worker.start()
    original = native.invoke

    async def fixture_invoke(
        executable: Path,
        arguments: tuple[str, ...],
        cwd: Path,
        *,
        data: bytes = b"",
        timeout: float = 15,
        output_limit: int = native.MAX_EVENTS,
        stdout_observer: Callable[[bytes, int], None] | None = None,
        claude_max_output_tokens: int | None = None,
    ) -> tuple[int, bytes, bytes]:
        if arguments == ("auth", "status"):
            return (
                0,
                b'{"loggedIn":true,"authMethod":"claude.ai","apiProvider":"firstParty"}',
                b"",
            )
        code, raw, diagnostic = await original(
            executable,
            arguments,
            cwd,
            data=data,
            timeout=timeout,
            output_limit=output_limit,
            stdout_observer=stdout_observer,
            claude_max_output_tokens=claude_max_output_tokens,
        )
        # On failure report event types/keys only, never native text or headers.
        if code != 0:
            observed["native_exit"] = code
        kinds: list[JsonValue] = []
        subtypes: list[JsonValue] = []
        for line in raw.splitlines():
            try:
                event = json.loads(line)
                kinds.append(str(event.get("type")))
                if event.get("type") == "system":
                    subtypes.append(str(event.get("subtype")))
                if event.get("subtype") == "commands_changed":
                    observed["command_event_keys"] = sorted(event)
                    observed["command_inventory_empty"] = event.get("commands") == []
            except ValueError:
                pass
        observed["event_types"] = kinds
        observed["system_subtypes"] = subtypes
        return code, raw, diagnostic

    try:
        with (
            tempfile.TemporaryDirectory(prefix="mos-claude-contract-") as directory,
            patch.dict(
                os.environ,
                {
                    "HOME": directory,
                    "CLAUDE_CONFIG_DIR": str(Path(directory) / "config"),
                    "PATH": os.defpath,
                    "ANTHROPIC_API_KEY": "fixture-only",
                    "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{server.server_port}",
                    "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
                    "DISABLE_AUTOUPDATER": "1",
                },
                clear=True,
            ),
            patch.object(
                native,
                "CLIENT_ENVIRONMENT",
                native.CLIENT_ENVIRONMENT
                | {
                    "ANTHROPIC_API_KEY",
                    "ANTHROPIC_BASE_URL",
                    "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC",
                    "DISABLE_AUTOUPDATER",
                    "CLAUDE_CONFIG_DIR",
                },
            ),
            patch.object(adapter, "invoke", fixture_invoke),
        ):
            client_adapter = adapter.ClaudeSubscriptionClient(
                client,
                Path(directory) / "attempt",
                allow_data_transfer=True,
                allow_subscription_usage=True,
                timeout=30,
            )
            request = ModelRequest(
                provider=adapter.PROVIDER,
                model="claude-sonnet-5",
                effort="high",
                turns=(
                    Turn(
                        role="user",
                        blocks=(TextBlock(text="Offline fixture request"),),
                    ),
                ),
                max_output=4000,
                max_output_tokens=limit,
                response_format=JsonSchemaOutput(
                    name="fixture",
                    json_schema={
                        "type": "object",
                        "properties": {"ok": {"type": "boolean"}},
                        "required": ["ok"],
                        "additionalProperties": False,
                    },
                )
                if response == "truncated_json"
                else None,
            )
            try:
                result = await client_adapter.complete(request)
            except adapter.ClaudeProtocolError as error:
                observed["failure_reason"] = error.reason
                if expected_failure != error.reason:
                    raise
                observed["expected_outcome"] = not (
                    Path(directory) / "attempt/completion.json"
                ).exists()
            else:
                observed["expected_outcome"] = (
                    expected_failure is None and result.stop_reason == "end_turn"
                )
        checks = (
            "auth_is_fixture",
            "empty_tool_inventory",
            "requested_model_preserved",
            "requested_effort_preserved",
            "requested_limit_preserved",
            "expected_outcome",
        )
        if observed["requests"] != 1 or not all(observed.get(key) for key in checks):
            raise ValueError("Claude native fixture assertions failed")
        return observed
    except Exception:
        print(json.dumps(observed))
        raise
    finally:
        server.shutdown()
        server.server_close()
        worker.join(timeout=2)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client", required=True, type=Path)
    args = parser.parse_args()
    client = native.select_client(args.client)

    async def suite() -> list[dict[str, JsonValue]]:
        return [
            await qualify(client, limit=limit, response=response)
            for limit, response in (
                (1024, "complete"),
                (8192, "complete"),
                (1024, "over_budget"),
                (1024, "truncated_json"),
            )
        ]

    print(
        json.dumps(
            {
                "client_sha256": hashlib.sha256(client.read_bytes()).hexdigest(),
                "fixture_only": True,
                "cases": asyncio.run(suite()),
            }
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
