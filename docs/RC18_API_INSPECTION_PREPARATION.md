# rc.18 API inspection: provider-free preparation

Status: **separate metadata and spend approvals completed; scoped installed API
inspection passed and both requests closed**. See the
[execution review](RC18_API_INSPECTION_REVIEW.md) and
[exact request](RC18_API_INSPECTION_REQUESTS.md). The sections below retain
the provider-free preparation checkpoint.
No API credential is accessed or provisioned, no provider request occurs, no
active spending ledger exists and approved spend is zero. Publication remains
held. Broader egress and R16-02 gates remain open.

The preceding qualification evidence is merged normally as
[`1b0b4cd`, PR #397](https://github.com/joshuamyers22/mos-eisley/pull/397).
The owner accepts exact reviewed head `4b616f0`, including the disclosed read-only
audit-checker correction and retained gaps. All 14 exact-head checks pass, along
with the full host `make check`: 3975 source tests run with 17 skips, 2939 installed
wheel tests run with 13 skips, 86% coverage, lint/format/typing/export/build/smoke.
Skipped tests are not passing qualification cases. The merged tree equals the
reviewed tree. No protection bypass, self-authored GitHub approval, release or
publication occurs; the rc.18 release remains absent at merge verification.

See [preparation evidence](qualification/rc18/api-inspect-preparation.json) and
[work note](RC18_API_INSPECTION_WORK_NOTE.md). Preparation uses separate branch
`qualify/rc18-api-inspect` based on the merged evidence. It preserves all completed
native requests and their private roots.

## Stage 1: exact metadata-only readiness request

| Binding | Prepared value |
| --- | --- |
| Request ID | `R18-API-READINESS-e1ffb8ec2a92` |
| Request SHA-256 | `745dbe7ba00760f26a917c63a13ac366758378434280d2e4add66f91e7b08f31` |
| Signed application | `v0.1.0-rc.18`, source `271f89718d36de5b4f500d35648ef87dd26483b1`, epoch 2 |
| Installed native SHA-256 | `ee3f6777d95b8003826d75318db52625b69636d2810ec75c9f70362f405ef262` |
| Host | Owner UID 501, macOS 15.1 ARM64 |
| Installed OpenAI SDK | 3.40.0 |
| Credential reference | `r18-privacy-openai-c94cd7adb3e3`, owner-Terminal `OPENAI_API_KEY` environment attachment |
| Permitted provider operation | At most one `GET https://api.openai.com/v1/models/gpt-5.6-luna` |
| Limits | 10-second SDK timeout; 90-second controller wall limit, including credential entry; one approval window of at most one hour |
| Retries / inference / spend authority | Zero / zero / none |

The private exact request, controller and frozen owner-Terminal launcher are under
the preparation worktree's ignored `.work/`. Their hashes are in the preparation
record. All 419 installed Python files match the frozen source. Preflight validates
the artifact, source, host, environment, reference and controller without starting
the application or reading a key.

The owner must separately approve this exact request's credential access and
model-metadata transfer before the launcher can prompt. The owner then enters the
key directly into Terminal with echo disabled. Never send a key in chat. The
controller supplies it only to the approved child environment; no key is placed
in arguments, files, logs or native credential stores. The controller uses an
isolated HOME and a fixed environment without ambient endpoint/proxy overrides.
It never creates or rotates a provider credential.

The installed client uses the fixed HTTPS origin, normal TLS verification,
`trust_env=False`, no redirects and no SDK automatic retries. A refusal, timeout,
unexpected receipt or cleanup failure closes/stops that fresh scope without retry.
A visible model receipt remains non-authorizing: it does not prove Responses
access, sufficient quota, actual billing or account identity, and permits no
generation, grading, routing, direct review or subscription use.

No owner approval file or live readiness root exists at preparation. The launcher
has not been opened. Readiness is **pending**, not inferred from subscription
login, public model availability or a credential-reference name.

## Stage 2: blocked inspection plan

After a successful current readiness receipt, freeze a separate complete inference
request, final tested controller, current policy window and fresh ledger identity.
Obtain fresh exact owner approval of synthetic transfer and spend before any
inference. The current plan deliberately has no readiness-receipt hash, final
inference-controller hash, final inference-request hash, active policy or ledger.
It cannot be promoted by reusing stage-1 or prior native authority.

The installed entrypoint is `mos chat --plain --json` with the API profile and an
explicit typed `/inspect` command. `mos exec` calls ordinary submission and does
not grant inspection authority merely because text starts with `/inspect`.
The selected profile is a fresh SQLite session, memory off, `gpt-5.6-luna` at
medium effort, examining a newly created synthetic repository. Only `repo_list`,
`repo_search` and `repo_read` are available. No shell, edits, writes, network tool,
actual owner repository or sampling stores are included.

Proposed limits: five model iterations, six repository tool calls, at most five
input-token-count calls and five generation calls. The installed per-model timeout
is 30 seconds, below the catalog's 60-second ceiling; proposed outer wall limit
is 600 seconds. Generation admission requires at most 8192 input tokens and each
response at most 4096 output tokens. The count endpoint necessarily receives its
synthetic payload before the input-token admission decision. No operator retry,
repair, fallback, ledger reset or uncertain-reservation reuse is proposed.

The proposed aggregate cap is 1000000 micro-USD ($1), with 100000 micro-USD ($0.10)
per response. The current [model page](https://developers.openai.com/api/docs/models/gpt-5.6-luna)
supports $0.20 input/$1.20 output per million tokens and medium effort, but does
not establish owner access. Retain a conservative proposed cache-write rate of
$0.50 per million, rather than claiming it is an exact current invoice rate;
the model page states a 1.25-times baseline write multiplier. Recheck applicable
[pricing](https://developers.openai.com/api/docs/pricing?latest-pricing=standard&latest-pricing-expanded=true&site_locale=en)
before final policy approval. At the proposed token/rate ceilings the typed
policy reserves at most 9012 micro-USD per generation, 45060 for five generations.
This arithmetic is not an invoice or metadata-fee guarantee.

The existing schema-2 policy proposal is deliberately expired and refuses current
use. No spend ledger or active budget is created during preparation. A future
request must bind the actual current pricing assumptions, policy, ledger,
credential reference, installed application, environment, workspace, prompt and
controller before asking for inference approval.

## Provider-free evidence and remaining limits

Six request/approval guards and two source-admission tests pass. Missing metadata
consent reaches neither credential access nor SDK construction; the expired
inspection policy reaches neither ledger opening nor SDK construction. Synthetic
repository list/search/read controls and four hidden/private/traversal/absolute
path refusals pass. Local model/fixture results are not live qualification.

The first installed refusal fixture stops because it incorrectly expects a raw
policy message. A fresh bounded diagnosis shows the signed standalone sanitizes
both ValueErrors to a generic validation error, exit 2, under inherited network
denial with no key. Preserve both probes and the stopped fixture. These installed
observations establish coarse validation refusal only; the two source tests
identify the specific policy branches. No generic parser/error message is counted
as a successful policy-specific privacy qualification.

No API request, credential read, live grant, active spend ledger or inference
occurs. Direct review remains a different authority. Descendant/default updater,
encrypted-wire content and destination-identity gaps remain open, as do the
owner-deferred Intel/Ubuntu/actual Windows-hosted WSL2 qualifications. This
preparation does not close `R17-API-INSPECT` or R16-02 and authorizes no publication.
