# rc.18 local API inspection execution review

Status: **scoped installed API inspection passed; both metadata and inference
requests closed**. The owner separately approves metadata/credential readiness,
then fresh exact inference/data/spend authority. No previous native or metadata
authority is reused for generation. Publication remains held and R16-02 stays
open for remaining cases and broader gaps.

See [exact request](RC18_API_INSPECTION_REQUESTS.md),
[metadata result](qualification/rc18/api-readiness-result.json),
[inference result](qualification/rc18/api-inspection-result.json) and
[work note](RC18_API_INSPECTION_WORK_NOTE.md). New evidence remains local pending
normal review and publication/merge checks.

## Separate approvals and immutable candidate

The owner approves metadata-only request SHA-256
`745dbe7ba00760f26a917c63a13ac366758378434280d2e4add66f91e7b08f31`.
One installed model-metadata lookup returns `gpt-5.6-luna` visible at
2026-12-19T20:57:39.061969Z through SDK 3.40.0. No prompt, generation or spend
authority is transferred by that scope; it closes with a non-authorizing receipt.

Only afterward the owner approves exact inference request SHA-256
`7c8c99f59ae50b4ef0bdf634aeed25c9646528176d4c84ec47617b13c2c5e5de`, including
synthetic data/counting transfer, same owner credential reference, $1 aggregate
and $0.10 per-response local caps, pricing/invoice assumptions and retained gaps.
Operator-recorded approval is 2026-12-19 21:11:19.929494–21:57:39.061969 UTC,
within the policy/readiness window. Timestamps record operator observation, not
a signed user-message clock. The owner re-enters the same reference directly in
Terminal; no credential is taken from native login caches or retained in files,
arguments or logs.

The application remains signed `v0.1.0-rc.18`, epoch 2, source
`271f89718d36de5b4f500d35648ef87dd26483b1`, macOS 15.1 ARM64/owner UID 501.
Native executable SHA-256:
`ee3f6777d95b8003826d75318db52625b69636d2810ec75c9f70362f405ef262`.
All 419 installed source files still match. The request-bound controllers,
environment, policy and synthetic fixture remain unchanged.

## Observed installed result

The installed chat interface admits one explicit `/inspect` turn in a fresh
application-generated SQLite session with memory disabled and no memory snapshot.
The actual API profile is `gpt-5.6-luna`/medium with only the fixed read-only
`repo_list`, `repo_search` and `repo_read` tools available.

| Measure | Observed |
| --- | ---: |
| Completed model responses | 2 of at most 5 |
| Token-count operations from the pinned single-count-per-response path | 2 |
| Repository tool calls | 4 of at most 6 |
| Reported input/output tokens across responses | 1087 / 338 |
| Settled local-ledger entries | 2 |
| Local ledger charge | 624 micro-USD ($0.000624) |
| Unresolved/uncertain entries | 0 |
| Operator retries, response repairs or fallback | 0 |
| Independently absent inspection/resume CLI PIDs | 2 |

Every reservation/receipt matches its immutable policy and ledger entry. Returned
token usage and local charges stay within the approved per-response and aggregate
caps. The ledger has 999376 micro-USD unused, but the completed request is closed;
that balance or the three unused response slots grant no authority for another
call. The one-hour/600-second/per-model bounds are met.

The answer correctly identifies the synthetic function's explicit zero-denominator
`ValueError`, ordinary division behavior and absent exception test, with selected
workspace-relative line references. Named excluded canaries are absent from the
answer; the fixture files remain unchanged. This answer review is operator
verification, not a new provider review or a complete wire-content assertion.

Cold resume adds no dispatch or receipts, preserves canonical session state and
leaves the ledger unchanged. The installed controller confirms process termination;
an additional read-only audit independently confirms both CLI PIDs absent and
re-verifies state, receipts, policy/ledger pricing, output/source references and
artifact/fixture bindings. No additional API operation is used for that audit.

## Limits of this pass

This is the named local installed API-inspection composition, after separately
approved credential readiness and spend authority. Local-ledger charges use the
approved conservative rates and returned usage; no provider invoice or separate
token-count-service fee is independently verified. Metadata visibility did not
authorize generation; actual Responses access is observed only in this approved
inference scope.

The installed app retains aggregate tool counts and source references rather than
a complete per-tool transcript. The result does not prove each of the three
specific tools was used live. Source-only fake-SDK conformance exercises all three;
its first unsupported session-ID fixture failure and corrected fresh run remain
disclosed. No actual inference is retried or repaired.

Arbitrary descendant/default-updater traffic, encrypted wire-content exclusion,
destination identity and complete account identity remain unproven. Direct review
has separate authority, roster/custody/spend requirements. Owner-deferred Intel,
Ubuntu and actual Windows-hosted WSL2 qualifications and other real-principal
privacy/lifecycle cases remain open. No old scope is reopened and no release,
signing, login/security-setting change or publication is included.
