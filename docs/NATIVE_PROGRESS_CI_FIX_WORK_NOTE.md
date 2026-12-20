# PR #399 native-progress CI diagnosis

- Status: matching race corrected; host gate passed; exact-head CI pending
- Owner: Joshua Myers; operator: Codex
- Starting revision: `4872208bd50819dbc5818a92d990f04eb61cd008`
- Scope: `tools/qualify_native_progress.py`, its offline tests and CI evidence

## Objective and authority

Resolve the source-job error in run `50554382139`: the offline `output_wait`
case returns exit code 2, but `failure.json` is absent. Complete affected checks
and required CI while keeping PR #399 open until fresh owner merge approval.
Existing installed rc.18, signed artifacts and closed qualification requests stay
unchanged. No credentials, provider inference, signing or release publication.

Selected guidance: repository working agreement, Python engineering guide,
agentic verification guide/loop, threat-model and work-note templates. The failure boundary is
fixture/process lifecycle correctness; request, deadline, privacy, cleanup and
no-replay assertions must remain strict.

Assets are the exact payload, native command result and private one-use receipts.
Existing client/version/authentication validation and the filtered child
environment remain the trust boundary. A closed pipe must not become permission
to drop nonempty input, a readiness refusal must not become a completed response,
and new diagnostics must not reveal native text or paths. Forced-schedule,
nonempty-write, missing-receipt redaction and replay checks cover those risks.
Only version/login-status callers omit input; both inference adapters supply
nonempty serialized payloads. No credential discovery or login is performed.

## Rubric and bounded investigation

1. Distinguish early CLI/preflight refusal from an actual timed-out dispatch.
2. Reproduce the cause with synthetic fixtures or fault injection and preserve
   bounded stage metadata without exposing arbitrary process output.
3. Fix the demonstrated cause without adding inference retries or wider limits.
4. Pass focused regression checks, the host gate and exact-head required CI.
5. Retain the original failure and disclose uncertainty; leave auto-merge off.

Budget: one initial offline Linux reproduction batch (at most eight probes),
targeted fault checks, one implementation pass and one normal combined gate/CI
cycle; investigate new failures before any additional cycle. No live calls.

## Initial evidence

The old source job runs 3975 tests with 17 skips and one error. The dependent
quality job fails; twelve other checks pass. The affected five-test module passes
locally, which does not explain the CI failure. The probe discards captured CLI
output and assumes any code-2 result has a failure receipt; the CLI also returns
2 for earlier validation/storage/preflight failures. The retained log does not
establish which earlier stage failed. Diagnose before assigning a timing cause.

## Reproduction and correction

The first offline Linux probe uses a Docker tmpfs whose ACL queries return
`EOPNOTSUPP`. It refuses storage admission before creating an attempt. That is a
separate environmental refusal, not evidence that the CI runner had that cause.
Seven subsequent probes on a disposable Linux volume with supported ACL queries
pass all six cases without forced scheduling; repeated passes do not explain the
historical failure.

A deterministic scheduler test waits for an actual successful status child to
exit before returning from process creation. The old runner then writes empty
input and calls `drain()` on the closed pipe. Asyncio raises a connection error;
the runner classifies it as `exchange`. Claude readiness runs before the
native-dispatch exception handler, so this refusal leaves `request.json` but no
`dispatch.json` or `failure.json`. A full CLI wrapper forces that scheduling only
for `output_wait --version`: `silent` and its replay check pass, then the exact
missing `output_wait/failure.json` symptom occurs before dispatch.

The shared runner now skips both write and drain for empty input, closes stdin
and collects the command result. Nonempty payloads still require a successful
drain and still refuse a closed pipe. No exception is suppressed, deadline or
cleanup widened, or provider invocation repeated. `stdin_drained` remains false
when no drain was necessary. The same full CLI scheduling fixture subsequently
passes all six wait cases and no-replay checks.

The probe now turns a missing failure receipt into a bounded error containing
only the fixed case, return code and request/dispatch/event/completion presence
flags. It preserves the failed case rather than manufacturing evidence or
repeating dispatch. Three admission/preflight/dispatch fault variants verify
those flags and exclusion of synthetic output and paths.

Two transport regressions force successful child exit before runner resumption:
empty input succeeds, while nonempty input still raises `exchange` with cleanup.
The positive regression fails on the original code and passes after the fix.
The original CI log discarded receipt inventory and CLI output; this demonstrates
a matching causal path, not forensic proof of that historical process schedule.

## Verification and remaining work

Focused Ruff/format and frozen-environment Pyright pass. The first direct
Pyright invocation lacked the project interpreter; the repository's `uv run
--frozen` invocation resolves the existing locked environment without a code or
dependency change. The initial broader process tests cannot inspect `ps` in the
sandbox; their host rerun retains the actual cleanup assertions.

The host focused suite passes all 70 tests, including process cleanup inspection.
The offline Linux source overlay passes eight targeted regressions/qualification
tests; the pinned base image is not rebuilt or retagged. The full host source
suite passes 3978 tests run/17 skipped with 86% coverage. Installed-wheel validation
passes 2942 tests run/13 skipped. `make check` exits 0 with full lint/format/typing,
export, build and smoke checks passing; skips are not passing qualification cases.
Exact-head CI is pending publication of this correction. Original failures remain
retained. There is no new
provider, credential, signing or publication authority, and PR #399 remains open
with auto-merge disabled. This source fix does not change the signed rc.18
artifact or rewrite its closed qualification evidence; using the correction in a
later installed candidate requires separate delivery/signing and qualification.
