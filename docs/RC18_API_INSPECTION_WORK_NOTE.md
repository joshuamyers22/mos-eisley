# rc.18 API inspection preparation work note

- Status: separate approvals complete; scoped installed inspection passed and requests closed
- Owner: Joshua Myers; operator: Codex
- Started: 2026-12-19 UTC; review by 2027-01-19
- Base: merged PR #397, `1b0b4cd4cb55090a732161a0b870800ddf44692a`
- Frozen application: signed rc.18 source `271f897`, epoch 2
- Branch: `qualify/rc18-api-inspect`

## Objective, authority and bounds

After normal owner-reviewed evidence merge, prepare `R17-API-INSPECT`. No API
inference is authorized. Actual credential readiness and a fresh spend-scoped
approval must precede it. Preserve closed native scopes, deferred platform gates,
broader egress gaps and the publication hold. Selected guidance: repository
AGENTS, Python engineering guide, agentic verification guide/loop, threat-model
and work-note templates, live repository inspection owner review/threat model,
and existing CLI/readiness/spending/repository-reader implementation and tests.

This is high-risk preparation across credential, spending and provider boundaries,
not a product change or study workflow. Budget: one provider-free preparation
pass, focused request/source/fixture guards, two installed refusal controls under
inherited network denial, and one bounded diagnostic/correction extension when
their expected-message assertion fails. No actual provider access, credential
entry, active ledger, inference, login/security changes or publication.

## Predecessor closeout

PR #397 at `4b616f046c697325ada748468117164a13e6b8d5` receives explicit accountable
owner evidence approval, including the disclosed audit correction and retained
gaps, conditional on checks. All 14 exact-head checks pass. The full host
`make check` exits 0: 3975 source tests run/17 skipped, 2939 wheel tests run/13
skipped, coverage 86%, lint/format/typing/export/build/smoke passing. CI source
and wheel counts agree. Normal protected squash merge is `1b0b4cd`, at
2026-12-19T20:37:13Z; the merged tree equals the approved tree. No self-authored
approval or protection bypass. No rc.18 release exists at verification.

## Provider-free preparation evidence

The separate worktree preserves the prior evidence branch/private scopes. Its
first locked environment setup is blocked by sandbox DNS for the pinned build
dependency; the same locked setup succeeds with authorized host network access.
No dependency/version change occurs.

The existing supported owner-Terminal `OPENAI_API_KEY` reference is copied as
metadata only; no Keychain access, native authentication reuse or secret provision.
The typed schema-2 policy proposal remains expired, approved spend zero, no ledger.
Current public model documentation supports input/output rates and medium effort;
the conservative cache-write value remains a proposal pending final price review.

Source tracing identifies the installed chat interface's explicit `/inspect`
authority path; ordinary `mos exec` submission is unsuitable. A fresh synthetic
workspace has only disposable source/tests and synthetic excluded canaries. Three
reader positive controls and four hidden/private/path-escape refusals pass.

Six strict metadata request/approval guards pass, including no credential prompt
or client startup without approval. Two source admission tests confirm missing
metadata consent before credential/SDK access and expired policy before ledger/
SDK access. Formatting/lint of the private controller/preparation/tests pass.
Artifact/runtime preflight verifies all 419 source files and the frozen native
hash. Metadata request and controller/launcher/environment/reference hashes are
bound in [preparation evidence](qualification/rc18/api-inspect-preparation.json).

The first installed refusal fixture stops without a pass: it expects the raw
source error, while the signed standalone emits only a sanitized generic
ValueError validation diagnostic. Its stopped scope is retained. Two fresh bounded
diagnostic probes reproduce generic exit-2 refusals under inherited network
denial and no key. These are coarse installed validation observations only; the
specific source branches are separately tested. No inference or real request is
retried, no product/controller change is needed and no absent API/parser error
counts as policy-specific qualification. Private diagnostic hashes are retained.

## Current handoff

See [request/preparation review](RC18_API_INSPECTION_PREPARATION.md). The exact
metadata-only request is ready for a separate owner decision permitting Terminal
credential entry and one model-ID lookup, with no generation/spend authority.
Its launcher is not opened, approval/live root absent and credential readiness
pending. The inspection plan intentionally lacks a current readiness receipt,
final controller/request digest, active policy and ledger. After readiness passes,
freeze those fields and obtain fresh exact inference/spend approval.

All API provider requests, credential accesses and grants remain zero. These
follow-up preparation documents are local, uncommitted and unpublished. The full
repository gate above belongs to the merged evidence revision, not this later
preparation batch; focused checks and read-only preflight validate this batch.
Normal review/checks remain required before any later evidence publication.

## Owner-approved metadata readiness

The owner separately approves the exact one-GET request and confirms a key is
ready for Terminal. Operator-recorded approval is 20:56:27.738136–21:56:27.738136 UTC
on 2026-12-19. The key is entered directly in the owner Terminal, never captured
by tool output or stored. At 20:57:39.061969Z one installed SDK 3.40.0 model lookup
returns `gpt-5.6-luna` visible. The 90-second controller limit is met; no prompt,
generation, retries or spend authority. Receipt and closure hashes match; the
metadata scope closes. See [result](qualification/rc18/api-readiness-result.json).

The owner asks to complete a fresh spend-scoped approval before inference. The
next bounded slice prepares a separate trusted controller and exact request,
one source-only fake-SDK conformance attempt plus one correction if required,
focused guards and read-only artifact/policy/ledger preflight. No actual inference
or credential entry is permitted before this second exact owner approval.

Six inference guards pass, including cap/route/claim substitution, authority
separation, exact current consent and refusal before key/client startup without
approval. The first source fixture stops at parser rejection of `chat --session-id`;
no SDK or provider call occurs. Correct the controller to use supported chat
arguments and require exactly one application-generated session in the fresh
storage root. Preserve that failed fixture and its correction record. A new
fake-SDK fixture under inherited network denial passes two responses/counts,
four tool calls exercising list/search/read and cold resume with zero calls.
Both model/ledger behavior and source-reference checks pass. This is source-lane
synthetic evidence, not installed positive API qualification or actual spend.

The final controller matches the passing fixture. A fresh proposed schema-2
policy and empty proposed $1 ledger are created only to bind a concrete request;
owner-approved spend remains zero and no inference root/approval exists. The
policy/readiness window ends at 21:57:39.061969 UTC. Exact request
`7c8c99f59ae50b4ef0bdf634aeed25c9646528176d4c84ec47617b13c2c5e5de`
passes read-only preflight, binding the receipt, model/effort, host/artifact,
fixture, environment, policy/ledger identity and controllers. See
[request](RC18_API_INSPECTION_REQUESTS.md) and
[record](qualification/rc18/api-inspection-request-preparation.json).

The request declares aggregate-only live tool accounting, absent full per-tool
transcript, existing egress gaps and unverified invoice/token-count fees. It needs
fresh explicit acceptance of the proposed $1/$0.10 limits, input-count/data transfer,
same credential reference and retained gaps. No second Terminal/key prompt opens
before that decision. Publication, broader R16-02 closure and any old scope reuse
remain held.

## Fresh spend approval and installed execution

The owner explicitly approves the separate exact inference request and all stated
transfer, same-credential, caps, pricing/invoice and trace/egress-gap terms. Approval
is recorded at 2026-12-19T21:11:19.929494Z, expiring 21:57:39.061969Z. The owner
re-enters the same API reference directly in Terminal. No key is retained.

The installed application completes the explicit memory-off inspection: two
model responses/counts and four repository tool calls within the 5/5/6 limits.
Two entries settle for 624 micro-USD ($0.000624) total on the local ledger, zero
unresolved entries, no operator retry/repair/fallback. Input/output usage is
1087/338 tokens aggregate. Source references and the answer's explanation of the
zero-denominator exception/missing test are checked against the synthetic fixture.
The app generates exactly one fresh SQLite session. Cold resume preserves state,
ledger and receipt inventory without another dispatch.

The controller closes the scope. A separate read-only audit rechecks all receipts,
policy/ledger amounts and source/fixture/harness bindings; both inspection/resume
PIDs are independently absent, and all 419 installed source files still match.
The result and review-closure hashes match. No additional provider request or
report-checker correction is needed in this final audit. See
[execution review](RC18_API_INSPECTION_REVIEW.md) and
[machine evidence](qualification/rc18/api-inspection-result.json).

Metadata and inference are separately approved and closed; unspent local balance
and unused model slots are not reusable. This completes only the named local API
inspection profile. The actual invoice/token-count fees, full per-tool live trace,
broader egress/account identity, direct review and deferred-platform cases remain
unqualified. R16-02 remains open and publication held. These new records remain
local and require normal accountable evidence review/checks before publication.

## Evidence review and merge preparation

The owner requests a commit/PR, required CI and accountable owner review, then
normal merge of these twelve API evidence/index documents. After merge, prepare
`R17-DIRECT-REVIEW` without provider access, binding the current proposed roster,
custody/launch requirements and spend limits. Publication stays held and every
completed metadata/native/inference scope remains closed.

Select the adversarial review playbook/template in addition to the prior Python,
verification-loop, threat-model and work-note guidance. Budget: one retained
evidence audit, one repository `make check`, required exact-head CI and an
accountable owner disposition; no further credential/provider access or release
actions. Compare against current main `1b0b4cd`; product/runtime/tests are unchanged.

The retained audit confirms both exact approvals, receipt/closure bindings,
readiness-before-inference ordering, two settled responses/four tools, 624
micro-USD local charge with zero unresolved entries, cold-resume evidence and
unchanged ledger/controller bindings. Both completed CLI PIDs remain absent.
Generic standalone validation refusals and the unsupported source-fixture
session-ID correction remain disclosed and are not live qualification passes.
No blocking finding remains in this operator review; it is not independent
human approval. Host `make check` is started; final outcome and exact-head CI are
recorded in the PR before normal merge. Owner review of the concrete revision is
still required. No self-authored GitHub approval or protection bypass is used.

The host gate passes: 3975 source tests run (17 skipped), 2939 installed-wheel
tests run (13 skipped), 86% coverage, lint/format/typing/export/build/smoke, exit 0.
The initial evidence commit `e6066eb` triggers three generic API-key findings on
SHA-256 metadata fields. Each value is checked against the retained reference
document or controller file and matches exactly. No credential value is present
in those fields. Following the existing `.gitleaksignore` convention, add only
the three exact introducing-commit/file/rule/line fingerprints. Retain the failed
scan and private metadata-only review. Evidence revision `4872208` has thirteen documents/
metadata files, including these narrow historical exceptions; no broad rule or
product code changes. Required secret scanning and all exact-head CI must pass
on the corrected revision before owner-reviewed normal merge. The full host gate
above covers the unchanged product/evidence batch; later changes are only this
exception list and work-note disclosure, checked by whitespace/link/binding
validation and exact-head CI.

## Owner hold and requested CI correction

The owner explicitly keeps PR #399 open for further review at `4872208`; no
merge approval or auto-merge is enabled. Its exact-head CI subsequently fails the
offline native-progress probe: one error among 3975 source tests/17 skipped,
with twelve other checks passing and the dependent quality check failing.
The locally passing five-test module does not resolve that failure.

The owner separately requests diagnosis, correction, affected checks and complete
required CI, while retaining the review hold. This extends the PR beyond the
original documentation-only evidence batch. The source correction, deterministic
before/after reproducer, unchanged nonempty-input refusal and bounded probe
diagnostics are documented in the [CI fix work note](NATIVE_PROGRESS_CI_FIX_WORK_NOTE.md).
The old CI log cannot prove its exact scheduling history; the matching readiness
race is reproduced through the full CLI and corrected without widening limits or
repeating provider inference. A fresh host combined gate and exact-head CI cover
this extended batch. Original signed rc.18 and its closed evidence remain
unchanged, and publication/merge remain held.
