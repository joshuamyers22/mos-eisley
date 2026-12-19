# Scoped rc.18 memory-off egress execution review

Status: **passed within the approved direct-PID scope; both requests closed**.
R16-02 remains open and publication remains held. This result qualifies the named
synthetic application-to-native memory-off cases on the owner-controlled macOS
15.1 ARM64/UID 501 host. It does not establish complete native-client egress,
encrypted payload exclusion, destination identity or remote-host qualification.

See the [exact request review](RC18_MEMORY_OFF_EGRESS_REQUESTS.md),
[preparation record](qualification/rc18/memory-off-preparation.json),
[execution record](qualification/rc18/memory-off-result.json) and
[work note](RC18_PRIVACY_EGRESS_WORK_NOTE.md).

## Authority and immutable identity

The owner explicitly approves both prepared requests after reviewing their
transfer, subscription, observation and coverage terms. The operator records
that approval at `2026-12-19T18:34:00.855851+00:00`, expiring one hour later at
`19:34:00.855851+00:00`; this is observation/recording time, not a signed user-message
timestamp. Both scopes complete within that window. The owner authenticates
directly in Terminal for the bounded system observer; no password is captured.

Signed `v0.1.0-rc.18`, source
`271f89718d36de5b4f500d35648ef87dd26483b1`, storage epoch 2, remains unchanged.
Its installed native executable SHA-256 is
`ee3f6777d95b8003826d75318db52625b69636d2810ec75c9f70362f405ef262`;
all 419 installed Python files still match the frozen source. Official client,
wrapper/configuration, environment and six execution-module hashes still match
the approved packets and provider-free rehearsal.

Snapshot request SHA-256:
`e03615fba666f490fa25550180ed40df708bee660a03a6e4a8b7d119aa66fd45`.
SQLite request SHA-256:
`4885b35195293defef92b318932d669f012e5e8e441e5594582f57b2b896b619`.
Snapshot completes before SQLite begins. Each uses exactly two native invocations,
one per admitted provider, within its two-call ceiling. There are four reservations,
dispatches, native completions and usage completions in total, with no uncertainty,
operator retry, response repair or API fallback. Every one-call grant is exhausted.
Both completed roots and the campaign closure marker prevent scope reuse.

## Observed results

| Backend | Pinned native client | Captured packets | Kernel drops | Reported output tokens |
| --- | --- | ---: | ---: | ---: |
| snapshot | Codex 0.163.0 | 2042 | 0 | 53 |
| snapshot | Claude Code 2.1.283 | 376 | 0 | 25 |
| SQLite | Codex 0.163.0 | 2009 | 0 | 64 |
| SQLite | Claude Code 2.1.283 | 291 | 0 | 25 |

Each installed invocation sends exactly one fresh synthetic user turn with memory
explicitly disabled. Captured native stdin excludes the named selected-memory
and unrelated project/session/credential canaries. The payload is 195 bytes for
Codex and 225 bytes for Claude. Source reconstruction matches every captured
payload; native receipts match their respective payload/canonical-request hashes.
Persisted state has memory disabled, no selected memory snapshot and exactly one
entry with the approved prompt. The answer matches the requested marker.

Claude request and dispatch receipts both record the trusted 8192 output-token
limit; reported outputs are below it. Each case's cold resume leaves canonical
state and all usage counts unchanged. The installed controller verifies native
termination and clean observer completion; a separate read-only audit confirms
all four native and four root observer PIDs are absent.

Capture starts before the wrapper replaces itself with the official executable,
after a quiet gate. Each direct-PID/effective-PID observation sees positive IP
traffic, zero kernel drops and clean exit within its 150-second/2000000-byte
ceiling. No raw pcap or packet payload is retained. These counts describe only
the approved metadata filter, not an exhaustive traffic denominator or proof of
service identity. Native-reported token usage does not verify billing or internal
retries and can include native context beyond application stdin.

## Additional read-only audit correction

After the installed campaign passes, the additional report checker initially
fails its Claude canonical-hash assertion. It reconstructs the pre-authorization
request but omits `max_text_output_bytes=16000`, which
`AuthorizedSubscriptionClient.complete` adds before reservation and native
dispatch. Captured stdin system/messages already match. Source review identifies
the missing trusted field; the corrected read-only reconstruction matches both
Claude canonical receipts and all four captured payloads. The first checker hash,
cause and correction disposition are retained and bound in the execution record.

This is a report-checker defect, not a product/controller change or a live response
repair. No inference is retried, no grant is renewed and no limit is expanded.
All six approved execution modules remain unchanged. The correction and execution
evidence still require normal accountable review before evidence merge/publication.

## Gates deliberately left open

The owner accepts preparation/execution with the broader capture gap retained.
The SIP-blocked arbitrary-descendant observer remains unavailable; default updater
traffic, encrypted content and destination identity remain unqualified. The
installed update policy is still automatic. This scoped pass does not close the
entire `R17-MEMORY-OFF-EGRESS` family or R16-02.

Intel, Ubuntu and actual Windows-hosted WSL2 qualifications remain owner-deferred.
API inspection and direct review still need separate concrete authority and
credential/spend readiness. The created API reference is unprovisioned and its
proposed runtime spend policy remains expired, with zero approved budget and no
ledger. Other real-principal privacy/lifecycle cases remain open. Old rc.17 and
completed rc.18 enabled-memory scopes are not reused. No release, signing,
publication, login change or security-setting change is included.
