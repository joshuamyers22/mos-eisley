# Scoped rc.18 memory-off egress requests

Status: owner-approved and **completed; both exact requests closed** on
2026-12-19. See the [scoped execution review](RC18_MEMORY_OFF_EGRESS_REVIEW.md).
The remaining text records the prepared terms, not reusable authority. Publication
remains held. The owner chose scoped direct-PID requests while retaining broader
capture gaps. The [preparation record](qualification/rc18/memory-off-preparation.json)
binds the exact requests and retained private evidence; the
[work note](RC18_PRIVACY_EGRESS_WORK_NOTE.md) records diagnostics and authority.

## Frozen application, host and clients

Signed `v0.1.0-rc.18`, source
`271f89718d36de5b4f500d35648ef87dd26483b1`, storage epoch 2, is installed offline
in a new isolated prefix. Publisher signature and archive verification pass; all
419 installed Python files match the frozen source. The native executable SHA-256
is `ee3f6777d95b8003826d75318db52625b69636d2810ec75c9f70362f405ef262`.
Host: owner UID 501, macOS 15.1 ARM64. No candidate or default installation change
is included.

Each request binds the application, source, environment file, six execution
modules, each wrapper/configuration and underlying official client separately.
Normal version/login-status checks through the installed application pass for
all four prepared cases, without login changes or model inference:

| Provider | Official client | Model / effort | Official executable SHA-256 |
| --- | --- | --- | --- |
| OpenAI subscription | Codex 0.163.0 | `gpt-6-sol` / medium | `8813367285524ac798dd96d1b071aea30d58708c7226fd236cd275cf1cfdee31` |
| Anthropic subscription | Claude Code 2.1.283 | `claude-sonnet-5` / high | `d8cb1e5c79684cc12a8bfc813e3a2073406921b6245744b3009be3ab5651d21e` |

## Exact requests and limits

| Order | Backend | Request ID | Request SHA-256 |
| --- | --- | --- | --- |
| 1 | snapshot | `R18-MEMORY-OFF-SNAPSHOT-741e673ce8a1` | `e03615fba666f490fa25550180ed40df708bee660a03a6e4a8b7d119aa66fd45` |
| 2, only after snapshot passes | SQLite | `R18-MEMORY-OFF-SQLITE-2d93d21bfcdb` | `4885b35195293defef92b318932d669f012e5e8e441e5594582f57b2b896b619` |

Each backend permits two native invocations: one fresh tool-free memory-off turn
per provider, four total across both backends. Each turn has a new workspace,
session and one-call grant, synthetic selected memory and unrelated canaries,
128000 input bytes, 16000 output-text bytes, 8192 output tokens and a 120-second
native invocation limit, including the wrapper gate. Claude receives the trusted
`CLAUDE_CODE_MAX_OUTPUT_TOKENS=8192`; response checks remain enabled. Per-case wall
limit is 210 seconds, each backend 900 seconds, combined execution 1800 seconds,
within one shared owner approval window of at most 3600 seconds.

Snapshot runs first. Any unplanned readiness, content, response, usage, observer,
cleanup, resume or deadline failure stops the entire campaign. No operator retry,
repair, fallback, cap expansion or old-request reuse is permitted. Native billing
and internal retries remain unverified; native invocation counts are not a
provider-invoice guarantee.

## Content and observation boundary

The installed CLI builds the request with memory explicitly disabled. A trusted
wrapper checks the actual stdin for one fresh user turn, the expected marker and
absence of the named synthetic selected/unrelated canaries. It preserves those
bytes, arguments and the filtered child environment, waits for observer readiness,
then replaces itself with the pinned official executable, preserving its PID.
Receipt, persisted memory-off state, output ceiling, native termination and cold
resume without replay are checked after completion.

The owner authenticates directly in Terminal. Only a system packet observer runs
with administrator privileges: PID/effective-PID filtered `pktap,all`, IP metadata,
at most 150 seconds and 2000000 metadata bytes per invocation. A quiet readiness
gate precedes native execution. A passing case requires positive traffic, zero
kernel drops and clean observer exit. No raw pcap or packet payload is retained;
there is no interception or decryption. Apple documents these
[pktap process filters](https://github.com/apple-oss-distributions/tcpdump/blob/main/tcpdump/tcpdump.1).

Declared expected primary service hosts are `chatgpt.com`, `auth.openai.com`,
`api.openai.com`, `api.anthropic.com`, `claude.ai` and `platform.claude.com`.
This list is not an enforced allowlist or complete inventory. Native authentication,
telemetry, feature configuration and updater activity can have ancillary
destinations; Anthropic documents those categories in its
[network configuration reference](https://code.claude.com/docs/en/network-config).
Packet metadata does not verify service identity, encrypted content exclusion or
the absence of other native traffic.

**Retained gaps:** arbitrary descendants and default updater traffic are not fully
observed. The separate DTrace descendant probe is blocked by macOS System
Integrity Protection; security settings remain unchanged. Application-to-native
canary exclusion and direct-PID IP metadata cannot close the broader egress gate.
The isolated installation's update policy is still automatic; no claim of an
update-disabled run is made. Intel, Ubuntu and actual Windows-hosted WSL2
qualifications are deferred/open by owner direction. R16-02 remains open.

## Preparation evidence and approval boundary

Seven payload tests, eleven request guards and three supervisor order/stop tests
pass. Eight installed fake-client cases cover both stores, providers and memory
on/off with 32 negative controls. The final owner-terminal coordination rehearsal
passes four fake-client turns, four loopback captures of 12 packets each, zero
drops and complete observer cleanup. Tested execution-module hashes are unchanged.
At preparation, preflight passes for both real prepared requests. Zero official-client
inference calls, official-client grants, live roots or live owner approvals are created.
Earlier stopped synthetic fixtures remain preserved and disclosed in the work
note. These rehearsals are provider-free evidence, not live native qualification.

Execution required a fresh owner decision approving **both exact request hashes**,
synthetic transfer through the two subscription clients, subscription use,
unverified native billing/internal retries, the bounded administrator direct-PID
observer and the retained descendant/default/content-visibility gaps. Approval
must bind one current shared window; readiness is checked again at execution.
Preparation and previous rc.17/rc.18 workflow approvals grant no inference authority.

The separately requested API attachment reference and expired spend-policy
proposal exist without a provisioned key, active budget or ledger. API inspection
and direct review require their own concrete requests and fresh approvals; they
are excluded here. Publication, release signing, authentication changes and
security-setting changes are excluded.
