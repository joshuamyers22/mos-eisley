# Exact rc.18 API inspection request

Status: **separately owner-approved and completed; request closed**. See the
[execution review](RC18_API_INSPECTION_REVIEW.md). The remaining text preserves
the exact approved request terms, not reusable authority. Publication remains held;
R16-02 and broader egress gaps stay
open. Earlier native and metadata scopes are closed and grant no new authority.

## Completed metadata readiness

The owner approves exact metadata-only request SHA-256
`745dbe7ba00760f26a917c63a13ac366758378434280d2e4add66f91e7b08f31`.
The recorded approval window is 2026-12-19 20:56:27.738136–21:56:27.738136 UTC.
The owner enters the API key directly in Terminal. One installed SDK 3.40.0 model
lookup at `20:57:39.061969Z` returns `gpt-5.6-luna` visible, without prompt transfer,
generation, SDK retries or spend authority. The scope closes. No key is retained.
Readiness receipt SHA-256:
`d385e916d39b14346de0931c8a106d9a5aa83a6746a090eab2e5ad23e4ed4644`.
See [metadata result](qualification/rc18/api-readiness-result.json).

Visibility is not proof of Responses access, actual invoice rates, quota or API
account identity. The next approval must confirm the same owner credential
reference is used; no key fingerprint/account-identity proof is inferred.

## Exact inference request and proposed spend scope

| Binding | Value |
| --- | --- |
| Request ID | `R18-API-INSPECT-ce20db1efb60` |
| Request SHA-256 | `7c8c99f59ae50b4ef0bdf634aeed25c9646528176d4c84ec47617b13c2c5e5de` |
| Signed application source | `271f89718d36de5b4f500d35648ef87dd26483b1`, rc.18, epoch 2 |
| Native SHA-256 | `ee3f6777d95b8003826d75318db52625b69636d2810ec75c9f70362f405ef262` |
| Host / SDK | Owner UID 501, macOS 15.1 ARM64 / OpenAI 3.40.0 |
| Model / effort | `gpt-5.6-luna` / medium |
| Profile | Fresh SQLite session, memory disabled, selected synthetic repository, explicit installed chat `/inspect` |
| Credential reference | `r18-privacy-openai-c94cd7adb3e3`, entered again directly in Terminal |
| Proposed aggregate cap | 1000000 micro-USD ($1) |
| Proposed per-response cap | 100000 micro-USD ($0.10) |
| Proposed ledger ID | `a6f067822f4a04d099fdd7cb423b9573cb6d544ed432edd6566b79ea6e5b854f` |
| Empty ledger SHA-256 | `c83e65bb46a7e2fde51ccaa79e420feed4a354624e9923395d17d35b5a81a4d9` |
| Canonical policy SHA-256 | `ff9fa6900cccc453accb16dae194fb20d83acf1bb12e908a584c3f3780e925d6` |
| Policy / readiness window | 2026-12-19 21:07:25.535238–21:57:39.061969 UTC |

The exact private request also binds the completed readiness result, fixture
contents, original preparation plan, pricing-policy bytes and both execution
modules. The controller SHA-256 is
`219ca6d3ef2c1cce0a49988539cb2ddaa9b5f72bdd83068ac46e4021a1340526`.
All 419 installed source files and the pinned artifact still match. See the
[request preparation record](qualification/rc18/api-inspection-request-preparation.json).

At preparation, a fresh proposed policy and empty proposed ledger exist for review. They
hold no owner-approved spend authority. The controller refuses to prompt for a
key or start the installed application without a separate current exact approval.
No live inference root or inference approval file exists at that checkpoint. The key from the
metadata lookup is not reused from memory, storage or authentication caches.

## Allowed operation and numeric bounds

Run one explicitly authorized inspection turn through `mos chat --plain --json`.
Inspect the synthetic division function and its tests, returning workspace-relative
source references and identifying missing zero-denominator coverage. The app
generates its own session ID; the controller requires exactly one session under
the fresh approved storage root. `exec` and its session-ID option are not used.

Only `repo_list`, `repo_search` and `repo_read` are available. No shell, commands,
edits, write tools, external repositories or sampling stores are included. Permit
at most five model responses, five input-token-count requests and six repository
tool calls. The only generation-route API operations are token counting and
Responses creation at the fixed `https://api.openai.com/v1` origin. There is no
additional metadata lookup in this request.

Input admission is at most 8192 tokens before each generation; each response has
at most 4096 output tokens. Token counting necessarily transfers its synthetic
payload before the returned input count can be checked. Each model iteration has
the installed 30-second timeout, including its counting/generation work. The outer
controller limit is 600 seconds including key entry, invocation and cold resume.
Approval lasts at most one hour and execution must also stay within the policy
and one-hour readiness freshness window ending **21:57:39.061969 UTC**.

The [current model page](https://developers.openai.com/api/docs/models/gpt-5.6-luna)
supports input/output rates of $0.20/$1.20 per million and medium effort. The
proposal conservatively prices cache writes at $0.50 per million with no cache-read
discount, above the model page's 1.25-times baseline write multiplier. At 8192/4096
tokens the local policy reserves at most 9012 micro-USD per generation, 45060 for
five generations. The $1 cap is a local admission/ledger ceiling under these
pricing and usage assumptions, not an independently verified provider invoice or
token-count-service fee guarantee. Provider behavior outside those assumptions
stops the scope without retry.

Stop globally on the first unplanned key, admission, provider, usage, response,
receipt, ledger, state, cleanup, resume or deadline failure. SDK/operator retries,
response repair, API/native fallback, cap expansion, ledger reset and uncertain
reservation reuse are prohibited. A failed scope remains closed with uncertainty
retained. A passing result requires completed inspection state, bounded nonzero
tool usage, source references, matching settled receipts/ledger totals, unchanged
fixture and cold resume with no new usage/receipt/state change.

## Evidence and accepted limitations

Six inference request/approval guards pass. A source-only fake-SDK rehearsal under
inherited network denial completes two model responses, two counts and four calls
covering all three allowed tools, then cold resume without any calls. Its ledger
amount is synthetic, not provider spend. The first fixture's unsupported chat
session-ID argument is preserved as a parser failure, not passing qualification;
the corrected fresh fixture passes. No actual inference is retried or performed.

The installed app retains aggregate tool counts and source references, not a
complete per-tool transcript. The live result cannot prove all three specific
tools were used or complete exclusion of every possible payload on the wire.
Arbitrary descendant/default-updater traffic, encrypted content, destination
identity and actual billing remain unverified. Those gaps, direct-review authority
and deferred platform cases remain open.

Owner approval must cover this exact digest, same credential reference as the
successful readiness check, synthetic prompt/source/tool-result transfer to OpenAI
including token counting, the proposed aggregate/per-response caps, pricing and
invoice assumptions, and the retained trace/egress gaps. It authorizes no release,
publication, native subscription use, signing or login/security-setting change.
