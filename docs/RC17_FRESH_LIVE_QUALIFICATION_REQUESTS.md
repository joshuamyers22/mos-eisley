# Fresh rc.17 qualification requests

Status: **SQLite and refreshed snapshot memory cases each completed once and
passed**, under separate owner authorizations. Remote and other profiles remain
separately gated. Owner: Joshua Myers. Original preparation was non-authorizing;
see the [both-store live result](RC17_SNAPSHOT_MEMORY_QUALIFICATION_REVIEW.md).
Prepared after the owner-directed review and normal merge of PR #380 at
`07fb528235ded409ba6dd0cd729545bae541fad2`, merge
`a5ab37a38bf8b82fe4f6af8e1c18ef0a4e4b163c` (2026-11-11 01:00:32 UTC).
All 16 executed exact-head checks pass; the native continuation is intentionally
skipped on the custody correction. This records owner-directed review, not an
independent-human attestation or a GitHub approval submitted by the operator.

## Frozen subject and reused evidence

All requests target unpublished signed `0.1.0-rc.17`, epoch 2, source
`e6b1d75cc4140b7fb31c4a7a36fcdaf931c8f481`; metadata SHA-256
`3caccc95f4d4899a5aed114e504b552b90dd1c1316c445248777d7d42d0d324f`.
The [signed review](RC17_SIGNED_QUALIFICATION_REVIEW.md) admits 70 reports and
52 predecessor journeys. Original Intel timeout, omitted hidden provenance and
earlier local/fixture failures remain retained, alongside distinct later passes.
Publication remains separate; the original publisher remains skipped.

Historical rc.14 macOS ARM both-store, no-memory subscription workflow evidence
is reused only for unchanged contract assertions. It is not a fresh rc.17 call,
new host sign-in/containment result or a new grant. rc.16's five-host two-user
privacy campaign remains historical and scoped; rc.17 adds affected signed legacy
replay qualification. General R16-02 and other v1 readiness rows remain open.
The unapproved rc.16 six-call proposal is superseded for this task and never run.

## Completed local memory cases

Observed during this preparation: local macOS **15.1 arm64**, actual UID **501**.
A private prefix installs the enrolled signed rc.17 candidate from retained assets;
archive SHA `574972ba64f04dd468c88e0b6b1e9a8549ff2b99d955cdeea36c5b072ab9a5dc`,
native entrypoint SHA
`26fd7540464e0aa8fb5fb96cc2664d617ece92ec020509b00adba76ba5843a58`.
The install has update checks disabled; no owner default executable is replaced.
This installation is provider-free, and does not assert fresh native sign-in.

| Completed request | Backend | Immutable request-file SHA-256 | Disposition |
| --- | --- | --- | --- |
| `R17-MEM-SNAPSHOT-5cd0735813d9` | snapshot | `a07ee544d60d6bec819df15f85981e590160ae7a0be15d6d5de36c2b0f9df40a` | 6/6 completed; scopes exhausted |
| `R17-MEM-SQLITE-f55e7244af4d` | SQLite | `8bb663fde38ba51bce35ac4fef5b6bfa87844f49f69e046157c9d9a56687ab39` | 6/6 completed; scopes exhausted |

Each request has two fresh cases, independent session IDs/workspaces/usage roots,
three invocations per provider, and new synthetic user/project identifiers. The
private request files bind source, signed metadata/archive/native bytes, controller
hash, actual OS/UID, explicit client paths/hashes, native environment hash and auth
**location** hashes. Auth-location binding does not prove sign-in or remote account
identity. Just-in-time client-owned readiness and fresh owner consent are required.
No old workspace, grant, usage ledger, session or proposal is reused.

Client pins, rehashed without credential access or inference:

- Codex 0.163.0: `8813367285524ac798dd96d1b071aea30d58708c7226fd236cd275cf1cfdee31`;
  `openai_subscription`, `gpt-6-sol`, medium.
- Claude 2.1.283: `d8cb1e5c79684cc12a8bfc813e3a2073406921b6245744b3009be3ab5651d21e`;
  `anthropic_subscription`, `claude-sonnet-5`, high.

The default Codex pointer is unchanged; no unsupported-client compatibility claim
is made. Selected synthetic memory and bounded conversation history go to each
case's chosen native subscription provider, with **no tools or repository reads**.
No real project, transcript, credential, account data or unrelated memory is input.

Protocol per provider: (1) selected synthetic user/project memory on; (2) fresh
process cold resume and contextual follow-up; (3) change selected memory and
require refusal before dispatch, then explicitly refresh and make one follow-up.
Passive resume and explicit memory-off persistence must add zero dispatches.
Off persistence does not prove a fresh memory-off native request or whole-client
egress; that boundary remains separate below. Existing history is not erased by
turning memory off.

Limits per request: six total/three per provider; **120 seconds per native call**,
16,000 input bytes, 8,000 accepted text bytes, 8,192 reported output tokens; 20-minute
campaign capped by the owner approval expiry, with fresh grants expiring by the
earlier campaign/owner deadline and never more than one hour after approval. No operator
retry, response repair, fallback, profile change or uncertain-call replay. These
are invocation/data/time limits, **not a precise subscription USD cap**: owner
consent must explicitly accept unverified native-client billing/internal retries.
At the earlier SQLite phase, the owner permitted choosing one prepared case;
the operator selected SQLite and exhausted that authority. It did not authorize
snapshot. The refreshed snapshot later completed under a new specific owner
approval. Both cases are now closed; neither automatically starts or replays the
other, and neither grants another live case.

Before execution: verify unchanged packet/controller/candidate/client/environment,
actual owner/OS/workspace, current client-owned subscription readiness, and a fresh
exact-request owner approval record. Missing or expired approval refuses before
real grants or provider calls. Never copy credentials to CI or other hosts.

Offline preparation uses isolated fake clients and fake-only scopes. Its results
are recorded in the work note; it cannot establish live memory quality, sign-in,
latency, billing, outbound capture or evaluation eligibility.

## Missing host and workflow requests

These are conditional requests, **blocked for execution** until owner target access
and concrete private bindings are supplied. No invented host alias, client hash,
Docker digest, auth identity, price or grant fills a missing field.

| Request family | Required owner target | Scope | Proposed dispatch ceiling |
| --- | --- | --- | --- |
| `R17-HOST-MAC-INTEL` | macOS 15 x86_64 | Native auth/launch, both-store workflow and actual contained author/review/integration/fresh tests | Separate snapshot/SQLite requests, at most 14 each |
| `R17-HOST-LINUX-X64` | Ubuntu 22.04 x86_64 | Same missing host/permission/process/Docker boundaries | Separate snapshot/SQLite requests, at most 14 each |
| `R17-HOST-LINUX-ARM64` | Ubuntu 22.04 arm64 | Same missing host/permission/process/Docker boundaries | Separate snapshot/SQLite requests, at most 14 each |
| `R17-HOST-WSL2` | Actual Windows-hosted WSL2, Linux x86_64 | Windows build, WSL version/distro/kernel, private Linux filesystem, native auth, Git and applicable Linux containment | Separate snapshot/SQLite requests, at most 14 each |
| `R17-MEMORY-WORKFLOW` — local scope complete on signed rc.18 | Owner-controlled macOS 15.1 ARM64, UID 501, Docker | [Installed both-store memory-enabled coding/review/creator approval/integration/fresh tests passed](RC18_MEMORY_WORKFLOW_REVIEW.md); remote profiles remain separate | Fresh exact rc.18 requests independently approved: snapshot first, then SQLite, 12 completed invocations each within the 14/backend ceiling; requests closed, old rc.17 campaigns unchanged |

The 14-dispatch ceiling follows the canonical bounded subscription workflow,
including any explicitly planned uncertain cancellation. It is not a promise of
14 completions or unlimited cancellation retries. Per-role caps are chat 2,
creator 4, child 1, OpenAI critic 2, Anthropic critic 4, judge 2, subject to the lower
**aggregate 14**. Role/model/effort mapping comes from the frozen admitted registry
and canonical role tool; it must be frozen in the final host packet. Subscription
calls retain 120 seconds/8,192 reported output tokens; concrete per-role byte
budgets and campaign deadline must be bound before approval. No broad approval
of every host/backend is requested. Select and prepare one exact case at a time.

The controller must invoke the installed signed artifact, admit actual native
clients and Docker image by bytes/digest, prove host-specific refusal/cleanup,
retain test-execution receipts and distinguish creator approval from model review.
The source-importing role tool alone is not installed-artifact evidence. Never
substitute a labeled Linux container for actual WSL2. WSL credentials, repositories
and private state stay in the distribution's private Linux filesystem; Windows
mounts/sockets need their separate gate. Other OS versions require explicit scope
review, rather than silently expanding the advertised qualification baseline.

## Authentication, API and privacy-composition requests

| Request | Concrete boundary | Limits and execution blocker |
| --- | --- | --- |
| `R17-AUTH-HOST` per selected host | Owner-controlled native sign-in, signed-out refusal, scope expiry/refusal, cancellation and rotation | Begin with zero-inference status/refusal checks; isolated client-owned auth context only after owner consent. Do not log out the owner's primary client. No credential/cache contents are exported. Any billed cancellation probe is a separately counted invocation in an exact workflow grant. |
| `R17-API-INSPECT` — scoped local rc.18 profile complete | Explicit OpenAI API route, selected synthetic repository, only `repo_list`, `repo_search`, `repo_read` | [Separately approved readiness then inference pass](RC18_API_INSPECTION_REVIEW.md): one metadata lookup; two model responses/counts and four read-only tool calls, settled local-ledger total 624 micro-USD, zero unresolved entries/retry/repair/fallback. Cold resume adds no usage; both scopes closed. Full per-tool live trace, invoice/account identity and broader egress remain unverified. Publication held. |
| `R17-DIRECT-REVIEW` | Current direct-review critic/judge profile, campaign/custody/launch and spend approvals | Proposed one attempt per slot, at most 3 provider invocations; exact enrolled roster/models/efforts, current ledger/caps and accountable review must be bound first. Historical formal approval is not transferable. |
| `R17-MEMORY-OFF-EGRESS` — scoped local rc.18 pass; broader family open | Fresh memory-off native session; selected-only enabled-memory traffic; native-client/tool descendant/default-update traffic | [Owner-approved rc.18 scoped execution](RC18_MEMORY_OFF_EGRESS_REVIEW.md) passes snapshot then SQLite, 2/2 native invocations each; both exact requests closed with no uncertainty/retry/repair/fallback. Direct-PID captures have zero drops; eight native/observer PIDs absent. SIP-blocked descendants/default updater and encrypted-content/destination-identity gaps remain open. Publication held. |
| `R17-PRIVATE-COMPOSITION` | Remaining replay/index/agent readers, notifications/cache/reset/lifecycle and default updater | Provider-free prerequisites first; exact supported operations and two-real-user evidence before dependent live composition. No absent API or parser error qualifies a refusal. Actual sampling registries, custodian/label/outcome stores remain excluded unless the applicable audited workflow is separately requested. |

Auth location hashes alone cannot prove account identity or same-location token
rotation. A rotation case needs its explicit owner-controlled transition and
fresh native status plus retirement of previous grants; no automatic claim of
remote-account-change detection is made. Owner-native authentication, explicit
API authentication and direct-review authority remain different boundaries.

## Required target and approval response

For a remote case, supply an owner-controlled host alias or local-access method,
actual OS/architecture/user and filesystem, native-client availability/sign-in and
Docker availability. No password, API key, token or credential file should be sent.
The operator then freezes exact client/image/context/workspace/controller hashes
and reissues that case's request digest. Unbound fields prevent execution.

For a local memory case, approve its exact request digest and six-call limits,
synthetic data transfer and unverified subscription billing/internal retries.
Authorization must be fresh and expiry-bound; preparation, a previous approval,
a proposed digest or silence is not consent. Stop on any unexplained required
failure or uncertain provider attempt; preserve its receipts, spend disposition,
cleanup and first failure before proposing another case. Product fixes require a
new signed candidate and affected qualification. Publication is not included.

The [machine-readable request index](qualification/rc17/fresh-live-requests.json)
records these scopes and explicitly unbound fields. It is not an authorization.

## Snapshot request refresh after PR #382

PR #382 at b6ce5e6 passes all 14 checks and merged normally as 6304e59.
The completed SQLite case remains closed at six calls; this does not authorize
a second case. Before separate snapshot authorization, its environment hash
changed while candidate/controller/client/owner/OS bindings stayed unchanged.
The prior unapproved snapshot request is preserved and superseded; it was never
executed live. The refreshed request above captures and hashes only the allowed
native environment in a private file; no credentials or raw environment values
are published. Its fake-only rehearsal and new fixture identifiers/saved attempts
verify, with no new real grants or provider calls. Fresh client-owned native
readiness and exact-case owner data-transfer/subscription-billing consent remain
required. See the [refresh and access review](RC17_SNAPSHOT_REQUEST_REFRESH.md).

## Refreshed snapshot execution closeout

PR #383 at 7b4ca5b passes all 14 checks and merged normally as 965c7bc. The
current owner separately approved exact refreshed request a07ee544… and requested
execution. Fresh installed-native sign-in checks pass under its captured pinned
environment. Six snapshot turns complete, three/provider, with no uncertainty,
operator retry, repair, API fallback or SQLite replay. All usage/native receipts
and 419 frozen runtime files verify; both new scopes exhaust. Snapshot and SQLite
therefore supply twelve completed native invocations for their narrowly scoped
local memory cases, not a full workflow/privacy/platform or billing guarantee.
See the [scoped snapshot/both-store review](RC17_SNAPSHOT_MEMORY_QUALIFICATION_REVIEW.md).

A VNC/Screen Sharing console is now reachable for the owner-overlay Mac candidate
and opened locally for owner authentication; SSH is refused. Architecture/user
and guest readiness remain unverified. Local VM registrations remain invalid;
no actual Linux/WSL2 owner login routes were supplied. Final remote packets stay
unbound; no more live case or publication is authorized by these closed scopes.
