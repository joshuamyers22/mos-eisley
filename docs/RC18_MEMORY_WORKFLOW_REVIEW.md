# rc.18 memory-enabled coding workflow review

Disposition: **R17-MEMORY-WORKFLOW passes on the owner-controlled macOS 15.1 ARM64
host, UID 501, with Docker and both storage backends.** Snapshot passed first;
SQLite then passed. Both exact requests are closed. Publication remains held,
and the broader R16-02 stable-release gate remains open.

## Subject and authority

Immutable `v0.1.0-rc.18` points to requested merge
`271f89718d36de5b4f500d35648ef87dd26483b1`. Protected
[run 50419394888](https://github.com/joshuamyers22/mos-eisley/actions/runs/50419394888)
prepared and signed it after owner approval. Isolated installed publisher
signature, archive/bootstrap/native hashes, version, storage epoch 2 and all 419
runtime source files verify. No default executable was replaced.

The owner separately approved the [two frozen requests](RC18_MEMORY_WORKFLOW_REQUESTS.md),
synthetic data transfer through OpenAI/Anthropic subscription clients, subscription
use and unverified native billing/internal retries. The shared one-hour approval
window was recorded at 2026-12-19 12:43:52 UTC, expiring 13:43:52 UTC; this is the
operator's observation time, not a signed user-message timestamp. Both installed
native readiness checks passed before dispatch. No credentials or private signing
keys were read locally or copied into the qualification workspace.

| Backend | Native dispatches / completions | Fresh tests | Controller duration |
| --- | --- | --- | --- |
| Snapshot | 12 / 12: OpenAI 10, Anthropic 2 | 3 passed | 185.344 seconds |
| SQLite | 12 / 12: OpenAI 10, Anthropic 2 | 4 passed | 167.851 seconds |

Durations include controller overhead and are not provider latency measurements.
The total is 24 of at most 28 native invocations, with zero uncertain attempts,
operator retries, response repairs or API fallback. The unused allowance grants
no additional execution or replay. Original stopped rc.17 campaigns remain closed.

## Evidence and functional result

Both installed applications load the distinct enabled synthetic user/project
memory, complete chat and queued steering, and cold resume without replay. The
initial creator request includes the selected memory. Each plan and implementation
is reviewed by independent OpenAI/Anthropic critics and a judge. All six
ModelReview artifacts per backend have valid receipts and exact subject bindings;
both creator approvals bind the accepted subject/judge and precede child authoring
or integration. Reviewer system/history exclude ambient author context; scoped
artifact requirements remain intentionally visible.

Each disposable Git fixture integrates only `adder.py`, preserving the original
test and sentinel. Creator-generated zero/negative tests join the frozen suite;
fresh integrated TestExecution receipts pass with no failures, errors or skips
and unchanged test files. Snapshot executes three tests, SQLite four. Both final
cold resumes preserve receipts, usage and Git state without another native call.

Actual Claude request/dispatch receipts record `native_max_output_tokens=8192`.
Completed reviews report 5916/2615 output tokens for snapshot and 2617/1732 for
SQLite. This exercises the installed trusted propagation fix while retaining all
response checks; it does not independently prove native billing or internal retry
counts. Both native clients remain pinned by executable SHA-256.

Four actual signed-guardian workers per backend are armed and removed. A separate
post-run Docker inspection confirms all eight exact container IDs absent. All
419 installed runtime source files, signed artifact/client/controller/environment
hashes and six preserved rc.17 evidence folders verify unchanged. Detailed bounded
assertions and receipt hashes are in the [machine result](qualification/rc18/memory-workflow-result.json);
preparation metadata is [recorded separately](qualification/rc18/memory-workflow-preparation.json).
Private prompts, responses, raw environment values and unrestricted logs stay out
of tracked evidence.

The first extra post-run report checker mistakenly assumed exactly three tests
for both backends and stopped on SQLite's valid four-test result. Its original
script/failure is preserved. Correcting only that read-only assertion to the
approved positive-test-count requirement allowed final reporting to complete;
no frozen execution controller or packet changed, and no inference/tests were
replayed. The earlier incomplete artifact download likewise remains preserved
beside its independently verified complete immutable fetch. See the
[work note](RC18_MEMORY_WORKFLOW_WORK_NOTE.md) for both dispositions.

## Remaining gates

This closes the named local enabled-memory coding/review/creator approval/
integration/fresh-tests composition. It does not qualify a new remote host,
memory-off outbound exclusion, default/client/tool-descendant egress, API/direct
review, or other two-principal privacy/operations cases. R16-02 remains open.

The target macOS ARM signed qualification and all four private replays pass.
Intel signed qualification is cancelled with its cause unestablished here, so
complete cross-platform candidate qualification is not claimed. The overall run
concludes cancelled, the publisher is skipped and a fresh rc.18 release lookup
returns HTTP 404. No public release, package-manager publication or stable launch
is authorized by this result.
