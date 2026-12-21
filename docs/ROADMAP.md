# Delivery roadmap

**Native marimo notebooks in Jarvis, 2026-12-20 — planned; not implemented:**
[Plan §33](mos-eisley-plan.md#33-marimo-notebook-authoring-in-jarvis) and the
[cross-project delivery plan](MARIMO_JARVIS_PROJECT_PLAN.md) define MJI-001–006.
First qualify a synthetic native notebook in a Jarvis-compatible runtime and a
separate Mos notebook coding profile. Then qualify isolated candidate validation,
revision-checked publication to the private mounted checkout, browser watch,
cancellation/resume and operational recovery. Preserve `pure_python_v1` and the
existing review, containment and spending controls. Jarvis's JPR-024–034 own its
runtime/service/workspace work; neither project's component completion closes
the shared acceptance gate. Pairing/MCP runtime inspection is a later optional
adapter, not a prerequisite or an existing capability.

**Research GitHub credential placement, 2026-12-20 — selected; not implemented:**
Jarvis JPR-035–039 adds an external research credential broker. Mos will keep local
integration separate from exact-content approved remote publication through an
independently authenticated host client. No GitHub credentials or reusable broker
write session are supplied to notebooks, Mos or workers. See the
[notebook delivery contract](MARIMO_JARVIS_PROJECT_PLAN.md#shared-source-and-execution-contract).

**Model-role clarification, user direction 2026-09-13:** the normal workflow assigns
three distinct models to author, critic and judge. The user controls credentials,
spending and machine authority; no additional human authorizer, observer or launch
reviewer is required. See [plan §7.7.1](mos-eisley-plan.md#771-model-review-roles-and-operator-authority),
which supersedes conflicting G2 staffing requirements in the historical status below.

The next G2 implementation item is an operator-authorized review path that binds
the three-model roster and separates contexts while retaining guidance, conformance,
quorum, spending, one-use dispatch, cancellation and evidence checks. Existing signed
probe/campaign APIs and the staged launch-signature gate do not yet implement that
operating model. Preserve their historical evidence semantics; use explicit new
contracts for model review and operator authorization. Validate a recorded
author → critic → judge flow before a budgeted live demonstration. The proposed
Sol-only probe campaign is a component conformance test, not that three-model demo.

**Integrated project review, 2026-09-08:** adopt the revised
[adaptive reasoning design](adaptive-reasoning-routing.md) and
[adversarial review-loop project plan](adversarial-review-loop-project-plan.md)
under [plan §26](mos-eisley-plan.md#26-integrated-project-review-and-delivery-contract).
The [review](PROJECT_REVIEW_2026-09-08.md) records gaps, decisions and local checks.
These extensions entered the roadmap as planned work; their current implementation
status is recorded below. Execute this dependency order alongside the existing
capability workstreams:

**G0 completion, 2026-09-13:** the offline contracts, cumulative measurement,
profile diagnostics and private replay gate are implemented and reviewed in
[the G0 milestone review](G0_MILESTONE_REVIEW.md). This does not enable G1 task
continuation, compaction or pressure behavior.

| Order | Next deliverable | Gate |
|---|---|---|
| G0 — complete | Clause/decision/outcome and work-unit/checkpoint contracts; cumulative context metrics; offline instruction/tool-profile diagnostics | Accurate private records, replay, disclosed omissions, required-input and budget-reset negative fixtures |
| G1 — complete | Recorded conversation/review and sealed plan-reading experiment; bounded task lifecycle, author compaction, checkpoint continuation, work-unit-owned profiles and pressure indicators | No early reveal, revision invalidation, cancel/resume; fresh-context continuation detects changed tree/tests and preserves outstanding work and aggregate budgets |
| G2 — exact profiles qualified; production launch separately gated | Maintain the qualified private live read-only critic/judge paths; require exact launch admission for any target call | The private Luna profile at commit `3b32f14` has three qualifying `accept` slots and accepted reconstruction. The separate [owner-operated G2 closeout](G2_OWNER_OPERATED_CONTRACT.md) records a signed Terra/Sonnet/Opus two-provider campaign and admitted launch for its frozen profile. The [conversation live-review integration](CONVERSATION_LIVE_REVIEW.md) can present an explicitly selected, separately admitted launch in the TUI; a new brief or release image needs its own qualification and release-candidate evidence. None is general activation. |
| G3 — planning boundaries implemented; all study execution deferred until production | Prepare an affordable real-task utility study and, if useful, the narrow objective-oracle protocol; do not enroll or run either before product launch | Documented launch and actual ordinary production operation plus a separately approved, feasible preregistered sample/spend design, protected holdout and real owner-task outcomes; quality gates before savings claims; broad ordinary-task qualification remains open |
| G4 — isolated correction path accepted; full workflow open | Commit `f54e815` has a real signed correction child, isolated Git integration, passing final whole suites, an accepted OpenAI/Anthropic single-operator review under the signed one-human formal exception, reconciled spend, a signed G3 applicability decision, and Joshua's separate scoped creator acceptance. The original branch remains untouched | Qualify a real initial-child path under its own authority and evidence before claiming the entire creator-led G4 workflow; merge, release and activation remain separately gated |
| G5/G6 | Qualified simplification, then brokered routing | Paired quality/damage/cost gates; real signer/witness operations and atomic one-use dispatch |
| G7 | Advanced adaptive methods | Additional benefit and a separately reviewed statistical/activation protocol for transfer, output-budget routing, bandits or within-cohort adaptation |

The [G5 paired whole-task preregistration protocol](G5_WHOLE_TASK_STUDY_PREREGISTRATION.md)
records the comparison and analysis rules that can be fixed before outcomes. Its
study-specific numeric thresholds, sampling design, independent groups, labels,
splits and feasibility calculation remain unset; no G5 study is sealed or qualified.
The [Stage-0 design packet](G5_STAGE0_BEST_PRACTICES_DESIGN_PACKET.md) specifies
the proposed source-backed sampling and review procedure, pending actual
custodian inputs and independent approval.

**Continuous production study, 2026-09-25 — planned:** [plan §26.6](mos-eisley-plan.md#266-continuous-production-study-and-calibration)
adds three separately gated levels after the applicable provider and execution
boundaries: (1) owner-scoped live measurement of a fixed policy, (2) bounded
randomized production comparisons among already-qualified policies, and (3)
recurring calibration on mature prior-window evidence with a fresh future holdout
and independent promotion for each immutable policy version. The independent
grading rubric stays fixed across levels and cohorts. These levels add no runtime
authority today. Each cohort needs its own prospective manifest, feasible
sample/spend design, durable assignment record, owner isolation, safety monitor,
and tested stop/rollback path. Newly fitted policies stay shadow-only until G5
qualification; within-cohort adaptive selection needs the separate G7/R4 gate.
See [ADR 0009](adr/0009-continuous-production-evaluation.md) for the decision and
operational consequences.

**Study timing, 2026-09-28:** Joshua directed that no studies begin or continue until
Mos Eisley is in production. [ADR-0011](adr/0011-defer-studies-until-production.md)
defers G3, G5, the narrow oracle proposal and all continuous production cohorts.
Before launch, source audits, protocol drafting, fixture tests and product
qualification remain engineering preparation only. No case enrollment, study
assignment or outcome-bearing study run is authorized; launch alone will not
authorize one. Capabilities dependent on G3/G5 evidence remain gated.

Joshua's 2026-09-27 [real-outcome criterion](PRODUCTION_OUTCOME_ACCEPTANCE.md)
requires mature, verified outcomes of actual owner-authorized tasks for any
production effectiveness, harm or savings decision. Fixture, oracle and benchmark
results stay in preproduction calibration or diagnostics; no production outcome
cohort is present. The fixed-policy measurement, bounded live comparison and
recurring promotion levels remain planned and separately gated.

**Exact G4 correction-path qualification, 2026-09-27:** integrated commit
`f54e815` has a replayed real production correction-child receipt, passing
protected creator and frozen reviewer whole suites, an accepted OpenAI/Anthropic
single-operator review, the signed ADR-0008 formal-review exception, and settled
review spend. Joshua signed the exact ADR-0009 applicability decision: the G3
empirical comparison is outside this one-task correction-quality claim. This is
not a G3 study pass or full initial-child qualification. Joshua separately
signed and replay-verified acceptance of only the isolated correction-path
qualification (`931bd68d04c3…`). The entire G4 workflow remains open pending
a separately qualified real initial-child path; this acceptance gives no merge,
release, activation, provider-call or spending authority.

G1 can proceed alongside G2. Keep lookup/cascade experiments offline until
qualified; retain fixed measurement components and full initial judging. Do not
remove reviewers based on overlap or learn correctness from judge/test proxies.
The G3 statistical-method reviewer is now Joshua Myers under the disclosed
owner-conducted exception in [ADR-0008](adr/0008-g3-owner-statistical-review.md).
His actual review remains pending; independent label grading and all other G3
gates remain required.

The [single-human objective-oracle direction](adr/0010-g3-single-human-oracle-study.md)
is approved for planning only; execution waits for product production launch.
No source, oracle, revised verifier, signed labels, cohort or study spend is
approved by that decision. Its possible claim is limited to the audited
oracle-verifiable frame.
That study cannot stand in for the real-task production outcome criterion.
The [Juliet source audit](G3_JULIET_SOURCE_AUDIT.md) verified the public archive
and identified answer leakage, related cases and oracle limitations; no study
cases or labels have been admitted from it.
The [SWE-rebench V2 full-release audit](G3_SWE_REBENCH_FULL_SOURCE_AUDIT.md)
verified all 32,079 source identifiers and repeated one public oracle with
independent-parser and wrong-repair controls. Rights, leakage-safe task views,
broader oracle validity, dependence and six-arm feasibility still deny G3
source enrollment. The public identifier manifest grants no holdout authority.
The [bounded candidate frame](G3_SWE_REBENCH_CANDIDATE_FRAME.md) now freezes
four issue-only task packets from a deterministic 12-row inspection batch,
with original-issue and base-license checks. The subsequent
[execution-view audit](G3_SWE_REBENCH_EXECUTION_VIEW_AUDIT.md) verified four
pinned base trees and isolated workspaces. Policy-bot passed three fresh
offline base/gold/wrong whole-suite rounds; carapace, osv-scanner and revive
failed their declared whole-suite oracles. Rights, historical exposure,
dependence, six-arm feasibility and owner method review remain open; none of
the four is enrolled or production evidence.

All work retains the user-owned data, no-history-retrieval, containment and spending
contracts. §26.4 provides dependencies and §26.5 the negative acceptance matrix.

**G4 first offline slice, 2026-09-24 — immutable blind package freezer
implemented:** the `g4-freeze-reviewer-test-package` boundary binds exact plan,
interface, rubric and creator-approval reference identities to every declared test,
fixture, input, expected value, parameter, oracle and collection setting. It embeds
the package bytes in a canonical content-addressed artifact, rejects unsafe filesystem
aliases, unselected tests, vacuous execution counts and undeclared skip/xfail markers,
and grants no execution, implementation-binding, write, VCS, credential, network,
provider, correction or acceptance authority. Replay verification does not extract
or execute the package. Static marker checks and self-described blindness are not
semantic or independence proofs; authenticated derivation, isolated execution/count
receipts, known-good/known-bad controls and bounded correction remain open. See
[the package contract](G4_REVIEWER_TEST_PACKAGE.md) and
[verification record](G4_REVIEWER_TEST_PACKAGE_VERIFICATION.md).

**G4 second offline slice, 2026-09-24 — allowlisted implementation binding
implemented:** an immutable record now binds the canonical reviewer package before
and after inspection to a complete regular-file inventory under declared source
roots, exact dependency lock/build metadata, source-revision claim and a declarative
direct-symbol adapter. All reviewer Python files must use the exact synthetic adapter
exports; direct target-package imports, wrappers, monkeypatches, substitution and
result interception fail closed. This slice neither executes nor attests Git,
dependency completeness, dynamic Python behavior or acceptance. The isolated runner,
observed counts, known controls and trusted VCS/E2 gate remain open. See
[the binding contract](G4_IMPLEMENTATION_BINDING.md) and
[verification record](G4_IMPLEMENTATION_BINDING_VERIFICATION.md).

**G4 third offline slice, 2026-09-24 — isolated execution, exact counts and known
controls implemented:** one canonical request now binds a frozen reviewer package,
immutable implementation binding, exact container image, role and deadline. The
product path sends only bound source/resource bytes over stdin to the existing
no-mount, no-network container and has no host fallback. A clean isolated child
generates the direct-import adapter, records exact counts and ordered test-ID digests,
and detects changed material. Private receipts revalidate current inputs after the
run. Paired controls require distinct implementation trees, identical package/
adapter/image/collection identities, a successful known-good and an assertion-only
known-bad failure. Candidate execution, repository/VCS writes, correction and
acceptance remain false. Trusted VCS/E2, authenticated custody, candidate dispatch,
bounded correction and final review remain open. See
[the execution contract](G4_ISOLATED_TEST_EXECUTION.md),
[verification record](G4_ISOLATED_TEST_EXECUTION_VERIFICATION.md) and
[threat model](G4_ISOLATED_TEST_EXECUTION_THREAT_MODEL.md).

**G4 fourth offline slice, 2026-09-24 — authenticated custody and trusted VCS/E2
provenance implemented:** domain-separated Ed25519 artifacts bind the exact creator
approval, blind reviewer-package custody, bounded child assignment/result and
read-only Git claim. Schema 1 separates human keys; ADR-0005 schema 2 records one
shared human operator without claiming independence, while the child key remains
distinct. The fixed-argv Git broker reconstructs exact base/child/final ancestry,
full-index binary patch, owned changed paths, complete bound blobs and clean
worktree, then rechecks `HEAD`. The final canonical record also binds the existing
known-good/known-bad controls. Physical identity/key custody, trusted external time,
candidate/correction dispatch, final whole-suite execution and independent review
remain open. See [the authenticated provenance contract](G4_AUTHENTICATED_PROVENANCE.md),
[verification record](G4_AUTHENTICATED_PROVENANCE_VERIFICATION.md) and
[threat model](G4_AUTHENTICATED_PROVENANCE_THREAT_MODEL.md).

**G4 fifth offline slice, 2026-09-24 — candidate execution admission and dispatch
implemented:** a separate domain-signed creator approval binds one exact candidate
request, authenticated provenance, control record, source revision, repository and
immutable image within a bounded local-clock window. Preflight replays the complete
lineage and current Git; dispatch replays it again, exclusively spends the approval
in a private persistent controller store, executes only through the existing
no-mount offline container and rechecks bound inputs/Git. Failed candidate tests
produce non-accepting receipts. The generic isolated runner rejects candidate
requests without this gate. This is not coding-child dispatch, correction, final
whole-suite testing or independent review, and no production use is approved. See
[the candidate execution contract](G4_CANDIDATE_EXECUTION.md),
[verification record](G4_CANDIDATE_EXECUTION_VERIFICATION.md) and
[threat model](G4_CANDIDATE_EXECUTION_THREAT_MODEL.md).

**G4 sixth offline slice, 2026-09-24 — bounded correction evidence gate
implemented:** schema-2 isolated observations retain exact failed-test IDs. Two
separately approved candidate receipts must reproduce matching assertion failures
on one unchanged source/package/image. An enrolled judge signs a full-ID triage,
and the creator signs one exact path/budget/deadline-bounded cycle. An exclusive
private claim and stored completion carry at most two cycles and conservative
aggregate allowances across resume. Completion requires a renewed full custody,
Git and candidate chain with unchanged approved plan/creator-test digests, reviewer test bytes,
adapter and static dependencies. It grants no coding-child or provider dispatch,
repository/VCS write, final-review bypass or acceptance. Critic-quorum evidence
is only hash-bound here, not authenticated; actual correction execution, measured
spend and final independent review remain open. The clean installed-wheel smoke
passed 1,832 tests, but that does not grant production authority. See
[the correction contract](G4_BOUNDED_CORRECTION.md) and
[verification record](G4_BOUNDED_CORRECTION_VERIFICATION.md).

**G4 seventh offline slice, 2026-09-24 — contained correction-child proposal
dispatch implemented:** a separately creator-signed order names the exact claimed
cycle, source revision, immutable image, child key, approved plan, brief, criteria, existing owned
source files, a read-only creator-test byte view and deadline. A task/cycle-unique private claim is spent before the
offline proposal source runs. The enrolled child signs the proposal; the host and
immutable no-mount container validate scope, byte changes and reported allowance,
then Git is replayed. The retained receipt contains the offer and signed proposal,
but applies nothing to the host and grants no provider, repository/VCS write or
acceptance authority. The callback and usage report remain trusted, not measured
production evidence. A clean locked installed-wheel smoke passed 1,834 tests;
the sandboxed aggregate source run did not pass. See
[the dispatch contract](G4_CORRECTION_CHILD_DISPATCH.md) and
[verification record](G4_CORRECTION_CHILD_DISPATCH_VERIFICATION.md).

**G4 eighth offline slice, 2026-09-24 — isolated correction write and Git
integration implemented:** a separate creator-signed exact grant and one-use
task/cycle claim gate the signed proposal's approved changed paths. The trusted
broker rejects checkout-unsafe trees, creates a new private detached worktree
outside the repository, overwrites only existing owned files, and makes one
local commit. It checks the exact parent, paths, bytes, patch, clean worktree
and unchanged original checkout; an enrolled VCS signer may attest the replayable
record. It does not call a provider, merge/push, run final suites or approve the
code. At that slice, the production broker, renewed chain, final whole-suite and
independent review were still open. See [the integration contract](G4_CORRECTION_INTEGRATION.md) and
[verification record](G4_CORRECTION_INTEGRATION_VERIFICATION.md).

**G4 ninth slice, 2026-09-24 — separately authorized production coding-child
broker implemented offline:** a new creator signature binds the exact frozen
offer, OpenAI request/model/effort, policy, ledger, child and immutable image.
The shared ledger reserves conservatively before one isolated, tool-free provider
attempt, then checks provider usage and settles or retains exposure. Only a valid
bounded proposal is signed by the enrolled child runtime; private response/audit
records replay against the existing correction dispatch receipt. No live call was
made to implement this slice, and no provider dispatch is authorized merely by
having code present. Actual separately approved live exercise, renewed correction
evidence, whole-suite execution, critic quorum and independent acceptance remain
open. See [the broker contract](G4_PRODUCTION_CODING_CHILD_BROKER.md) and
[verification record](G4_PRODUCTION_CODING_CHILD_BROKER_VERIFICATION.md).

**G4 tenth slice, 2026-09-24 — final creator/reviewer whole-suite gate implemented
offline:** a separate creator signature binds a passing authenticated candidate,
the complete protected creator-test Git bytes and frozen reviewer package, two
exact requests, code revision and immutable image. One private claim precedes
separate isolated whole-suite runs; exact counts, ordered reviewer-test identities
and post-run Git replay determine a non-accepting result. The creator path accepts
direct implementation imports without weakening the reviewer adapter boundary.
Only fixture runs used a fake Docker transport; no production candidate or live
provider call ran. Actual passing final suites, renewed correction evidence,
critic quorum, independent review and any applicable G3 quality gate remain open.
See [the final-suite contract](G4_FINAL_WHOLE_SUITES.md) and
[verification record](G4_FINAL_WHOLE_SUITES_VERIFICATION.md).

**G4 eleventh slice, 2026-09-24 — offline independent-review evidence gate
implemented:** a creator-signed exact-subject roster and domain-signed critics/judge
are replayed against approved plan bytes, complete base-to-final Git diff and a
passing final-suite receipt. Two-family quorum, source citations, all critic
artifact hashes and deterministic verdict rules fail closed. This authenticates
enrolled attestors, not real provider lineage or independent human review; it
does not grant acceptance or any live call. External accountable review, actual
provider/child/final-suite exercises, renewed correction evidence and applicable
G3 quality gates remain open. See [the independent-review contract](G4_INDEPENDENT_REVIEW.md)
and [verification record](G4_INDEPENDENT_REVIEW_VERIFICATION.md).

**G4 first qualification preparation, 2026-09-25:** the owner approved the
corrected gate-code commit `752c350` in conversation. A separate local
`linux/arm64` image was built and checked from that clean source, and an isolated
target base with draft plan, protected creator tests, blind reviewer-test draft
and source-level known-good/known-bad checks was prepared. The owner approved
the exact draft plan and creator tests in chat with a $10 cap and a
2026-09-26 23:59 Eastern deadline. Joshua subsequently signed the exact creator
approval and separate reviewer custody under single-operator self-review mode.
The reviewer package was frozen with the signed approval as an exact reference
and replay-verified. The original collection settings failed before a receipt;
the corrected v2 package and separately signed v2 custody now bind the same
reviewer test bytes. Distinct fixture bindings and paired no-network known
controls have replay-verified: five good passes versus two known-bad assertion
failures. Joshua then signed a zero-spend seeded assignment; a disclosed
assistant-authored partial child fixture and separate host handoff form three
distinct target commits, and the task-scoped fixture key signed the seeded
result. Joshua signed the exact read-only Git claim; the assembled offline
record replay-verified against the current clean target and paired controls.
This does not qualify a real initial-child run. Joshua separately signed the
first exact one-use candidate grant. Its no-network dispatch consumed the
claim and produced replay-verified receipt `6d08b811…`. A separate exact
grant and distinct claim produced second receipt `43c2e9d8…`; both replayed
against the same clean bound source and each ran 5/5 tests with the same two
assertion failures and zero errors. The correction-gate pair validator accepted
the matching failure IDs. Offline source-level review found one omitted half-up
term in the bound source and classified both IDs as implementation defects
against the signed plan. Joshua's single-operator signed triage `aa87ff09…`
covers both reproduced IDs and binds the disclosed agent-authored,
non-independent critic review. Its signature verifies against the enrolled key,
but it grants no correction dispatch or acceptance authority. No real
child/provider call, two-family critic result or final-suite run exists. The
[preparation packet](G4_QUALIFICATION_PREPARATION_2026-09-25.md) fixes the
identities and the ordered preflight; it grants no live or release authority.
Joshua then signed exact zero-provider-spend cycle-1 approval `07e21f2c…`;
one private claim and canonical admission `ad4fb9e9…` replay-verified against
both spent candidate claims and current target Git. No child dispatch or
repository write was authorized.
Joshua then signed exact offline correction-child dispatch grant `da0f4a2e…`.
The pinned controller's read-only offer preview `418e0181…` checked the
protected creator-test byte view and current Git. No dispatch claim, child
proposal, provider use or host write followed from signing alone.
Under a later explicit request, one contained offline dispatch consumed its
one-use claim. Receipt `d3c30c12…` and child-signed proposal `31a7aa29…`
replay-verified against the grant, admission and current clean Git. The
proposal was a disclosed deterministic, agent-authored fixture, not a provider
child. It changed only the in-memory owned source bytes to add the half-up
term; the no-network worker accepted the scoped proposal and removed its
container. No provider call, host repository write, integration, final-suite
pass or acceptance occurred. The claim cannot be reused.
Joshua separately signed exact isolated integration grant `90a794b7…` for
only the child-signed replacement of `src/quote_lab/price.py`. One private
claim was consumed before Git wrote detached commit `0cc8419`, directly atop
the signed source `6f2551d`; the original target branch stayed clean and
unmoved. Canonical record `54d8a705…` and Joshua-signed VCS attestation
`f50a4cea…` replay-verified against the complete upstream chain, exact patch,
worktree and Git blobs. No provider call, final-suite pass, independent review,
branch merge/push or acceptance follows. The integration claim cannot be reused.
For detached correction revision `0cc8419`, the pinned binder replay-verified
new binding `964f53fe…` against the unchanged frozen package and the corrected
source bytes. Trusted read-only Git claim `e291e6b4…` reconstructed complete
blobs and retained the disclosed seeded-child ancestry. Joshua signed the
renewed VCS claim `fb0ed525…`; authenticated provenance `7f6bee4c…` assembled
and replayed against current clean Git. It matches the signed integration
record's commit and tree. This is not a real provider-child result, a final-suite
result or acceptance. A separate creator-signed approval `36cc69a1…` admitted
one offline candidate run on the corrected detached revision. Its receipt
`3736d1b0…` replay-verified against the third claim and unchanged clean Git:
all five frozen reviewer tests executed and passed, with zero skips/errors and
worker cleanup `removed`. This passing candidate receipt is prerequisite test
evidence for a separately approved final whole-suite run. Joshua signed that
exact offline grant `dba1f401…`. One final-store claim preceded separate creator
and reviewer runs in the pinned image; each executed 5/5 with zero
failures/errors/skips. Combined receipt `a2771933…` replay-verified against
complete protected creator Git bytes, frozen reviewer identity, current clean
source and the claim; both containers were removed. This remains an expressly
seeded initial-child exercise, not an actual provider-child result, independent
review or acceptance. The next boundary is a separate review of the exact plan,
full diff and passing final-suite receipt.

**G3 start, 2026-09-21 — fixed-matrix feasibility preflight implemented:** the
offline `eval-feasibility` boundary binds an exact candidate grid, quality gate,
comparison strata, repetitions, route-specific worst-case costs and case/assignment/
spend ceilings. It computes the least expensive best-case clean/defective evidence
under the existing group-mean Hoeffding/Bonferroni design before packet construction
or provider spend. It reproduces §26.3's result that the example's clean half alone
needs 1,732 groups per profile/split, 13,856 cases and 249,408 assignments, while the
complete clean-plus-defective lower bound needs 27,712 cases and 498,816 assignments.
The content-addressed report denies execution, promotion and routing authority. A
passing lower bound is not an approved study: real signed labels, a production policy
seal, protected holdout custody and the matched session-policy outcome report remain
open. See [evaluation](EVALUATION.md) and the
[G3 verification record](G3_FEASIBILITY_VERIFICATION.md).

**G3 study-design boundary, 2026-09-21 — implemented, empirical inputs open:**
metadata-only Ed25519 label claims now require two distinct enrolled grader keys and
exact agreement before eligibility. Disagreements and unknown selection or label-
observation probabilities remain explicit exclusions. The context policy fixes the
existing baseline, the full bounded-context candidate, every single-component
ablation, all eight required outcomes, complete cost scope and baseline retention on
inconclusive results. Neither command accepts a dataset or session path, and every
artifact denies execution and promotion authority. No real signed G3 catalog, trust
policy or reviewed arm/resource identities are present in the repository; the current
production eligible-label count is therefore zero, not a fixture-derived claim. See
[G3 context-study policy](G3_CONTEXT_STUDY.md).

**G2 live-path evidence, updated 2026-09-24 — qualification complete; production
launch separately gated:** a freshly approved standalone campaign at `b3357aa` carried one frozen
deadline-composition brief through three native strict-schema Luna/low critics with
threshold two and one conditional judge. One critic was retained as
`invalid_evidence`; two valid empty critiques preserved quorum without retry, and the
judge returned `accept`. The signed observation and complete standalone bundle replay
successfully, all 24,032 micro-USD settled locally, and all four workers were removed.
This closes the missing successful end-to-end V-007 example.

A later wholly fresh campaign bound to commit `0010970a` and production image
`sha256:25fd33683fbe4418c3f290e55e61b8ee623b224821ecc02e689f2944dacd9504`
completed all three precommitted slots with authenticated observations, accepted
campaign reconstruction, 30,995 micro-USD in settled local charges and complete
worker cleanup. Its review verdicts were `reject`, `revise`, `reject` and identified
an overbroad 30-minute preparation window plus ambiguous revision wording. Those
findings were accepted and corrected offline by restoring the 10-minute ordinary
default and requiring a sealed `formal_campaign` scope for 30 minutes. A fresh
`6d079ca` campaign then stopped terminally after slot 1 identified implicit deferred-
judge scope inheritance. Exact commit `9300de46bc67bcbfeccdee061599130cceae8d17`
binds and rechecks that scope and hardens the formal-campaign test window. It is now
rebuilt and verified as Linux/arm64 image
`sha256:c7f634464887b534de8ee6b803c52c3fe65afb665b0314db2e9385c77e16b990`.
Its fresh campaign stopped in slot 1 before judge dispatch because critic execution
and the manual judge ceremony shared one controller wall clock. The offline
correction now binds a fixed formal-only judge-approval grace, preserves the active
execution remainder and settles an exact unused judge allowance on graceful terminal
exit. Commit `2ed7f11b19cc7cf470c722207a40219f87f88b97` and image
`sha256:d95f18387072025dbc80a8e815f9dcf9b6a4a64ec0176bfdad8c8e141850f46a`
then completed a wholly fresh three-slot campaign with accepted evidence, 82,475
micro-USD in settled local charges and all 12 workers removed, but all three code
verdicts rejected. Offline reassessment found two genuine defects among 13 correlated
upheld claims: standard schema-1 paths incorrectly received formal cleanup, and
inspection did not require formal scope for the cleanup marker. Claims that transfer
breaks terminal recording, the approved grace violates the wall contract, or
unrelated ledger rows satisfy cleanup were rejected against executable behavior.
The correction now restores standard hold/schema-1 behavior and requires an exact
formal schema-2 start/envelope for cleanup attribution. Commit
`24704aa6fc4aadba2dcec79b8f83bae44f01a02d` and production image
`sha256:57f1d71b1ca14d5bf077262fae86b258ea4bbb07a2fba20c52ba3e07a3281200`
then completed a wholly fresh three-slot campaign with accepted authenticated evidence,
71,309 micro-USD in settled charges, all 12 workers removed and zero retries. All
three code verdicts rejected on nine correlated versions of one claim: that a
schema-2 controller could have non-formal preparation scope and retire the allowance.
Offline source reassessment rejected that counterexample as unreachable through the
supported controller or production-live APIs: authorization schema is derived from
the immutable envelope scope, preview validation enforces the equivalence, and live
conformance refuses unbound formal execution. Joshua Myers formally accepted that
disposition on 2026-09-23 and directed a wholly fresh campaign without a readability-only
code change. The retained verdicts remain unchanged, and the new direction grants no
financial, credential, dispatch or launch authority without its exact separate ceremony.
That later campaign at `326dafe` completed all three authenticated slots, settled
63,461 micro-USD, retained zero unresolved entries and removed all 12 workers, but its
`revise`/`reject`/`reject` verdicts did not qualify the subject. Offline source
reassessment rejected the mutable-binding claim (the binding inherits the frozen
scalar base contract), rejected a separate campaign-ID requirement (the independent
seal digest is the content-addressed identity), and identified existing post-start
seal-tamper terminal coverage. It accepted one narrower evidence gap: no focused
terminal cleanup regression directly asserts denial for a start before sealing or at/
after the earliest committed expiry. Direct regressions now close that gap: both
boundaries preserve the exact held allowance, record no retirement and make no judge
call. Repository gates are complete; commit and exact-image rebuild precede any new campaign
ceremony; no retry or live authority follows from the operational acceptance.
The boundary-test correction was committed as `3b32f1426ce067696307c3ea4a96ef61ea583411`
and rebuilt as production image
`sha256:3f67fa22ae6ede838269a292ad507e6441d6a5d084fbf5a2c6077ea125be8653`.
A wholly fresh campaign bound to those exact artifacts then completed all three fixed
slots with `accept` verdicts and no findings or required changes. Slot 2 retained one
`invalid_evidence` critic while its two valid critics preserved the precommitted
quorum without retry. Fresh reconstruction accepted all three signed observations;
32,226 micro-USD settled locally, every ledger is unblocked with zero unresolved
entries, and all 12 workers were removed. This satisfies plan §26.4's G2 live
read-only qualification exit. It does not create a production launch decision, and
this work does not reuse the time-bounded campaign as dispatch authority; any target
live call still requires a separate current launch ceremony and ledger.
Every campaign remains evidence only for its exact artifact and is not launch authority.
See [the standalone record](LIVE_REVIEW_DEADLINE_RETEST_2026-09-21.md)
and [the formal campaign record](LIVE_REVIEW_FORMAL_QUALIFICATION_2026-09-21.md), plus
[the cleanup-scope claim reassessment](REVIEW_CLEANUP_SCOPE_CLAIM_REASSESSMENT.md) and
[the binding-claims reassessment](REVIEW_CLEANUP_BINDING_CLAIMS_REASSESSMENT.md), and
[the accepted corrected qualification](LIVE_REVIEW_CLEANUP_BOUNDARY_QUALIFICATION_2026-09-24.md).

**Session-shape adoption, updated 2026-09-21 — G0/G1 implemented:** implement
[plan §6.7](mos-eisley-plan.md#67-bounded-tasks-and-milestone-context-lifecycle)
through the existing controller and private store. G0 freezes work-unit and
checkpoint schemas, measurement definitions, offline guidance/tool-profile
diagnostics and private replay. Six G1 slices now apply scoped tool views
and schema selection at request admission, separate reusable memory from temporary
task state, atomically close durable task boundaries into private checkpoints, and
claim/revalidate a bounded checkpoint continuation in a fresh conversation, and
reconstruct visible author compaction from retained originals. Advisory pressure
now reports exact category bytes, capacity, boundary growth, executed-tool patterns
and honest token availability without taking automatic action. Continued work units
now own exact private profile material, reconstructed and revalidated from the same
checkpoint archive before request admission;
see the [scoped-admission](G1_SCOPED_ADMISSION.md) and
[checkpoint-closure](G1_CHECKPOINT_CLOSURE.md) and
[fresh-context continuation](G1_FRESH_CONTEXT_CONTINUATION.md) and
[author-compaction](G1_AUTHOR_COMPACTION.md) and
[context-pressure](G1_CONTEXT_PRESSURE.md) and
[work-unit profile acquisition](G1_WORK_UNIT_PROFILE_ACQUISITION.md) notes. Preserve task-wide
budgets, outstanding steering, correction counters and uncertain effects across
handoffs. Advancing an already-authorized work unit
requires no new user confirmation. These controls do not enable a deferred tool or
execution capability.

The acceptance demonstration completes a milestone, writes a concise private
checkpoint, continues in fresh context, detects changed repository/test state and
finishes with required evidence and obligations intact. G3 compares this workflow
with the existing selection policy; smaller cumulative context or cost counts as
an improvement only after independent quality gates pass. Numeric guide heuristics
remain configurable evaluation candidates. Current `/context` schema-4 previews and
schema-6 saved admissions expose exact reconstructed and acquired derivatives.
The SQLite storage-resume checkpoint is a different metadata structure.

**Platform release direction, 2026-09-11:** version 0.1.0 adds a tested WSL2
deployment using the Linux backend; version 0.1.1 delivers full native Windows
parity. The detailed scope and release gates are in
[plan §27](mos-eisley-plan.md#27-windows-platform-release-contract).

| Release | Windows scope | Blocking evidence |
|---|---|---|
| 0.1.0 | Windows host through WSL2; Linux filesystem and Linux backend; no WSL1 or native-Windows claim | Installed-wheel conversation/storage/credential/Git checks and applicable Linux boundary suites on an actual Windows-hosted WSL2 environment |
| 0.1.1 | Native Windows parity for every capability advertised on macOS/Linux in the release | SID/DACL storage and migration, terminal/credentials, path/Git, Job Object lifecycle, native sandbox positive/negative suites, and installed-wheel CI on every advertised Windows version |

WSL2 support does not advance a feature's authority gate. Native Windows work follows
the same G4 containment and VCS prerequisites before TEST or WRITE is enabled.

**Historical native Windows survey, 2026-10-03:** the
[contract survey](NATIVE_WINDOWS_CONTRACT_SURVEY.md) recommends extracting only
`run.files.read_bounded` behind a typed platform boundary, preserving its current
POSIX behavior and wrapper, and adding actual Windows-native installed-wheel
import/refusal checks. Principal/schema migration and secure NTFS storage follow
as separate batches. The implementation records below describe subsequent work;
the survey itself does not qualify native CLI or platform support.

The first native-platform extraction is the
[bounded-reader contract](BOUNDED_FILE_READER_CONTRACT.md): an unchanged public
wrapper, qualified POSIX adapter and explicit native Windows refusal. Source/wheel
contract tests and a required Windows import/refusal job are provided; actual native
CI evidence is pending. Windows reading and the remaining platform contracts are
still unimplemented.

The next bounded §27.2 slice now implements
[tagged identity values and POSIX queries](PLATFORM_IDENTITY_CONTRACTS.md): immutable
UID/SID and full-width opened-object values, strict borrowed references, lazy
real-UID/fstat queries and explicit Windows refusal. Twenty isolated identity tests
are included in source/wheel smoke, and the scoped native job includes portable
values/import/refusal. Existing callers, schemas and ownership checks are intact.
[Verification](PLATFORM_IDENTITY_IMPLEMENTATION_WORK_NOTE.md) distinguishes local
evidence from pending native CI. Native read-only identity adapters, migration and
private-storage adoption remain separate batches.

The [candidate Windows principal adapter](WINDOWS_PRINCIPAL_WORK_NOTE.md) is the
next implemented sub-batch: bounded process TokenUser SID queries with
impersonation refusal and owned-token cleanup, portable faults and native
oracle/impersonation/handle-count tests from source and wheels. Candidate coverage
is 64-bit AMD64 Windows build 17763+; actual native qualification and accountable
selector admission remain pending, so the common Windows selector stays closed.
The [candidate local-NTFS opened-file adapter](WINDOWS_FILE_IDENTITY_WORK_NOTE.md)
now adds handle-only eligibility and full-width FileIdInfo queries, preserving
borrowed handles. Portable faults and native oracle/lifecycle/refusal tests run
from source and installed wheels. Actual native execution, extended storage
fixtures and accountable admission remain pending; migration and private-storage
adoption follow qualification.

The [migration inventory](IDENTITY_MIGRATION_INVENTORY.md) and
[proposed versioned design](IDENTITY_MIGRATION_DESIGN.md) now define the §27.2
artifact closure, owner namespace/wire forms, legacy preservation, recovery and
acceptance cases. The [inert codec batch](IDENTITY_WIRE_CODEC_WORK_NOTE.md) now implements strict
standalone wire forms and selected legacy compatibility fixtures, with source and
fresh-wheel tests. Namespace enrollment and storage remain the next prerequisites. Namespace/storage qualification precedes the first
same-owner single-memory preview/copy; graphs/SQLite and authenticated rebinding
follow separately. This is documentation completion, with
[verification](IDENTITY_MIGRATION_WORK_NOTE.md); runtime adoption, native admission
and accountable review remain pending.

The [namespace/storage contract](NAMESPACE_STORAGE_CONTRACT.md) now freezes a
minimal protected-record definition and read-only admission boundary, distinguishing
metadata/private-storage observations from enrolled authority. The
[pure namespace codec and fixtures](NAMESPACE_RECORD_CODEC_WORK_NOTE.md) now pass
focused source and dependency-free wheel checks. The
[POSIX root candidate](POSIX_ROOT_ADMISSION_WORK_NOTE.md) now has native macOS
source/wheel, real ACL and compiled ABI evidence; required Ubuntu/macOS CI is
prepared. The [POSIX fixed-child reader candidate](POSIX_NAMESPACE_READ_WORK_NOTE.md)
adds bounded record inspection and refusal/cleanup tests. Exact target qualification
and accountable admission remain pending. The
[Windows root security preparation](WINDOWS_ROOT_SECURITY_CONTRACT.md) defines a
[pure owner/DACL decoder and synthetic fixtures](WINDOWS_SECURITY_PARSER_WORK_NOTE.md),
now implemented, followed by borrowed-directory queries after identity
review and token-release uncertainty resolution; owned leases and relative child
reads remain separate. Protected custody, locking, publication
and recovery still precede enrollment writes. [The definition record](NAMESPACE_STORAGE_CONTRACT_WORK_NOTE.md)
claims no writer or public Windows selector admission.

**WSL2 qualification preparation, 2026-10-03:** the
[runner runbook](WSL2_QUALIFICATION.md) covers Windows-host setup, exact-candidate
wheel installation, upgrade/diagnostics/uninstall, and retained qualification
evidence. The installed `python -m mos_eisley.wsl2_preflight` diagnostic checks
recognized kernel metadata, resolved ext4 candidate mounts, non-root ownership and
private selected storage directories without reading their contents. Unit fixtures
and installed-wheel tests verify its rejection behavior; it grants no runtime
execution, containment, credential-store or platform-support authority. Actual
Windows-hosted WSL2 and all applicable §27.1 qualification gates remain pending.

**Application updates, 2026-09-12 — planned:** the finished product must notify
installed users when maintainers publish a compatible release and offer release
notes, Update now, Remind me later and Skip this version. Deliver a verified release
feed, bounded startup/periodic checks, `mos update check`, and guided `mos update`
with installation-method detection, saved-session restart and migration/recovery
checks. Publish the feed only after release packages pass their gates; branch pushes
do not notify stable users. Automatic discovery defaults on, installation requires
user action, and trusted user/admin policy can disable or centrally manage updates.
This is required release/distribution work alongside the conversation product,
separate from G2 and prompt-skill installation. See
[plan §28](mos-eisley-plan.md#28-application-update-notifications-and-guided-upgrades)
for privacy, integrity, platform and acceptance requirements.

**Codex-style installation, 2026-09-12 — planned:** users install with a short
terminal command and launch `mos` without cloning/building or configuring Python.
Deliver standalone shell and native PowerShell installers, an official npm package,
Homebrew distribution and verified direct-download archives, with platform scope
following §27 (WSL2 in 0.1.0; native Windows in 0.1.1). Include PATH/conflict handling,
first-launch provider setup, pinned installs and state-preserving uninstall. All
routes share release artifacts and §28's update flow. This is a finished-product
packaging requirement, separate from G2; distribution names/endpoints and clean
installed-package checks must pass before advertising commands. See
[plan §29](mos-eisley-plan.md#29-codex-style-installation-and-first-launch).

**External tmux workspace, 2026-10-02:** the optional
[guide](CONVERSATION_TMUX.md) and real tmux compatibility tests cover the existing
conversation interface alongside user-operated shells/watchers. Source and
installed-wheel CI require tmux. Platform qualification records must distinguish
macOS, Ubuntu CI and actual Windows-hosted WSL2; guide/test delivery alone does not
qualify every platform. This work can precede embedded terminals and does not
change execution authority or the Windows/update/install prerequisites. See
[plan §16.0.5](mos-eisley-plan.md#1605-optional-external-tmux-workspace).

**Homebrew cask, 2026-10-14 — planned:** deliver a macOS cask in the project tap,
then pursue default-tap acceptance so `brew install --cask mos-eisley` works on a
clean supported Mac without adding a tap. Qualify Apple Silicon and Intel native
artifacts, setup/chat/resume, Homebrew upgrades and state-preserving uninstall,
and migration from existing installation methods. The preview formula does not
complete this milestone. Default-tap acceptance is an external dependency; keep
the project-tap route available and do not claim the shorter command until public
installation passes. No delivery date is committed. See
[plan §29.4](mos-eisley-plan.md#294-homebrew-cask-installation-milestone).

The [macOS cask preparation](MACOS_CASK.md) defines the native DMG layout,
Developer ID/notarization requirements, cask update ownership, native development
builds and exact lifecycle/publication gates. The owner has no Developer ID;
ad-hoc preview artifacts fail Gatekeeper and quarantined execution. Development
images and disabled cask candidates are not installation or publication
qualification. Public cask availability remains blocked on Apple custody and
fresh signed native lifecycle evidence; existing rc.3 is retained unchanged.

**Embedded terminal emulator, 2026-09-20 — planned after Windows and updates:**
after native Windows parity, guided updates and supported installation journeys are
qualified, add named workspace/worktree-bound terminal panes that continue running
while hidden or while another chat is visible. Use PTYs on macOS/Linux/WSL2 and
ConPTY on native Windows, with exact process-tree supervision, bounded private
scrollback, safe reattachment, chat attachments and strict separation between user
input and model authority. This is post-Windows product work, not part of the
initial TUI or G2 live-review gate. See
[plan §30](mos-eisley-plan.md#30-post-windows-embedded-terminal-emulator).

**External tmux compatibility, 2026-10-03 — local macOS slice complete:** the
[workspace guide](TMUX_COMPATIBILITY.md) documents an optional user-operated
workspace and explicit detach/reattach versus durable resume. The installed-wheel
[smoke check](../tools/smoke_tmux.py) exercises real attached PTY clients under tmux
3.7c on macOS 15.1 arm64: drafts/paused queues, exclusive controller locking,
split/resize/zoom, Unicode, transcript navigation, literal slash paste,
queued-work cancellation, terminal restoration, server-loss resume and ordinary
launch without tmux on PATH. Linux and actual Windows-hosted WSL2 runs remain
pending; plan §16.0.5 is not fully qualified across its target platforms. No runtime
Mos change or embedded backend is introduced, and §§27–29 remain prerequisites
for the embedded-terminal phase.

**Product direction, 2026-09-06:** the primary experience is a persistent terminal
conversation launched with `mos`, following plan §16.0. Users can ask questions,
plan, request changes, steer ongoing work, and request independent review within
the same session as those capabilities become available. A minimal conversational
TUI and safe session resume are an early product workstream alongside item 3;
interface polish follows the working conversation under §16.0.6. This is planned
work, not an availability claim, and preserves the existing provider, spending,
quality, and containment gates.

**Terminal interface polish, 2026-10-14 — direction approved; local slices implemented:**
make the conversation cleaner and more professional, with Claude Code and Codex
as visual/interaction references.
Deliver a restrained shared visual system, compact header/status, readable
transcript and tool details, a clear multiline composer, and consistent session,
directory, diff and approval screens. Preserve visible capability/approval states
and qualify resize, narrow terminals, light/dark backgrounds, non-color use,
keyboard controls, draft/scroll preservation and packaged-app behavior. Begin with
before/after previews and finish with owner visual acceptance; no delivery date is
committed. The shared styling and conversation header/transcript/composer/status
slice and current-operation/error presentation are implemented locally. Activity
has observed elapsed time and keyboard-expanded details; errors retain actionable
guidance while updates preserve drafts/focus/browsing. The review/approval
companion is also implemented locally, with exact hash inspection, action/scope/reason labels and draft/focus-preserving dismissal.
The session picker, directory selector and both diff renderers also share the
visual system locally, with adaptive session pages, inspectable full identities,
consistent file markers and contextual diff controls. The
[combined local review](TERMINAL_INTERFACE_COMBINED_REVIEW.md) passed with no
blocking findings across the eight screens and narrow-terminal interactions.
Joshua accepted the combined visual result on 2026-10-14. Individual tool-call
telemetry and platform/publication gates remain pending.
See [plan §16.0.6](mos-eisley-plan.md#1606-clean-professional-terminal-interface)
and the [implementation note](TERMINAL_INTERFACE_POLISH_WORK_NOTE.md).

**Scriptable execution, 2026-10-21 — implemented; source and wheel checks passed:**
[The one-shot contract](SCRIPTABLE_EXEC.md) adds bounded strict UTF-8 stdin or
positional input, versioned NDJSON with one terminal result, stable exit codes
and explicit review verdicts through the existing conversation composition.
Source and installed-wheel journeys cover both stores and failure/cancellation
boundaries. Live operation still requires existing consent, exact authority and
spending admission; this adds no automatic launch or publication authority.

**Session recovery, 2026-10-22 — implemented; source and wheel checks passed:**
[The recovery contract](SESSION_RECOVERY.md) adds a bounded operation journal to
the existing snapshot/SQLite sessions, atomic decisions/results and cursor,
explicit uncertain effects, and workspace/capability/recipe revalidation. Fault
tests cover transaction/acknowledgement loss, abrupt process exit, retained steering,
real-ledger exposure and owner isolation. The [verification record](SESSION_RECOVERY_VERIFICATION.md)
records 3,793 source and 2,760 installed-wheel tests, with existing platform skips.
Existing live/platform/release gates remain.

**Credential attachment, 2026-10-22 — additive host transport implemented and verified:**
[The broker credential boundary](CREDENTIAL_BOUNDARY.md) adds typed owner-scoped
native references and exact approved JSON POST operations. Credentials attach at
socket writes after pinned DNS/TCP/TLS, with live rotation/revocation, isolated
wire diagnostics and no retries. Synthetic socket tests cover egress, hostile
routing, owner/scope checks and consumed-grant recovery. The final standard gate
passed 3,814 source and 2,781 installed-wheel tests with 85% coverage and existing
platform skips; the final 21 focused cases also passed from source and wheel. Existing CLI routes remain
default until exact credentialed provider/tool conformance and accountable review;
no paid provider or publisher activation is claimed. See the
[verification record](CREDENTIAL_BOUNDARY_VERIFICATION.md) for gate results.

**Scoped live-review connection, 2026-10-22 — implemented:**
[Explicit live selections](CONVERSATION_LIVE_REVIEW.md#connect-an-exact-git-scope)
bind complete Git scopes to their exact prepared brief and shared inert launch
preview. Fresh checks at phase approval, credential/provider use and result
publication retain signed admission, quorum, task spending, cancellation and
read-only/no-posting authority. Legacy prepared packets remain compatible.
The [verification record](SCOPED_LIVE_REVIEW_WORK_NOTE.md) covers the connection;
supported-platform and exact new-target/live release qualification remain
separate. [Managed-worktree review](MANAGED_WORKTREE_REVIEW_WORK_NOTE.md) now admits
standard owner-controlled reciprocal layouts, pins shared/local metadata and
qualifies real CodingVCS staging roots without adding write authority.

**Ranked resume discovery, 2026-10-22 — implemented:** the existing picker ranks
exact IDs/names, prefixes, all-word matches and bounded fuzzy names with stable
saved-time/ID ties and visible match reasons. Search processes only scoped admitted
metadata; exact `--name` ambiguity and locked stale-selection checks remain.
See the [contract](CONVERSATION_NAMES.md) and [verification record](RANKED_RESUME_WORK_NOTE.md).

**Version 2 feature-survey additions, 2026-09-25 — planned and implemented slices:** the
[Claude Code survey review](CLAUDE_CODE_FEATURE_SURVEY_REVIEW_2026-09-25.md)
adds a bounded paid-review launch preview, exact file/range attachments, and a
complete stdin/final-status contract for `mos exec` to the post-v1 product phase in
[plan §31](mos-eisley-plan.md#31-version-2-conversation-and-automation-requirements).
The 2026-09-27 Managed Agents survey also adds durable recovery across session,
controller and sandbox failures, plus brokered credential attachment at approved
network destinations, to that v2 phase. The implemented recovery and additive
credential slices above record their evidence and remaining activation limits.
The 2026-09-28 `resume` survey's ranked metadata discovery is implemented above;
see plan §31.6 for its unchanged scope and acceptance boundaries.
They depend on the applicable v1 conversation, review, read and policy gates. They
do not change v1 scope, grant new authority or advance an implementation gate.

**Review scope prerequisites, 2026-10-03 — local recorded slice implemented:**
[Bounded Git acquisition](GIT_REVIEW_SCOPES.md) and explicit `/review` presets
support uncommitted, base-branch, commit and explicit file/range targets with frozen
briefs and stale
input rejection. Explicit POSIX roots include standard owner-controlled linked
worktrees and real CodingVCS stages. Scoped live admission is connected above;
native Linux/Windows-hosted WSL2 and exact new-target/live release qualification
remain pending.

**Live diff and findings, 2026-10-03 — local POSIX slice implemented:**
[/diff and F10](CONVERSATION_DIFF.md) provide paged staged/unstaged/untracked views,
coalesced refresh and frozen author attachments. Retained review findings link to
exact historical source, with stale labels and explicit feedback/fix follow-ups
through current admission. JSON/SQLite preserve source provenance and correction
links. Real macOS PTY focus/resize and rejection/resume checks accompany this slice;
platform, managed-worktree and live execution/review gates remain pending.

**Explicit planning, 2026-10-03 — recorded conversation slice implemented:**
[/plan](CONVERSATION_PLANNING.md) selects and persists read-only planning with
immutable per-message modes. Explicit implementation/finding-fix handoffs use the
creator workflow constraints and existing budgets, without new approval prompts.
Recorded replay, JSON/SQLite resume and admission/tool boundaries cover this slice;
live creator execution/approval and platform qualification remain gated. Durable
goals (§31.10) follow planning in the delivery order; their recorded controller
slice is now implemented below.

**Durable goals, 2026-10-04 — recorded controller slice implemented:**
[/goal](CONVERSATION_GOALS.md) adds explicit objectives, retained revisions and
owner-scoped JSON/SQLite persistence. Completion requires current verification,
executed-test evidence, required independent review and a bounded separate semantic
adapter. Progress/stall counters, aggregate reservations, required-job check-ins,
classified failures and exact-operation reconciliation preserve budgets and stop
states across restart. Shared terminal controls expose decisions and missing work.
The shipped recorded terminal cannot certify repository completion without qualified
execution-evidence and semantic adapters. Live background execution, retries,
unattended continuation and scheduling remain gated. Forks/side chats (§31.11)
follow this slice and are now implemented below.

**Forks and side chats, 2026-10-04 — recorded controller slice implemented:**
[/fork and /side](CONVERSATION_BRANCHES.md) select completed owner-scoped context,
retain source provenance and task exposure, and reserve disjoint fork allowances
before private JSON/SQLite publication. Side requests share budgets without
interrupting the author or injecting answers into main context; content remains
transient until explicit attachment. Bounded deadlines, conservative restart and
exact-request reconciliation prevent replay or budget resets. TUI/plain/JSON share
inspection and controls while retaining drafts and steering. Live provider/task/child
integration and isolated worktrees remain qualified-gate work. Implementation-agent
inspection (§31.12) follows; its interface is implemented below.

**Implementation-agent inspection, 2026-10-04 — interface implemented:**
[/agent and /subagents](CONVERSATION_AGENTS.md) provide shared plain/JSON/TUI
inspection of authorized controller projections and digest-bound retained reports.
Owner/parent/workspace checks, stale assignments, concurrent revisions and sealed
review boundaries fail closed without changing state/spend. An explicit local recorded read-only child host now supplies retained
controller records and committed reports; writable implementation children and
production connection remain gated on §14.2 execution/VCS/E2 qualification. Session scheduling (§31.15) follows in §31.13's sequence, with its
own prerequisites still required.

**Session scheduling, 2026-10-04 — inert qualification fixtures implemented:**
[Durable-goal/queue assessment](CONVERSATION_SCHEDULING.md) and explicit-clock/local
event fixtures cover bounded cadence, expiry, fire/resource limits, steering
priority, duplicate coalescing and conservative restart. The test-only host bridge
uses the existing queue and goal budgets; exact request-bound reservations survive
lost acknowledgements without replay or refund. Real snapshot/SQLite recovery keeps
goal uncertainty. Durable recorded admission follows below.

**Durable schedule storage/admission, 2026-10-04 — recorded controller implemented:**
[Scheduling records](CONVERSATION_SCHEDULING.md) persist intents and queue entries
atomically through existing snapshot/SQLite stores. Trusted host APIs enforce
revision/scope bindings and task limits; dispatch revalidates the exact request and
late user input supersedes queued wakeups. Cancellation and cold recovery retain
charges and uncertainty without replay. Tests cover concurrent controls, store-owner
exclusion, lost acknowledgements and archived SQLite state. `/loop` and active recorded timers are now implemented below; writable/live
execution, external trusted handlers and ingress remain gated.

**Active recorded timers and local child connection, 2026-10-04 — implemented:**
[Local background qualification](LOCAL_BACKGROUND_QUALIFICATION.md) adds one active
terminal timer owner, bounded waiters, user-priority queue admission, explicit
resume after host loss and durable shutdown. Trusted host APIs run an explicitly
approved fresh read-only child through the existing offline container, reserve
parent resources before dispatch and retain required jobs/reports in the existing
session stores. `/agent` reads current reports; selected exact committed child
results can wake the same queue without injecting report content. Recorded source,
wheel and real Docker probes qualify this narrow local route. Paid providers,
writable execution/VCS/E2, external ingress and other platform evidence remain gated.

**Writable recorded local coding, 2026-10-04 — bounded profile implemented:**
[Writable local coding](WRITABLE_LOCAL_CODING.md) adds creator-authored executable
tests before exact plan/test review and creator approval, isolated VCS staging,
protected test packages and a separately approved integration operation. Recorded
`pure_python_v1` children return a patch and test receipt; the creator owns final
review, one-use fast-forward integration and fresh verification of the actual tree.
Required integration jobs prevent a failed or unintegrated handoff from completing
a goal. Owned cancellation, cumulative reservations, restart uncertainty and both
session stores are covered by focused and real Docker qualification. This narrow
local route does not promote E2's default delegation policy or activate arbitrary
Python/shell, paid providers, other repository profiles or other platforms.

**Connected live coding, 2026-10-05 — bounded functional live qualification complete:**
[Explicit session coding](LIVE_SESSION_CODING.md) connects `/implement` to live
creator planning and additional immutable tests, isolated baseline/child/final
verification, separate OpenAI/Anthropic critics, anonymous judge adjudication,
exact creator approvals, bounded corrections and one-use Git integration.
Finite owner-selected scopes, shared spending, private before-send/integration
markers, source freshness and saved selection identity apply to the whole workflow.
The execution profile remains `pure_python_v1`; goals/forks and general repository
execution remain gated. Candidate `44adf47` passed verified live integration,
declared failed-test correction, rejected review and cancellation/cold resume at
both staging and held-charge boundaries. The
[qualification work note](LIVE_SESSION_CODING_QUALIFICATION_WORK_NOTE.md) binds
the existing Sol/medium-led roster, worker and evidence. The final cancellation
charge was reconciled with provider evidence and owner scope attestation; spending
is $2.375657 under the $10 cap, with zero unresolved entries. Delivery CI and
accountable release disposition are recorded in [PR #287](https://github.com/joshuamyers22/mos-eisley/pull/287);
normal use requires both gates to pass.

**Codex feature-survey additions, 2026-10-03 — broader work planned:** deliver direct review
scope presets and revision-bound findings in the diff panel first, then explicit
planning and durable goals, followed by conversation forks/side chats and
implementation-agent inspection. [Plan §§31.7–31.13](mos-eisley-plan.md#317-direct-review-scope-selection)
define acceptance and dependency order. Reuse the trusted Git/read broker,
critic/judge pipeline, task/checkpoint ledgers, recovery and child controller;
preserve structural blindness and current release gates. These are post-v1
requirements; the local recorded slice above grants no new execution/publication authority.
Optional Codex development reviews remain advisory and do not replace CI or
required independent review.

**Claude Code autonomy-survey additions, 2026-10-03 — planned:** strengthen
[durable goals (§31.10)](mos-eisley-plan.md#3110-durable-goals) with controller
completion gates, evidence-based evaluation, measurable progress/stall detection,
required-background-work states and bounded error recovery. Completion and progress
checks lead the goal slice; revision-bound verification, structural review
blindness and cumulative budgets remain authoritative. Add
[work-unit/child completion checks (§31.14)](mos-eisley-plan.md#3114-work-unit-and-child-completion-checks)
through existing trusted lifecycle handlers. Deliver
[session scheduling and event-driven wakeups (§31.15)](mos-eisley-plan.md#3115-later-session-scoped-scheduling-and-event-driven-wakeups)
after qualified goal/recovery foundations and the existing feature sequence, with
explicit scope, expiry, cancellation, deduplication and fresh admission. External
events require qualified owner/source and ingress boundaries. These are post-v1
requirements, not implementation or unattended/publication authority claims.

**Version 3 Managed Agents interoperability — planned:**
[plan §32](mos-eisley-plan.md#32-version-3-managed-agent-interoperability) permits
an optional Claude Managed Agents client to use the qualified narrow outward MCP
interface for owner-scoped review preflight, status and bounded replay. The
canonical multi-provider loop, structural critic/judge isolation, local policy and
owner-controlled evidence remain Mos Eisley's authority. Begin with an inert
external-client fixture after E4; credentialed use needs a separate data-egress
decision and applicable conformance gates. This is a v3 direction, not an
implemented integration or a change to current release scope.

**Data ownership and storage, 2026-09-06:** keep saved conversations, replay,
evaluation evidence, and model-selection records under one user's ownership.
Default to private local files/SQLite, and support user-configured cloud database
and object-storage adapters. No cross-user sharing, pooling, or aggregation,
including anonymized model-selection telemetry. Fresh sessions may automatically
reuse that user's minimal model-selection aggregates and enabled user/project
memory explicitly curated under §16.0.2. Full prior conversational content requires
explicit same-owner resume or inspection. Plan §17 defines the contract;
comprehensive enforcement and remote adapters remain planned work.

**Project guidance and operational evidence:** adopt the production template's
structured-logging and bounded memory/note principles with Mos Eisley's ownership,
fresh-session, and audit guarantees. Add per-project points of view and best-practice
templates with explicit binding, versioned snapshots, independent overrides, and
visible precedence. Preferences and telemetry infrastructure remain project choices.
See plan §§16.6, 17.5–17.6 and `docs/PROJECT_GUIDANCE_DESIGN.md`.
[Local guidance inspection](PROJECT_GUIDANCE_INSPECTION.md) now validates an explicit
advisory descriptor/Markdown pair and reports a complete unbound snapshot.
[Private project bindings](PROJECT_GUIDANCE_BINDING.md) support reviewed attach,
show, update and detach with immutable versions. [Project overrides](PROJECT_GUIDANCE_OVERRIDES.md)
support explicit advisory replacement/omission and effective inspection.
[Explicit conflict review](PROJECT_GUIDANCE_CONFLICTS.md) adds pinned assessments and
visible resolution status. [Requirement acceptance](PROJECT_REQUIREMENTS.md) adds
reviewed brief/ADR requirements with pinned source provenance. [Combined review](PROJECT_GUIDANCE_PRECEDENCE.md)
adds pinned requirement/advisory precedence and conflict assessments. [Owner policy checks](PROJECT_GUIDANCE_POLICY.md)
evaluate explicit private prohibitions on guidance selection. [Frozen role packets](PROJECT_GUIDANCE_ROLE_CONTEXT.md)
select relevant rules with explicit requirement-omission reasons and immutable provenance.
[Current admission](PROJECT_GUIDANCE_ROLE_ADMISSION.md) checks exact selection and
current assessment/policy, with a guarded local consumption API.
[Guided recorded reviews](PROJECT_GUIDANCE_REVIEW.md) bind matching critic/judge
rubrics to explicit briefs, request budgets and replayable guidance artifacts.
[Terminal guided reviews](CONVERSATION_GUIDANCE_REVIEW.md) add `/review` packet admission,
explicit launch policy selection and historical snapshot/SQLite retention.
Broader runtime/user/admin policy integration, automatic semantic analysis, run/provider
loading and telemetry adapters remain planned.

1. **Implemented:** production-template scaffold and recorded review walking
   skeleton, request-bound fixtures, quorum/evidence policy, artifacts and replay.
2. **Implemented:** canonical multi-turn/tool protocol, inert fixture tool, model
   registry, deterministic effort resolution, byte budgets and boundary journal.
3. **In progress — live read-only review:** The explicit one-provider Anthropic
   Sonnet 5 / Opus 5.5 profile passed its owner-signed three-slot campaign and
   separately admitted live launch on 2026-09-27; see the
   [G2 closeout](G2_OWNER_OPERATED_CONTRACT.md#executed-g2-scope-2026-09-27).
   The default two-provider policy remains pending. The earlier work below is
   retained as an implementation history. OpenAI Responses adapter and explicit
   one-prompt command implemented with documented capabilities, data-transfer
   acknowledgement, bounded I/O, reviewed-price per-response spending reservations
   and contract tests. Shared local cross-process spending admission is implemented.
   A fixed-model, metadata-only OpenAI readiness command now records exact
   `gpt-5.6-luna` visibility or a coarse safe failure while explicitly denying
   billing, Responses, quality, scoring, and routing claims. Its first credentialed
   operator attempt exposed a compressed-response decode failure; the bounded client
   now forces identity encoding and schema-2 receipts retain only a safe local
   transport subcategory. On 2026-09-07, a fresh private schema-2 operator receipt
   confirmed exact `gpt-5.6-luna` metadata visibility through that fixed path while
   retaining literal denials of billing, Responses, scoring, and routing authority.
   An independently authorized minimal synthetic Responses canary is implemented
   with fixed repository-owned input, exact two-request binding, a 32-token output
   cap, shared-ledger admission, zero retries, content-addressed private evidence,
   and literal downstream denials. On 2026-09-07, the first operator-signed live
   canary completed and offline verification confirmed 40 input tokens, 5 output
   tokens, 14 micro-USD retained, a settled unblocked ledger, and exact Responses
   access while billing and routing authority remained false. Those exact-profile
   conformance prerequisites subsequently passed as described in item 4. The
   separate reviewed offline boundary has now converted only the 18 qualifying
   records into a non-gradeable partial seed. A second offline boundary commits the
   exact 342-request remainder and its aggregate cost ceiling without authorizing
   execution. Next, build its one-use assignment execution decision, then wire
   OpenAI into critic/judge review before other providers.
   The [canonical review bridge](MODEL_REVIEWER.md) now projects critic/judge
   requests through an injected model client and validates bounded JSON answers.
   Offline pipeline tests cover quorum, evidence, cancellation and judge IDs;
   brokered live dispatch, authorization and credentialed review evidence remain
   required before enabling a live review command or terminal mode.
   The [async isolated broker](ASYNC_BROKER.md) now awaits provider cancellation,
   worker exit and exact container/guardian cleanup without blocking the event loop.
   Real Docker fixtures cover claim/replay denial, disconnection, cancellation and
   retained uncertain spending. Review-specific admission and live wiring remain next.
   A [broker-bound model client](BROKERED_MODEL_CLIENT.md) now consumes an existing
   grant only for its exact canonical and provider requests, preserving local output
   limits, one-use dispatch, cleanup and spending outcomes. Synthetic critic/judge
   and Docker checks pass; review-specific grant issuance and live activation remain gated.
   [Single-call review admission](REVIEW_BROKER_ADMISSION.md) now previews the same
   canonical request used by review, requires exact transfer/spend confirmation,
   reserves its full conservative allowance before grant issuance and retains a
   review-specific audit. Aggregate critic/judge reservation, dynamic judge lineage,
   evidence retention and credentialed conformance remain required for live review.
   [Combined review allowances](REVIEW_SPENDING_ENVELOPE.md) now reserve every
   critic and a deferred judge allowance in one transaction. Critics consume their
   existing holds through exclusive fixed paths; the judge allowance grants no
   transfer. Exact judge-request binding and retained evidence remain next.
   [Deferred judge transfer](DEFERRED_JUDGE_RESERVATION.md) now binds the actual
   judge request with separate approval and atomically transfers its held allowance
   without releasing capacity or reserving twice. Retained response/finding
   verification, guidance admission and credentialed conformance remain required.
   [Retained review evidence](REVIEW_RESPONSE_EVIDENCE.md) now binds raw and canonical
   critic responses to request/audit hashes, recomputes citations and quorum, and
   binds judge approval to verified deduplicated findings. Guidance admission, final
   verdict verification and credentialed conformance remain required for live review.
   [Current broker guidance](REVIEW_GUIDANCE_ADMISSION.md) now binds approved
   critic/judge requests to the same frozen rubric, rechecks current policy at
   reservation and provider boundaries, and rejects changes before returning an
   answer while preserving spending. Historical checks retain the pinned guidance
   without treating it as current permission. Final verdict verification and
   credentialed conformance remain separate live-integration prerequisites.

   [Retained final verdicts](REVIEW_VERDICT_EVIDENCE.md) now reconstruct complete
   critic/judge lineage, reject invalid judge decisions, apply shared verdict rules
   and verify saved results against independently pinned hashes. Current guidance
   admission and credentialed conformance remain required for live activation.
   The [brokered review controller](BROKERED_REVIEW_CONTROLLER.md) now runs approved
   critics concurrently, reconstructs their evidence, pauses for exact judge
   approval and retains the verified final result. A shared deadline includes the
   approval pause; cancellation awaits child cleanup and preserves spending. This
   process-local library adds no crash resume or live launch command. Credentialed
   conformance and a user-facing live approval flow remain separate gates.
   [Controller inspection](REVIEW_CONTROLLER_INSPECTION.md) now inventories saved
   stages, audit/completion records and spending without dispatch or resume
   authority, explicitly flagging incomplete judge-transfer crash attribution.
   The [approval flow](REVIEW_APPROVAL_FLOW.md) now connects an asynchronous terminal
   adapter to both controller phases, shows exact requests and spending, requires
   separate hashes and awaits cancellation cleanup. Live launch/configuration and
   credentialed conformance remain gated.
   [Launch configuration preview](REVIEW_LAUNCH_PREVIEW.md) now combines explicit
   model/pricing inputs, current guidance, quorum and aggregate spending into exact
   requests without reservation or dispatch. Existing evaluation receipts and
   registry labels cannot substitute for credentialed review-controller conformance.
   [Signed review probe authorization](REVIEW_CONFORMANCE_AUTHORIZATION.md) now binds
   independent, short-lived signatures to exact critic and judge phases alongside
   local approval, with current policy/runtime checks. The
   [owned probe](REVIEW_CONFORMANCE_PROBE.md) now rechecks authorization at credential
   and provider use, bounds operations by signed expiry, preserves one-use spending
   and awaits cancellation cleanup. [Observer records](REVIEW_CONFORMANCE_OBSERVATION.md)
   now authenticate one successful probe against exact approvals, execution windows
   and reconstructed artifacts. Independent runtime evidence collection, repeated
   probe acceptance and authorized live runs remain required; live launch is unavailable.
   [Runtime evidence](REVIEW_RUNTIME_EVIDENCE.md) now records count/generation
   intervals and hashes, captures worker lifecycle paths and verifies matching
   cleanup receipts. These host measurements support independent inspection;
   observer assessment and repeated-probe acceptance remain separate requirements.
   [Repeated-probe acceptance](REVIEW_CONFORMANCE_ACCEPTANCE.md) now requires all
   three precommitted slots, exact role/runtime/quorum profiles, fresh observer and
   runtime verification, distinct responses/workers and complete dedicated-ledger
   accounting. The selected schema-1 separated or schema-2 single-operator contract,
   authorized live attempts and a reviewed launch-admission decision remain outstanding.
   The [offline campaign ceremony](REVIEW_CAMPAIGN_CEREMONY.md) now previews exact
   three-attempt bundles, seals private commitments after empty-ledger and unused-path
   checks, and freshly reviews separately pinned evidence submissions. Independent
   custody, authorized live attempts and launch admission still require actual
   operator execution and review under the declared operator mode; the ceremony grants
   no dispatch authority.
   [Campaign dispatch binding](REVIEW_CAMPAIGN_DISPATCH.md) now restricts an owned
   probe to its exact sealed slot at approval and credential/provider use, including
   current policy/runtime/path checks and campaign deadline caps. It preserves the
   separate signature/local approval gate and introduces no live activation.
   [Owned campaign sequencing](REVIEW_CAMPAIGN_RUNNER.md) now invokes the three bound
   probes in order and requires freshly verified observer evidence before the next
   invocation. Missing evidence, failures and cancellation stop future attempts;
   actual declared custody, live assessment and launch admission remain required.
   [Offline observer handoff](REVIEW_OBSERVER_HANDOFF.md) now checks pinned completions,
   historical phase signatures and independently selected runtime records, producing
   an explicitly unsigned proposal for assessment without credentials or signing keys.
   [Evidence assembly](REVIEW_CAMPAIGN_SUBMISSION.md) now appends separately signed
   observations to fixed slots after checking selected input hashes and freshly
   verifying the whole supplied prefix. Private outputs preserve previous submissions.
   [Launch conformance checks](REVIEW_LAUNCH_CONFORMANCE.md) now compare a fresh guided
   launch preview with freshly verified campaign evidence and exact role/quorum/runtime
   scope. A separately reviewed launch-admission decision remains required.
   [Exact launch admission](REVIEW_LAUNCH_ADMISSION.md) now enforces that signed
   decision in the owning library flow, freshly checking campaign evidence, policy and
   guidance at approvals and credential/provider use. Schema 1 preserves separated
   human roles; explicit schema-2 single-operator mode permits one shared signer while
   recording that no independent human review occurred. An exact three-slot live
   qualification campaign now passes; a production decision remains outstanding;
   there is no public live-launch CLI or automatic activation.
   A first [recorded conversation terminal](CONVERSATIONS.md) now implements
   contextual follow-ups, visible progress, queued follow-up messages, cancellation,
   private local snapshots and explicit same-user/workspace resume. A consumed
   interrupted request is never replayed automatically. Workspace-scoped metadata
   listing, latest-session selection with a locked hash recheck, and exact-snapshot
   deletion with temporary-file cleanup now provide navigation and manual retention.
   An [explicit recorded review round-trip](CONVERSATION_REVIEW.md) now freezes a
   selected packet, keeps critic requests separate from chat history, and returns
   retained evidence plus a bounded summary for contextual follow-ups.
   [Multiline drafting](CONVERSATIONS.md#multiline-composition) now supports
   bounded code blocks, explicit send/discard and input backpressure during work.
   [Queued steering](CONVERSATIONS.md#steering-during-work) now binds active chat
   refinements to their task and preserves unanswered intent through explicit
   resume. The [interactive terminal](CONVERSATION_TUI.md) now opens by default
   for terminal chat/resume, with an editable composer, scrollable transcript,
   review expansion and status bar. Bare `mos` now launches in the current workspace
   with built-in recorded responses and private default storage; `-C` selects a
   workspace and `mos resume --last` returns without repeating paths. Initial
   positional prompts are now supported through `mos chat "PROMPT"`,
   `mos -- "PROMPT"`, or a launch with session options. The literal first message
   uses ordinary admission and persistence, runs before piped follow-ups, and starts
   in the TUI without Enter. Unknown subcommands still fail; passive resume never
   repeats the initial prompt. [Session names and a resume picker](CONVERSATION_NAMES.md)
   now support optional naming at creation, rename/clear controls, visible names,
   name/ID filtering and explicit resume by name. IDs remain immutable; duplicate
   names require selection. Lookup stays scoped to the owner/workspace/storage
   and backend, with locked state checks before opening. Names survive restart
   and transfers. The picker renders 20 rows, retains up to 1,000 SQLite summaries
   from pages of 100, and preserves JSON's existing bounded snapshot scan.
   Live setup remains planned. See [plan §16.0.3](mos-eisley-plan.md#1603-session-names-and-easy-resume).
   Directory selection/visibility and separate user/project memory are now explicit
   requirements in plan §16.0.1–16.0.2. Deliver scoped memory inspection, editing,
   remember/forget and disable controls with precedence, project isolation and
   retention tests. The first [memory implementation](CONVERSATION_MEMORY.md) now
   provides private owner/project storage, explicit CLI management, startup loading,
   in-session inspection and changed-memory guards before dispatch/resume. Scoped
   `/memory show|append|set|clear|enable|disable user|project` now manages saved memory
   between requests, with explicit refresh before the session adopts edits. Literal
   pasted/composed chat does not invoke edits. Explicit `remember this for this project:
   TEXT` and `remember this everywhere: TEXT` now save directly supplied text;
   ambiguous scope requests correction. [Reviewed selective forgetting](CONVERSATION_MEMORY_FORGET.md)
   now removes a unique exact span after preview/hash confirmation, with stale-edit
   guards and ephemeral session reviews. [Reviewed replacement](CONVERSATION_MEMORY_REPLACE.md)
   now edits one unique span using explicit old/new JSON and the same guarded apply.
   [Assistant proposal review](CONVERSATION_MEMORY_PROPOSALS.md) now accepts selected
   structured replies with explicit scope, complete preview and source-bound confirmation.
   [Selected reply text](CONVERSATION_MEMORY_SELECTION.md) now supports explicit
   exact-span curation from ordinary prose using the same confirmation safeguards.
   Broader interpretation and automatic extraction remain planned. Directory
   status stays visible. Explicit `/memory refresh`, `/memory off` and resume refresh
   now persist the selected context while preserving consumed recording exchanges
   and historical memory. The [startup directory selector](CONVERSATION_DIRECTORY.md)
   now supports `--choose-directory` for chat/resume, canonical-path preview,
   bounded directory completion and cancellation before memory/session access.
   Startup rechecks the selected directory identity; resume preserves paused work.
   In-session F9 and `/directory switch [PATH]` now open a fresh conversation in
   another workspace after active work and unsent input are resolved. Cancellation
   keeps the same locked session; selection leaves old queued work saved, reloads
   target-project memory and clears prior project/session launch inputs. Fresh
   terminal parsing and a handoff input flush prevent buffered keys crossing the
   transition. Git-marker discovery now shows the nearest candidate project root
   separately from the workspace, with full paths and the effective memory identity
   in `/directory` and startup JSON. The metadata-only scan checks at most 64
   ancestors, keeps file-marker worktrees separate, and exposes incomplete discovery.
   [Explicit memory-root selection](CONVERSATION_MEMORY_PROJECT.md) now pins an
   ancestor identity for new sessions across resume, refresh and JSON/SQLite transfers.
   A read-only preview compares workspace/root documents and exposes collisions;
   directory switching clears the old root selection. `memory-project-migrate`
   adds preview-bound copying to absent root documents, exclusive locking and
   atomic no-overwrite publication while preserving source documents. Collision
   resolution is now available through `memory-project-resolve`: explicit literal
   strategies or reviewed text, fresh preview hashes, preserved enabled state and a
   durable prior-target backup before replacement. `--memory-project-map` now
   explicitly shares an existing directory's memory across unrelated worktrees,
   preserving workspace authority and the selected identity across refresh, resume
   and JSON/SQLite transfers. Switching directories clears explicit root/map flags
   and selects the destination’s saved mapping.
   `memory-project-relocate` now copies an exact former identity to an absent
   document at any existing destination, including vanished sources and unrelated
   worktrees, with preview-bound identity checks and interrupted-copy recovery.
   Source documents and saved session identities remain intact. Explicit
   `--strategy` now adds reviewed collision resolution between those identities,
   preserving destination enabled state and a durable prior-target backup.
   Natural-language memory changes remain planned.
   [Persistent mappings](CONVERSATION_MEMORY_MAPPINGS.md) now support reviewed
   `memory-project-mapping show/set/remove`, exact workspace/target directory pins,
   private bounded storage, stale-update checks and atomic publication. New sessions
   and recording generators select saved mappings; `--memory-project-local` and
   explicit root/map flags override them. Picker/handoff previews retain the same
   captured registry snapshot through startup. Resume preserves its saved identity,
   and `--no-memory` still bypasses all memory storage access.
   `memory-project-recover` now adds explicit, preview-bound cleanup of one verified
   extra staging link after interrupted publication. Source and target bytes remain
   intact; normal readers keep their single-link rule.
   [Memory staging cleanup](CONVERSATION_MEMORY_CLEANUP.md) now reviews one complete
   single-link staging discard or interrupted backup-link repair, binding exact
   records and identities before exclusive-lock apply. Explicit batch cleanup now
   covers 1–32 named records, including retained-backup pruning with a reviewed
   modification-time cutoff and current-memory protection. All records are checked
   before deletion; partial receipts distinguish unlinked and directory-flushed
   names. [Raw staging discard](CONVERSATION_MEMORY_STAGING.md) separately reviews
   one invalid file's complete bounded bytes, explicitly leaving its project
   identity unverified. Valid snapshots cannot use that path. An explicit raw review
   limit now extends through 4 MiB, while separate [project staging review](CONVERSATION_MEMORY_STAGING_REVIEW.md)
   verifies canonical/noncanonical project snapshots and rejects duplicate keys.
   [Unsupported backup disposal](CONVERSATION_MEMORY_BACKUP_DISCARD.md) now reviews
   invalid bytes or verified noncanonical/misnamed project snapshots through 4 MiB,
   protecting absent or matching current memory for valid backups. Automatic
   retention remains planned. [Mapping-registry history and recovery](CONVERSATION_MEMORY_MAPPING_RECOVERY.md)
   now retain prior versions, restore reviewed backup/staging files with directory
   pin checks, and expose exact-file cleanup and partial progress. Registry
   [bulk import](CONVERSATION_MEMORY_MAPPING_IMPORT.md) now previews merge conflicts
   and whole-registry replacement, binds input/directory identities, and preserves
   old mappings before publication. [Mapping-history retention](CONVERSATION_MEMORY_MAPPING_RETENTION.md)
   now protects newest/young/current backups and rechecks complete inventories
   before each of at most 32 deletions, with partial progress receipts. Explicit
   [backup retention](CONVERSATION_MEMORY_RETENTION.md) now inventories up to 128
   backups, protects the newest count, explicit age cutoff and current memory,
   and reviews at most 32 deletions. Apply rechecks the complete retained inventory
   between deletions and reports partial progress; no cleanup runs at startup.
   Storage now has independent admission budgets, incremental SQLite records,
   bounded transcript/artifact navigation, explicit migration/export and retention,
   and saved request-selection metadata. `/context` exposes queued selection and
   complete-request fit; `/context N` inspects retained admission. These are local
   byte checks, not provider-native token estimates. The preview remains capped at
   16 messages/attempts; cold verification reads history and accepted saves still
   hash logical history. Visible author compaction and task-checkpoint continuation
   are now implemented; bounded text/record transitions and the long-session gate
   remain open, as do exact-candidate live-review validation
   and mid-request interruption. See [plan §17.7](mos-eisley-plan.md#177-long-session-storage-and-independent-budgets),
   [operator controls](CONVERSATION_STORAGE.md), and the
   [preserved implementation history](SESSION_STORAGE_IMPLEMENTATION_HISTORY.md).
   Define a versioned provider-adapter interface and extensible model catalog so
   new providers/backends and model entries can be added without rewriting the
   agent loop. Keep explicit route identities, capability/pricing provenance, and
   per-backend conformance; catalog discovery proposes entries without enabling
   them. These extension contracts are planned work (plan §§4.6 and 5.1).
   Make Anthropic, OpenAI, and Google interchangeable as creator (author), critic,
   and judge, with independent contexts and all six distinct-provider role
   assignments supported by the common contracts. Keep coding-child model/effort
   selection independent of the creator (plan §7.7); this remains planned work.
   Live conversation requires conformance, transfer policy, and aggregate session
   spending admission. Integrate review results into the main conversation while
   keeping critic briefs isolated; add repository reads, edits, and tests only after
   their execution gates. Keep `exec`/JSON automation on the same controller.
   **Planned — repository-grouped sessions and isolated worktrees:** add a repository
   picker with sessions grouped across its registered worktrees, showing names,
   branches/commits, paths and activity. Start a new session in a worktree from a
   selected base revision; retain its exact workspace through switching and resume.
   Preserve independent drafts, history, memory choices and tool permissions.
   Deliver owner-scoped identity and metadata-only navigation after the G1 session
   foundations; managed Git operations belong to item 7 / G4 and do not extend G2.
   See [plan §16.0.4](mos-eisley-plan.md#1604-repository-grouped-sessions-and-isolated-worktrees)
   for lifecycle, migration, cleanup and acceptance requirements.
   **V1 — live full-screen diff panel; local POSIX slice implemented:**
   `/diff` now shows paged changes and frozen source attachments, with retained
   findings and explicit follow-ups; see [the guide](CONVERSATION_DIFF.md).
   Complete applicable platform/workspace qualification for `/diff` beside the conversation
   after the trusted read-only Git and workspace/path boundaries are available,
   alongside item 7's Git-backed coding integration. Show changed files, added/removed
   counts and a live diff; let users attach selected, frozen lines to the next prompt.
   Preserve drafts and focus, bound refresh/render work, expose stale or partial
   views, and handle resizing and workspace switches. This is required v1 product
   scope. See [plan §16.4.1](mos-eisley-plan.md#1641-v1--live-full-screen-diff-panel)
   for dependencies, the Claude newsletter reference and acceptance criteria.
   Estimate **60–100 engineering hours (80-hour planning figure)** including review
   and validation, assuming the trusted Git and conversation foundations are
   available; Windows qualification and desktop pop-out windows are excluded.
   Add project-guidance attach/show/update/detach with trusted project bindings and
   frozen per-role rubrics. Alongside private persistence, add explicitly selected
   project memory and handoff notes; writing them requires scoped write capabilities.
   Never reuse private history merely because a guidance template was attached.
   Build owner-scoped storage interfaces with the session controller; verify local
   user isolation, explicit resume, and fresh-session context separation. Add
   remote database/object adapters only after server-side isolation, retention,
   migration, and no-aggregation tests pass. Backend selection must not change
   ownership or silently create additional copies.
4. **In progress — quality and routing gate:**
   Add the §17.5 versioned operational-event mapping alongside live provider work,
   preserving required audit/spend durability and owner isolation. Evaluate outcomes
   and guardrails on later windows; telemetry review does not authorize changes.
   Published template `d59f3e6` supplies a Python core/local-spool reuse candidate;
   evaluate a pinned Mos adapter with independent health, explicit queue/durability
   semantics, and Mos-specific sanitization before enabling it. No telemetry code
   is added by the adoption review itself.
   Existing evaluation progress: deterministic, content-addressed
   sweep plans, structurally blinded recorded execution, route-blind grading packets,
   provenance-bound adjudication and exact-coverage scoring are implemented offline.
   Fixed-matrix group-mean bounds and comparison-family correction are implemented;
   group independence remains an operator assertion. Per-finding decisions and
   descriptive two-grader agreement are implemented offline. Recorded evaluation
   now has a no-mount, network-disabled container boundary with negative probes.
   A detached cleanup watchdog handles launcher death and bounded worker lifetimes.
   Request-bound single-use host grants and private worker/broker IPC with mandatory
   shared spending admission are fixture-tested in real containers;
   see `PROVIDER_BROKER.md` for limits. Assignment-bound private audit chains and
   crash-conservative ledger recovery inventory are also implemented. Validated
   responses now produce non-scoreable, assignment-bound conformance
   artifacts containing usage, latency and settled spend. The explicit read-only
   recovery CLI and bounded decoded OpenAI HTTP client are implemented, while
   streaming and automatic retry/release remain prohibited. A blinded strict-schema
   OpenAI conformance request and fail-closed one-assignment CLI lifecycle are
   fixture-tested. Ed25519 authentication now binds exact human adjudication to an
   independently supplied public-key policy. The offline dual-grade gate reverifies
   two distinct graders, preserves both signed sources and requires a trust-disjoint
   resolver to sign exact conflict coverage; it remains non-promotable. The
   dual-lineage compiler now reverifies the full private artifact chain into a
   distinct observation schema. Authenticated scoring
   reverifies that complete lineage and calculates the registered metrics while
   retaining literal promotion denial. A content-addressed routing-study protocol
   now seals label-free feature partitions, role candidate floors and fallbacks,
   the cost-first objective, and freeze-before-holdout discipline; it cannot inspect
   results or authorize activation. Profile-aware calibration scoring now reverifies
   the full authenticated lineage and corrects confidence across every sealed
   profile and route without accepting holdout outcomes. Calibration-only policy
   freezing now applies the sealed role floors, complete-cost requirement, and
   deterministic objective while recording holdout as unevaluated and denying
   activation. One-attempt frozen-policy holdout evaluation now uses a private,
   exclusive local claim, reverifies both source lineages, and reports adequacy,
   under-routing, fallback coverage, and cost regret without promotion authority.
   Policy-level thresholds are now pinned before holdout, and a verification-only
   Ed25519 gate grants promotion readiness only after full evidence recomputation
   and an authority signature independent of graders and resolvers. A short-lived
   activation-eligibility gate now consumes that receipt plus three distinct signed
   inputs for exact route/cost/freshness policy, operational readiness, and revocation
   control. It denies substitutions and retains literal runtime/configuration denial;
   operational fields are attestations rather than live provider checks. A pinned,
   append-only local control anchor and read-only preflight now reject older-message
   replay, preserve revocations, and reverify the full source chain without dispatch
   authority. Whole-database rollback still needs an external monotonic witness.
   The one-use admission, dispatch, ephemeral grant, provider transaction, and
   content-verified response publication path and verification-only signed
   conformance attestation are now implemented. Broker audit schema 4 preserves
   terminal failures, elapsed latency, and allowlisted failure stage/category without
   retaining raw provider diagnostics; a distinct inert assembler requires exact
   blinded-batch coverage without issuing gradeable or scoreable live results. A
   pre-registered, freshness-bounded Ed25519 observer receipt can now authenticate one
   successful credentialed probe while reverifying the exact authorization, audit,
   ledger, and blinded route. It still denies provider authorship, billing, failure
   send proof, complete-batch conformance, conversion, and scoring. A no-send ceremony
   now derives that exact policy and makes the paid-capable command recheck request,
   spend, ledger entry, audit path, installed SDK, and validity before API-key access.
   An independent short-lived Ed25519 authorization now binds explicit blinded
   transfer and maximum spend to that exact policy, must be disjoint from observers,
   and is verified in addition to local consent before API-key access. The
   conformance builder now explicitly binds storage, truncation, service tier,
   streaming, and background controls, and the spending boundary rejects rather than
   rewrites conflicts. One independently authorized and observed live
   `gpt-5.6-luna` low-effort assignment has now passed that exact path with a settled,
   unblocked ledger and authenticated one-assignment receipt. Provider authorship,
   billing, complete-batch conformance, quality, conversion, scoring, promotion, and
   activation remain denied. Metadata-only readiness can now check each exact
   registry model independently without generation or spend authority, but those
   receipts and one successful probe cannot substitute for repeated conformance.
   The remaining three model identities are now visible, and a public hash commits
   the private deterministic selection, exact rate assumptions, token ceilings, and
   one fresh shared $0.15 ledger for five remaining profile probes before paid
   outcomes exist. This commitment grants no execution authority. The frozen live
   gate required three consecutive, precommitted, distinct authenticated successes
   in each of six exact profiles (18 total), complete failed-attempt retention, and
   the five named operational/provider failure boundaries in
   `OPENAI_LIVE_CONFORMANCE_GATE.md`. All 23 execution positions and the offline
   lineage-wide aggregate report passed on 2026-09-09. The report reauthenticated 20
   successful exchanges, counted only the 18 qualifying records, and retained
   literal false conversion, quality, scoring, promotion, activation, and
   additional-request authority. A separately reviewed offline converter now pins
   that exact aggregate digest and projects only its 18 qualifying receipts and
   matching artifacts into a private 18-of-360 partial calibration seed. The seed is
   deliberately incompatible with `RawResultSet` and fixes complete-batch coverage,
   quality, grading, scoring, promotion, activation, and another request to false.
   A credential-refusing offline campaign planner now binds the exact 342-request
   remainder in frozen batch order, six current cache-write-aware standard-rate
   token envelopes, and a $15.377973 aggregate maximum without embedding briefs,
   reserving spend, or granting execution. The shared spending controller now has
   backward-compatible schema-2 cache-write-aware worst-case reservation and exact
   settlement, including fail-closed usage validation; this is fixture-validated
   infrastructure, not campaign authority. A credential-refusing offline boundary
   now fully reverifies those sources and derives/authenticates an independently
   signed, short-lived decision for one exact sequence, provider request, schema-2
   spend envelope, ledger, and fresh audit identity. A separate credential-refusing
   command now fully reverifies that lineage, requires explicit transfer and spend
   consent, and atomically consumes the exact ledger entry into a worst-case held
   reservation without issuing a broker grant or send. The next credential boundary
   must reverify the held preparation and require fresh same-invocation consent before
   key access. Then run the remaining repeated
   backend × model × effort matrix on clean and defective samples only through fresh
   request, transfer, and spend authority.
   Learn and freeze an interpretable difficulty-routing policy only after held-out detection,
   false-positive, latency and cost thresholds pass. Uncalibrated prompts use a
   conservative role fallback or fail closed.
   Define a replaceable selection interface over controller-filtered eligible
   routes: manual choices, per-role profiles, and calibrated automatic strategies.
   Expose session/task overrides and explainable decisions; new strategies retain
   quality, spending, privacy, and activation gates. See plan §7.6 for planned
   interface, model-switching, fallback, and acceptance requirements.
   Extend that interface through R0–R4 in the revised routing design: pre-dispatch
   distributions and actual actions, versioned outcomes, fixed baseline, qualified
   offline lookup/cascade comparisons, and then gated activation. Output-budget
   routing and off-policy inference are new schema/statistical work, not options
   supported by today's fixed-matrix scorer.
5. **In progress — prompt skill evidence:** exact instructions now participate in
   evaluation candidate and request identity. A sealed two-arm protocol enforces a
   prompt-only persona-skill treatment, paired independent-group statistics, full
   dual-grade lineage, and a local one-use holdout claim. Reports cannot promote or
   activate the skill. An independent Ed25519 authority can now issue a short-lived
   promotion-readiness receipt only after both split lineages are recomputed, while
   configuration and activation remain denied. Deterministic retained package
   archives now preserve and semantically reverify every validated byte without
   extraction or authority. Current release evidence now recomputes both split
   lineages and binds those exact bytes to a still-valid promotion receipt.
   Independent, expiring release control now authenticates exact allow/revoke state,
   can nominate exact retained rollback bytes, and uses a release-scoped append-only
   local anchor to reject older-message replay. It grants no install authority and
   whole-anchor rollback still needs an external witness. Exact controlled candidate
   or rollback bytes can now be transactionally materialized into a private
   content-addressed quarantine store with a latest-anchor commit guard, full
   post-write verification, and conservative crash inventory. Quarantine grants no
   installation or configuration authority. Independent Ed25519 installation
   authority now binds an exact staged manifest, target, latest control entry, and
   one private at-most-once claim store. Guarded claim consumption burns permission
   before a side effect and holds release control through the future installer's
   commit window. Exact bytes can now be atomically installed into a separately
   locked, private content-addressed store with completion-marker-last durability,
   full reconstruction, and read-only crash correlation. An independently signed,
   state-bound decision can now atomically consume one use and change a private default
   pointer with exact sequence/prior-pointer compare-and-swap. Signed post-selection
   evidence now binds that exact pointer and recomputes objective health and drift
   thresholds against the authenticated promotion holdout under two independent
   authorities. A separately signed one-use runtime preparation now reconstructs the
   exact installed prompt, binds one selected OpenAI route and request, holds current
   control/default locks through a worst-case shared-ledger reservation, and uses that
   single insert as the authorization burn. It issues no broker grant and sends
   nothing. Runtime preparation and a subsequent pinned, one-use broker-admission
   commit now reverify the complete routing lineage. Admission holds both control
   anchors, the default pointer, and the exact existing spend entry, records readiness
   without reserving twice, and still issues no grant or request. An independent,
   maximum-60-second Ed25519 decision can now be consumed once under fresh guards into
   durable eligibility for one future request-bound grant. A pinned issuance store can
   now consume that claim exactly once into a memory-only, maximum-30-second bearer;
   it persists only the capability hash and supports one in-process redemption. A
   separately pinned provider-owning transaction now burns that bearer into an fsynced
   before-send marker, invokes one exact bounded zero-retry OpenAI request, and settles
   the existing reservation. Missing or ambiguous outcomes retain full exposure and
   never permit retry or automatic release. A pinned private response store now
   atomically retains exact provider bytes and publishes a freshly reverified,
   reasoning-free result with complete settled lineage. The independently reviewed
   conformance request boundary now includes explicit generation-mode controls and
   rejects post-authorization semantic rewrites. One separately authorized live
   blinded assignment has passed the evaluation broker boundary and received a fresh
   observer signature, but it is not a skill-runtime publication and grants no
   runtime authority. Next, run separately authorized credentialed conformance
   against the exact skill-runtime transaction/publication boundary. A signed,
   freshness-bounded observer attestation can bind that run to its verified
   publication without claiming authorship, billing, or quality. A signed rolling
   publication-history checkpoint can now detect rollback against a separately
   retained prefix, while external retention and newest-checkpoint delivery remain
   operator responsibilities. Independently signed aggregate billing evidence can now
   require exact usage/cost agreement for a complete, exclusive OpenAI Admin API scope
   while reverifying the full conformance and publication lineage. Documented cost
   exports remain daily and do not carry response IDs, so exact request attribution,
   invoice finality, and ledger release remain denied. A separate explicit-consent,
   credential-owning collector now strictly retains bounded complete Admin API pages
   and feeds the signable metadata path while recording that one-minute request count
   does not prove all-day API-key exclusivity. Next, run separately authorized real
   conformance and collection; fixture validation is not provider conformance.
6. **Execution:** threat model and capability matrix; macOS/Linux negative tests,
   an actual Windows-hosted WSL2 qualification for version 0.1.0, and the native
   Windows storage/process/sandbox suites required by plan §27 for version 0.1.1;
   isolated test runner, scoped filesystem and network policy, cancellation.
7. **Author/VCS:** disposable worktrees and trusted Git broker after containment.
   Deliver the managed session-worktree lifecycle from plan §16.0.4: pinned base
   creation, existing-worktree registration, exact session binding, shared Git
   coordination and guarded cleanup. Session worktrees survive run completion;
   removal preserves retained evidence and protects active work and unmerged changes.
   Supply the trusted read-only diff interface for item 3's required v1 full-screen
   panel; integrate live refresh with coding changes under plan §16.4.1.
   Integrate L0–L5 from the revised loop plan: immutable clauses, fresh sealed
   readings, blind independent tests, whole-package freezing and reviewed bindings,
   full initial judging, persistent correction budgets and final full verification.
   Independent labels precede any automatic correction bypass or reviewer downgrade;
   no research-site GUI or mandatory Postgres is required.
   Add creator-led coding: creator writes the plan and executable tests, critic
   reviews both, judge adjudicates, creator approves the exact plan/test revisions,
   then delegates at least one meaningful coding subtask
   and owns integration, tests, and final critic/judge review. Example: Astra creator
   with a Luna max-thinking coding child, resolved to eligible exact model routes.
   Target clean, efficient code and cost-effective whole-task execution, counting
   planning, review, handoffs, integration, and rework. Delegated writes also require
   E2 bounded-subagent gates (plan §§7.7, 14.2.1, 15.7).
8. **Publisher — planned; stock GHP rejected 2026-09-23:** authenticated isolated
   credential process, dry run, idempotency. The pinned GHP candidate failed the
   mandatory-scope, exact-route, fail-closed-audit and vulnerability gates; see
   [ADR 0005](adr/0005-ghp-github-publication-boundary.md) and the
   [qualification record](GHP_QUALIFICATION.md). Re-design around a direct
   short-lived GitHub App token or requalify a materially changed exact revision.
9. **Extensions after the quality/security gates:** a non-authorizing, prompt-only
   skills foundation is implemented with exact recorded-run provenance. Persona
   promotion remains gated on paired quality evaluation. Policy preflight,
   redaction, typed lifecycle events and trusted endpoint/credential contracts,
   plus E1 trusted provider/selector extension loading and model catalog overlays;
   then E2 bounded subagents and creator-approved delegated coding after execution
   containment; then E3 brokered web/image evidence plus PDF and Word
   (`.docx`/`.doc`) reading, scanned-document OCR, and XLSX/CSV reading and bounded
   tabular analysis for conversations and reviews, with text/table extraction,
   page/sheet/cell/record citations, parsing and extraction-quality reporting, and
   isolated processing of owner-scoped artifacts; finally one narrow outward MCP
   interface. Document and spreadsheet support is later planned work, not currently
   available.
   See plan §§19.6, 24.4–24.5, and 25 for scope and acceptance criteria.
10. **Convenience:** advanced TUI polish and provenance navigation. The core
    conversation, resume, live diff panel, and configurable storage belong to the
    product workstream above; shared analytics or team-wide database exports are excluded.
    Application update alerts and guided upgrades are required release work under
    plan §28, with packaged upgrade/recovery evidence; they are not optional polish.
    Codex-style installation and first-launch setup are required under plan §29,
    with clean-machine verification for every advertised distribution method.
11. **Post-Windows terminal emulator:** after §§27–29 qualify native Windows,
    updates and installation, deliver §30's named embedded terminals, background
    process supervision, hidden-pane/session switching, safe reattachment and
    bounded output attachments. User terminal input grants no model authority;
    model-mediated input remains a separate capability gate.

## Review integration and rc.8 preview qualification, 2026-10-25

The review/platform stack merged through [PR #334](https://github.com/joshuamyers22/mos-eisley/pull/334)
with all 22 final-head checks passing. Both current-main and owner-selected
dependency-frozen rc.8 sources passed complete Linux and actual Windows-hosted
WSL2 gates, with 116 source and 116 installed focused review cases per platform
and zero focused skips. This closes §31.7's integrated native read-review gate;
general WSL2 support retains its separate requirements.

The [integration closeout](REVIEW_MAIN_INTEGRATION_WORK_NOTE.md) records preserved
histories and distinct dependency sets. Tag `v0.1.0-rc.8` pins `eadb415`, reachable
from protected main; its four tagged native builds and both generated Homebrew
checks passed. The [preview record](RC8_REVIEW_PREVIEW_WORK_NOTE.md) and
[release run](https://github.com/joshuamyers22/mos-eisley/actions/runs/40217716964)
retain exact signed installation and five-predecessor qualification results.
Epoch 2 refuses rollback to rc.7; preserve separate old backups and an epoch-2
reader. Joshua approved signing preparation only. Publication remains a separate
decision; immutable rc.7 remains published.

## Remote MCP connections

User-directed addition, 2026-09-09: extend the implemented explicit local stdio
client so users can register their own hosted MCP URLs and select tool permissions.
Owner: Josh Myers. Deliver CLI/configuration support first, then reuse it in the
conversational interface. [Plan §13.3](mos-eisley-plan.md#133-remote-mcp-connections--planned-m11a-and-m11b)
defines implementation scope and blocking acceptance tests:

1. **M11A, implemented on the feature branch:** Streamable HTTP with securely referenced tokens, approved network
   destinations, bounded streaming, existing tool/schema policy, cancellation and
   explicit uncertain-write outcomes. Verify with a remote fixture and the installed
   client; retain stdio compatibility.
2. **M11B, implemented for pre-registered public clients:** OAuth discovery/login, secure user/server credential
   storage, scope authorization, refresh, reauthentication and logout. Verify
   malicious discovery/callbacks, denied access and concurrent credential isolation.

See [M11A verification](MCP_HTTP_VERIFICATION.md) and
[M11B verification](MCP_OAUTH_VERIFICATION.md). Other OAuth registration methods
remain unsupported.
The [schema compatibility slice](MCP_SCHEMA_VERIFICATION.md) now provides bounded
local references, local constraint checks and explicit JSON argument wrappers.
Unsupported schemas still fail closed. Paid models using connected
tools require the analytical-agent workstream's transfer, spend, retention and
whole-run limits. Neither stage enables paid tool calls or critic access, or
deploys an outward MCP service.

The saved `docs/mos-eisley-plan.md` is design history including its adversarial review.
Current implemented behavior is defined by the project brief, ADR and tests.
