# Native marimo notebook authoring in Jarvis

Status: planned; implementation not started. Updated 2026-12-20 by user direction.
Planning owner: Mos Eisley maintainer. Implementing and reviewing owners must be
assigned before each milestone. This plan extends [main plan §33](mos-eisley-plan.md#33-marimo-notebook-authoring-in-jarvis).
Jarvis's companion [marimo plan](https://github.com/qtrpartners/jarvis/blob/main/docs/marimo-project-plan.md)
owns JPR-024–034. Cross-project additions require both plan changes to land.

## Objective and observed baseline

A researcher requests a notebook change through Mos; Mos authors native marimo
source, checks and executes a candidate in an isolated Jarvis-compatible runtime,
obtains the existing implementation review and creator integration decision,
and publishes approved source to the exact private checkout served by Jarvis.
The browser reflects the saved source and the researcher can execute the changed
cells to obtain the asserted result.

Survey baselines: Mos `64c02a82fe7bfefdb1afda84a14e5a9df23d5747` and Jarvis
`f60a51221a88234d0a863cd54c97006ab8a6430c`, from locally cached upstream trees.
These are source findings, not installed-release or deployed-service claims:

- `src/mos_eisley/coding_child.py` admits only `pure_python_v1`, rejecting imports,
  top-level app initialization and decorators. Source and patch validation plus
  `run/coding_child_worker.py` enforce it. An unpaid validator-only experiment
  accepted a pure helper and rejected a native notebook and a decorated cell.
- `run/coding_vcs.py` requires an exact clean Git base, tracked regular source,
  and no ambient ignored/untracked files. A browser's cache or uncommitted save
  can invalidate an ordinary research workspace.
- `conversation_live_coding.py` and the subscription coding route reuse the
  existing bounded coding workflow. Selecting a native client does not confer
  general notebook-writing authority or remove source-policy restrictions.
- Jarvis has a proposed marimo plan but no marimo manifest/lock entry, service
  or entrypoint branch. Its current notebook service is Jupyter.

## Design constraints and ownership

1. Add an explicit notebook profile, provisionally `marimo_notebook_v1`, without
   relaxing `pure_python_v1`. Decide between whole-file patches with structural
   checks and structured cell patches with a trusted serializer during MJI-001.
   Native cells can execute general Python; structural validation is not a
   sandbox. Freeze the permitted imports/dependencies and execution capabilities.
2. Bind source format, notebook path, profile/version, base revision, before-file
   hashes, source/test ownership, dependency lock, worker image and resource bounds
   in the brief and selection. Update source/patch/worker admission, creator/child
   instructions, review context, receipts and resume checks consistently for API
   and subscription routes that are actually selected. An unsupported route must
   refuse clearly. Provide an explicit owned-new-file creation path.
3. Preserve protected tests, creator ordering, independent critic/judge review,
   aggregate spending/invocation limits, bounded correction and one-use integration.
   A profile or template supplies no new model, network or filesystem authority.
4. Mos owns candidate authoring, isolated validation and revision-bound integration.
   Jarvis owns the locked runtime, editor service, durable mount, UID 50000 access,
   authenticated readiness, supervision and recovery. The private research project
   owns its importable domain package, source, fixtures and approved results.
5. Use clean staging for Mos and a declared publication boundary to the live private
   research checkout. Keep runtime caches, environments and generated artifacts
   outside the clean candidate checkout. Do not silently weaken the broker's
   ambient-file checks. Specify and test any required broker change independently.
6. Prefer Mos running on the notebook host against the declared research location.
   If it runs elsewhere, design an explicit reviewed synchronization step: `-C`
   alone cannot access a remote volume. Keep provider credentials on their existing
   host transport boundary; install no provider clients/credentials in the notebook
   image merely to edit files, and give the candidate worker no Docker socket.

Non-goals: replacing Jupyter, public apps, multi-user collaboration, arbitrary
repository support, automatic notebook-to-batch promotion, new provider authority,
or production-effectiveness claims from synthetic fixtures.

## Shared source and execution contract

**Owner-selected credential placement, 2026-12-20:** Jarvis will use an external
research GitHub broker under JPR-035–039 and ADR 0003. Mos and candidate workers
receive no GitHub token, App key, forwarded agent, credential-helper endpoint or
reusable broker-write session. Local candidate integration remains under Mos's
existing controls; remote publication is a separate operation approved through
an independently authenticated human host client, bound to exact repo/base,
source content, branch/PR intent, expiry and operation ID. Start with bounded
metadata reads and approved-snapshot publication to a broker-owned branch/draft
PR. This is not generic Git transport or a replacement for Mos's trusted VCS
broker. Preserve uncertain remote effects without replay. MJI-004/005 can pass
local integration before the optional GitHub adapter is qualified in Jarvis
JPR-038; do not report local acceptance as GitHub publication acceptance.

Native `.py` notebooks live under `notebooks/marimo/` in the private research repo;
Jupyter sources remain separate. Jarvis's ignored platform `notebooks/` directory
is not the source publication target. Use native `marimo.App()`/cell structure,
preserve cell options and declared dependencies, and keep reusable logic in the
research package. Guidance must cover unique global definitions, acyclic cell
dependencies, cell inputs/returns, local underscore variables, explicit data dates,
and the limitations of cross-cell mutation. Deliver the template and guidance in
the actual admitted model context; merely creating `AGENTS.md` is insufficient.

Validate a candidate against a pinned marimo version and the relevant Jarvis and
research dependencies. Run structural diagnostics (`marimo check --strict`, after
checking the selected CLI), protected domain tests, and bounded clean headless
execution with deterministic assertions. HTML export is an additional execution
and presentation check, not a substitute for assertions. Use synthetic local
fixtures initially, no cloud credentials/network, a read-only worker filesystem
with bounded scratch, no host mounts, and explicit CPU/memory/process/time/output
ceilings. Qualify the new worker identity; old pure-Python evidence does not extend
automatically. Stop on unmet resource limits rather than silently widening them.

Publication checks the expected live revision and content immediately before
applying approved source. One writer per notebook is the initial contract. An
intervening browser save, stale revision or changed source blocks publication;
never overwrite or merge it silently. Test new-file collisions and interrupted
publication. Retain known applied source/commit and uncertain effects durably;
cold resume must not retry a write or reset a model budget.

Jarvis runs `marimo edit --watch` against the published file. External saves
normally mark affected cells stale; keep that lazy behavior initially and make
the researcher's run action explicit. Autorun is a separate reviewed choice.
Reactive recomputation must not duplicate cloud writes or batch submissions.

## Ordered milestones

All rows are not started. Owners below are accountable roles pending assignment.

| ID / dependencies | Deliverable | Acceptance evidence | Owner |
|---|---|---|---|
| MJI-001 / none; coordinate JPR-024 | Decide notebook patch format, profile, worker capabilities, publication boundary and permitted dependencies; record ADR/threat model and frozen fixture protocol. | Explicit new-file and existing-file contracts; no blanket relaxation of pure-source or ambient-file policy; concrete worker limits and authentication/access decisions. | Mos maintainer + Jarvis maintainer |
| MJI-002 / 001; JPR-025 runtime fixture | Add notebook profile across brief, patch, worker, selected live routes, delivered guidance and receipts. | Native notebook and shared module accepted under new profile; unchanged pure profile rejects them; unsupported/changed profile, forged ownership and protected-test mutation fail; known-good template round-trips. | Mos runtime maintainer |
| MJI-003 / 002; JPR-031 | Execute immutable candidate checks in pinned Jarvis-compatible worker; expose bounded diagnostics to correction and review. | Duplicate definitions, cycles, missing dependencies and wrong expected results fail; deterministic fixture passes; timeout/output bounds, no credentials/network and cleanup pass; failed execution blocks integration. | Mos execution maintainer |
| MJI-004 / 003; JPR-032 | Publish approved source from clean staging to the declared live research checkout with expected-revision/content checks. | New file, existing cell and shared transform work; concurrent browser save, stale tree, wrong path/UID and cache contamination fail safely; cancellation/lost acknowledgement and both-store resume retain no-replay semantics. | Mos VCS maintainer + Jarvis workspace maintainer |
| MJI-005 / 004; JPR-033 and JPR-024–029 | Run one fixture through Mos authoring, validation, approved integration, browser watch and explicit cell execution. | Same source/lock/image/fixture identities; saved browser code matches approved file; expected table/chart result, save/reopen and restart pass; original Jupyter fixture still passes. | Both maintainers + research owner |
| MJI-006 / 005; JPR-030,034 | Qualify selected installed Mos route and opt-in Jarvis GCP pilot; update documentation, release evidence and rollback. | Exact release/profile evidence; source survives host replacement/restore; incompatible profile/runtime refuses; rollback restores compatible source/runtime/configuration; explicit scope before wider use. | Release maintainers + operator |

The Jarvis runtime skeleton and Mos profile spike may proceed independently
against the same fixture. Component milestones do not close the joint gate.
No paid qualification or cloud pilot is authorized by this planning update;
future runs use the existing explicit scope and budgets. No calendar estimate or
additional human approval step for ordinary authorized engineering is introduced.

## Joint acceptance and later runtime inspection

The first slice uses a synthetic local dataset, pure shared transform, table/chart
and explicit expected result. Mos changes a cell and the transform, validates in
clean staging, reviews and publishes, then the browser watches the exact saved
file and reproduces the expected output. Negative cases cover invalid dataflow,
execution failure, concurrent saves, stale authority, missing mounts, incorrect
ownership, cancellation and lost publication acknowledgements. Health probes must
not execute user notebooks. Recovery and rollback extend the same fixture in the
GCP pilot, including current source compatibility with the restored runtime.

Retain code revision/content identity, lock hash, worker and Jarvis image digests,
fixture checksum, bounded test/execution outcomes and applied integration status.
Operational health adds configuration fingerprint and host-image identity. Keep
private notebook outputs, tokens and credentials out of public evidence.

For live variable/error/UI inspection after the initial slice, evaluate marimo
pairing or its experimental MCP interface. This is a separately selected adapter
with owner/notebook scope, authenticated endpoint, data-egress policy, tool
allowlist, execution limits and cancellation/recovery tests. Existing data-MCP
support does not establish marimo compatibility. File authoring does not require
browser automation or a runtime-inspection adapter.

External references, checked in the 2026-12-20 survey; recheck against the pinned
installed version: [external file watching](https://docs.marimo.io/guides/editor_features/watching/),
[reactivity](https://docs.marimo.io/guides/reactivity/),
[CLI validation/export](https://docs.marimo.io/cli/),
[coding agents](https://docs.marimo.io/guides/generate_with_ai/), and
[experimental MCP](https://docs.marimo.io/guides/editor_features/mcp/).

## Planning verification and handoff

Selected guidance: `templates/WORK_NOTE.md` for scope/evidence/handoff and
`docs/AGENTIC_VERIFICATION_GUIDE.md` for bounded verification. This is a documentation
change, not implementation or release approval. Complete on consistent milestone
dependencies, local links/anchors and clean diff checks; no inference or cloud
execution is needed. Runtime tests and full build/release gates belong to the
implementation milestones; no skipped gate is a pass.

Next smallest action: assign owners and freeze MJI-001/JPR-024 with the synthetic
fixture, then implement the Jarvis runtime skeleton and Mos profile slice.
For GitHub publication, coordinate Jarvis JPR-035's human identity, App custody
and operation schema before implementing a Mos adapter. The external broker is
the selected placement; direct credential injection is not a fallback.
