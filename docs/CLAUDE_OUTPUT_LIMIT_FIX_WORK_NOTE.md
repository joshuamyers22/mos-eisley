# Trusted Claude native output limit and rc.18 candidate

- Status: implementation, pinned-client fixture and combined gate pass; owner
  review and protected rc.18 signing pending
- Owner: Joshua Myers; operator: Codex
- Started: 2026-12-18; review by: 2027-01-18
- Baseline: GitHub main `3726ddb7c5242b3c676b184ce4be485b5a191366`
- Risk: material native-process control/authorization boundary

## Objective and authority

The owner requests trusted per-request propagation of the admitted output cap,
existing response checks retained, pinned-client conformance tests and a new
signed candidate before another workflow qualification. Implement a bounded
Claude-only integer control, not arbitrary environment forwarding. No old workflow,
uncertain slot or approval is resumed. No signing key is read locally, protection
bypassed or public/stable release published under this implementation task.

Selected guidance: repository agreement, Python engineering, bounded verification
guide/loop and threat-model/work-note templates. Source, tests and current release
workflow are inspected before implementation. The observed rc.17 failure was
9,821 reported output tokens against 8,192; local admission/refusal existed but
the native generation control was absent.

## Rubric and limits

Blocking requirements: explicit valid request cap before dispatch; exact child
value wins over ambient exports; no general credential/routing environment port;
no per-call leakage; Codex unchanged; original response/schema/token/cancellation/
usage checks preserved. Record the admitted/emitted value in content-free receipts.

Verification: focused adapter/real-child boundary tests; actual pinned 2.1.283
loopback fixture observes upstream max_tokens with synthetic API credentials and
isolated home/config; completion, over-budget and truncation refusal; combined
`make check`, dependency audit, exact signed-candidate installed checks. Fixture
networking is local only and cannot establish subscription billing, real-provider
reliability or aggregate native-retry spending. Conformance and signing results
are recorded separately from implementation. No new live workflow is authorized.

Budget/stopping: one coherent implementation and one correction pass before full
gate, bounded native fixture commands, one final combined gate plus affected
corrections. Stop on an unresolved authority/egress/control defect; do not weaken
the ceiling or fabricate signing/qualification evidence. Environment approval or
missing custody is handled only after exact candidate preparation is reviewable.

## Threat cases and rollback

Reject missing/bool/string/zero/negative/oversized cap before native dispatch.
Overwrite only the trusted Claude cap in a fresh child environment; unrelated
ambient secrets, endpoints, proxies, thinking and retry controls remain filtered.
No process-global environment mutation. Readiness helpers get no generation
override. Test concurrent requests and later Codex/status calls for leakage.
Keep post-response overage, malformed/truncated output and no-replay failures.

Rollback uses the prior signed reader only within the existing storage-epoch
contract; retain immutable rc.17 and all failed evidence. No local rewrite of
old receipts, signed bytes, grants, usage, operator authentication or defaults.

## Implementation and conformance evidence

`ClaudeSubscriptionClient.complete` refuses a missing or invalid token cap before
authentication/attempt creation, and passes the admitted integer through the typed
native invocation parameter. Only this parameter can add the generation-control
variable to the freshly filtered child environment. Direct Claude `subscription
ask` explicitly selects its registry ceiling; authorized sessions retain their
request's narrower cap. Codex and readiness calls retain the filtered default.

`tests/test_claude_output_limit.py` covers invalid admission, exact emitted values
and receipts, concurrent child environments, ambient injection/leakage, and
post-response overage. Existing Claude tests plus these tests pass (30 tests).
Focused Ruff and Pyright pass, including the native fixture tool.

Pinned client: 2.1.283, SHA-256
`d8cb1e5c79684cc12a8bfc813e3a2073406921b6245744b3009be3ab5651d21e`.
Command: `uv run --frozen python tools/smoke_claude_subscription.py --client
/Users/josh/.local/share/claude/versions/2.1.283`. Four cases pass, each with exactly
one `/v1/messages` request using synthetic API authentication, empty tools, exact
model and high effort. Upstream `max_tokens` is exactly 1024 and 8192 for successful
cases; reported usage 1025 at cap 1024 is refused as `output_ceiling`; partial JSON
is refused as `malformed_events` without a completion receipt. This verifies
native-client control propagation, not a live subscription or memory workflow.
Home/config are temporary, environment is cleared, and production routing/auth
allowlists are unchanged. Only the fixture patches its own routing allowlist.

Six earlier isolated diagnostic fixture invocations each observed exact cap 1024
but stopped on the existing unknown-event guard: pinned native startup emitted
`commands_changed` with an empty list. Removing fixture-only bare mode, precreating
config, and simple mode did not remove it. No provider inference occurred. The
production compatibility correction admits only that exact five-field event,
after initialization, with matching session, bounded nonempty UUID, empty commands
and a shared 4096-event progress limit. Tests refuse altered fields, nonempty
commands, session mismatch, bad UUIDs, pre-init/post-result order and flooding;
post-response overage still fails. Unknown-event and other response checks remain.

The native fixture results are an engineering check, not workflow qualification.
No rc.17 campaign, failed slot, grant or signed artifact was reopened or edited.
Version metadata and the lockfile project entry advance to rc.18 without changing
the selected dependency graph. Signing must use the existing protected GitHub
`application-release` environment; publication has a separate owner gate.

## Final local verification

- `MOS_REQUIRE_TMUX=1 make check`: passed once for the combined frozen batch.
  Ruff, formatting and strict Pyright pass; 3975 source tests pass (17 skips),
  coverage is 86%, export verification and wheel/source builds pass; fresh
  installed-wheel smoke passes 2939 tests (13 skips).
- `make audit`: locked runtime audit passes, with no known vulnerabilities or
  adverse project statuses across 54 packages.
- `make container`: passes Docker build/help, isolation, review, approval,
  conformance, probe, runtime-evidence, campaign/runner/launch, local-child and
  coding-child checks, including both storage backends and cancellation cleanup.
  An initial attempt could not locate Docker after an overly narrow PATH; the
  corrected invocation includes `/usr/local/bin`, without changing source.
- Independent installed-wheel check uses isolated Python, verifies package
  location/version and exact hashes of all three affected runtime files against
  the frozen source, then passes all six new boundary tests. The side check first
  corrected its raw-versus-normalized metadata-version assumption; runtime
  contents required no correction.
- A synthetic CLI fixture outside the active project passes `subscription ask`:
  ambient cap 7 is replaced by registered cap 8192, both receipts record 8192,
  and completion is admitted. A fixture placed inside the active project is
  refused before attempt creation, preserving executable-selection policy.

Only documentation/index updates follow the frozen implementation gate; no
runtime, test, lockfile or conformance-tool change follows it. Disposable gate
logs and content-free file-hash records remain under ignored `.work/`.

## Review and candidate boundary

This operator's technical review is not independent security/release approval.
Repository `AGENTS.md` requires accountable review beyond the agent's assessment;
the exact PR/source requires owner disposition before dependent release work.
Normal CI, protected mainline merge, immutable matching tag and protected signing
remain required. Standard `Release` preparation and publication jobs both use
`application-release`; publication is a later job and must remain unapproved.
The separate `application-release-publication` environment belongs to the rc.16
recovery workflow, not a new rc.18 signing path. No protection is changed.

A signed rc.18 artifact does not yet exist at this checkpoint. Do not prepare a
live request against these source/wheel checks or claim R17-MEMORY-WORKFLOW or
R16-02 complete. Bind the next preparation to the actual signed candidate,
installed checks, native readiness, environment and fresh invocation authority.
