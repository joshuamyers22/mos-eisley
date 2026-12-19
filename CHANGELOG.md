# Changelog

Notable changes are recorded here using semantic versioning.

## Unreleased

## 0.1.0-rc.18 — qualification candidate

- Propagate each admitted Claude output-token limit through the native child's
  `CLAUDE_CODE_MAX_OUTPUT_TOKENS`; reject missing/invalid limits before dispatch
  and record the exact value in request/dispatch receipts. Ambient exports cannot
  override the request or leak controls into other invocations.
- Preserve response, token, schema, usage and no-replay checks. Admit only bounded,
  session-matched empty `commands_changed` metadata from the pinned client;
  nonempty command inventories and unknown events remain inadmissible.
- Exercise pinned Claude 2.1.283 against isolated synthetic loopback responses at
  two limits, including over-budget and truncated-JSON refusal. Signed candidate
  acceptance and a freshly approved memory-workflow qualification remain required.

## 0.1.0-rc.16 — qualification candidate

- Bound the asset-heavy ten-release preview inventory separately from signed
  release metadata; retain signature, origin, deadline and installation controls.
- Turn malformed preview inventories into controlled check failures and cover
  real downloader/notice/confirmed-update behavior with offline regressions.
- Add actual published rc.15 to protected predecessor qualification. Existing
  clients need the new verified installer to receive this discovery correction;
  signed/public rc.16 qualification and publication remain pending.

## 0.1.0-rc.15 — qualification candidate

- Generate the SBOM after all native payloads arrive, inventorying the wheel,
  source distribution, four applications and four bootstraps with file hashes,
  declared Python dependencies, bundled CPython and included license evidence.
- Include recursive runtime metadata and credential-free frozen-interpreter
  diagnostics; preserve unknown native-library versions without invented labels.
- Recompute semantic completeness before draft admission and final publication;
  reject missing components, dependency edges, platforms and stale byte bindings.
- Preserve rc.14's immutable release and historical evidence. New signed
  distribution and installed acceptance evidence remain required for rc.15.

## 0.1.0-rc.14 — qualification candidate

- Add bounded, redacted Claude event and ModelReview validation diagnostics.
- Define the native request envelope explicitly and align the advertised review
  schema with strict decision/findings rules; retain frozen-subject validation.
- Qualify the actual immutable rc.13 predecessor and signed offline event-state
  receipts on all four native targets, including refusal of an open final-result
  process. Source-level review-contract checks are disclosed separately.
- Select 120-second deadlines only through fresh qualification grants. Post-fix
  installed live acceptance remains subject to the new bounded campaign.

## 0.1.0-rc.9 — qualification candidate

- Repair the frozen Linux Git launcher with a fixed internal helper entry point,
  preserving the existing seccomp and process/network denial boundary.
- Require actual native helper/denial probes and signed installed terminal/diff,
  both-store cold resume and recovery qualification before publication.
- Retain rc.8's selected dependency set and storage epoch 2. The unpublished rc.8
  tag and its failed Linux installed qualification remain unchanged.

## 0.1.0-rc.8 — qualification candidate

- Qualify read-only managed-worktree review on native Linux and actual WSL2;
  retain exact source scope through live-review preview, admission and publication.
- Capture startup child exit status and exercise zero-message cold resume for
  both subscription providers without inferring historical failure causes.
- Add signed upgrade qualification from the actual published rc.7 predecessor.
- Use recovery storage epoch 2 and explicitly refuse incompatible rollback,
  preserving new sessions and separate legacy backups instead of stripping journals.
- Update transitive setuptools to 84.1.0 for GHSA-xmj3-9gf7-h52w.


- Connect exact Git scopes to separately admitted live reviews, with shared inert
  launch previews and source/configuration rechecks through approval, credential
  use and result publication. Preserve signed admission, quorum, spending,
  cancellation and read-only review authority.

- Add bounded ranked discovery to the existing resume picker, with deterministic
  exact/prefix/word/fuzzy ordering, match reasons and scoped metadata-only search.
  Exact `--name` ambiguity handling and locked stale-selection checks remain.

- Add an optional trusted-host credential attachment transport with owner-scoped
  native references, pinned DNS/TLS/operations, live rotation/revocation, isolated
  diagnostics and no authentication retries. Existing credential paths remain
  default pending exact conformance and accountable activation.

- Add session-owned operation recovery with atomic decision/result records, stable
  IDs, explicit uncertain effects, retained steering/budgets and pinned replacement
  container recipes across the shared terminal and scriptable controller.

- Add one-shot `mos exec` with bounded strict UTF-8 input, versioned JSON
  lifecycle/terminal output, explicit review verdicts and stable exit codes, using
  the existing conversation controller and spending/cancellation boundaries.

## 0.1.0-rc.7 — published 2026-10-22

- Allow 45 minutes for signed native qualification, retaining all four targets
  and rc.1/rc.2/rc.3/rc.5 upgrade journeys. Intel macOS reached rc.6's 30-minute
  cap during the added rc.5 journey; preserve that unpublished immutable tag.

- Support Codex 0.162.1/0.163.0 alongside 0.161.0 and provide bounded ChatGPT/Claude
  subscription chat setup with explicit consent and immutable resume limits.
- Label plain-mode subscription conversations with the selected provider and
  usage authorization, keeping API spending-policy descriptions on API routes.

## 0.1.0-rc.6 — unpublished

- Signing and three platform qualifications passed. Intel macOS exhausted the
  job time limit during rc.5 upgrade qualification; publication stayed blocked.
  rc.7 carries the same subscription/interface runtime with a larger bounded
  qualification window.

## 0.1.0-rc.5 — candidate

- Update the certifi trust bundle for GHSA-6q48-6c7w-9gw2. Supersede the
  unpublished rc.4 candidate, whose dependency audit stopped signing.
- Update CI/build uv to 0.13.4 and bootstrap the patched container-build pip
  through a verified wheel hash for the related bundled-CA security incident.

- Adapt conversation and diff keyboard hints to terminal width, preserving composer
  space, drafts, focus and transcript anchors at 64×24 and smaller sizes. Keep
  complete controls available through F2 and `/status` in dark, light and plain modes.
- Prepare standalone macOS/Linux preview qualification, including upgrades from
  the immutable rc.3 in addition to rc.1 and rc.2. Publication remains gated on
  exact-candidate native checks and protected owner approval.

## 0.1.0-rc.4 — unpublished

- Preserve this immutable candidate tag. Its preparation stopped at the certifi
  vulnerability audit before signing or publication; rc.5 carries its interface
  and upgrade-qualification changes forward with the dependency repair.

## 0.1.0-rc.3 — 2026-10-15

- Publish the polished macOS/Linux standalone preview with enrolled-key signed
  installation and upgrades from both immutable rc.1 and rc.2 on all four native
  targets, preserving JSON/SQLite sessions through recovery and rollback.

- Unify session, directory and diff presentation with shared themes, compact
  headers, restrained selection and patch colors, and contextual controls.
  Session pages adapt to terminal height, lead with names and retain complete
  identities in scrollable details; refresh retains the selected ID when present.
  Startup and directory switches carry the selected theme. Keyboard workflows,
  directory revalidation and exact diff attachments remain intact.

- Add a read-only review/approval companion to both conversation renderers:
  Ctrl-O inspects action, scope, reason, exact hashes and complete content;
  Alt-PageUp/Down scrolls details and Ctrl-G closes without clearing the draft or
  moving focus. Clarify unapplied memory previews and the existing critic/judge
  exact-hash approval ceremony, retaining its dispatch and spending checks.

- Show current-operation status, observed elapsed time and queued work in both
  conversation renderers. Ctrl-T expands details, Alt-Up/Down scrolls them, and
  Ctrl-Y dismisses actionable errors. Updates preserve drafts, focus and browsing;
  elapsed time is per launch and individual tool calls are not yet streamed.

- Start the approved terminal polish with shared light/dark/plain styling,
  a compact header/footer, a borderless transcript and a ruled multiline composer.
  F2 and `/status` retain complete diagnostics; browsing position survives returning
  to the composer and receiving output. Saved-state and execution policy are unchanged.

## 0.1.0-rc.1

- Prepare the first macOS/Linux preview distribution with explicit experimental
  subscription chat/resume and bounded provider-diverse coding.
- Qualify self-contained installation, saved conversation recovery, tamper refusal
  and state-preserving removal on the four advertised native targets.
- Windows-hosted WSL2 qualification is postponed; native Windows remains excluded.
  This preview is not the stable 0.1.0 production launch.


- Give formal review campaigns a separately hash-bound 600-second judge-approval
  grace while preserving their active execution budget. Terminal cleanup now
  revalidates the exact immutable sealed slot before settling an unused deferred
  judge allowance, leaves unbound formal holds intact, and treats transferred,
  settled, uncertain or violated exact sources as conservative idempotent no-ops
  without changing standard schema-1 behavior or unrelated ledger entries.

- Add versioned, content-bound review citation units for unified diffs. New
  production critic requests bind exact raw/before/after hunk views while rejecting
  stale IDs, normalization and cross-hunk splicing; schema-1 requests remain
  byte-compatible for historical replay.

- Separate the review model's sealed 8,000-byte visible-text limit from its bounded
  64,000-byte canonical response envelope, preserving provider token/spend ceilings
  while allowing bounded opaque reasoning and retaining exact-limit failure handling.

- Record the approved default-retention OpenAI data boundary for live review,
  including the exact count/generation field inventory, mandatory `store: false`,
  minimum critic/judge content, and the explicit absence of any ZDR claim.

- Add an inert one-process single-operator review host with an ephemeral Ed25519
  identity, explicit phase/observation/launch signing operations, and a late,
  uncached native-macOS-Keychain OpenAI credential callback. The host adds no public
  live CLI, automatic approval, provider call or spending authority.

- Add an explicit schema-2 single-operator review contract so one accountable signer
  can authorize, observe and approve an exact launch while recording self-review risk;
  schema-1 separated roles remain the backward-compatible default.

- Qualify pinned `goodtune/ghp` as a candidate GitHub publisher boundary and
  record a no-go decision: mandatory repository/scope enforcement, exact route
  denial, fail-closed audit and vulnerability gates are not met. No publisher or
  GitHub-write authority is enabled.

- Complete G1 work-unit-owned profile acquisition with schema-2 private task bundles,
  exact retained instruction material, work-unit/policy binding, checkpoint-store
  reconstruction, selected trusted tool schemas, legacy fail-closed replay and
  text-free schema-6 request provenance.

- Add G1 advisory context-pressure snapshots to `/context`, `/status`, the TUI and
  schema-5 request admission, with exact byte categories/capacity, boundary growth,
  substantial-result and repeated-read counts, explicitly distinct token estimates,
  and bounded metadata events that grant no authority or automatic action.

- Add visible G1 author compaction with exact retained user instructions and
  steering, source-bound advisory material, explicit omission accounting,
  three-revision lineage, reconstruction from private originals, context preview
  visibility and schema-4 request admission.

- Add explicit G1 fresh-context continuation with exact next-work selection,
  private atomic session claims, bounded checkpoint materialization, pre-dispatch
  workspace/test revalidation, preserved lineage and ledgers, and text-free
  schema-3 admission provenance.

- Add private, scope-bound G1 checkpoint closure with explicit boundary reasons,
  revision/hash compare-and-swap, immutable replay archives, atomic current-head
  publication and a text-free conversation receipt that is never ambient memory.

- Connect scoped task-profile selection to conversation request admission, keeping
  reusable memory distinct from temporary task state and exposing only selected,
  schema-bound tools through an injected dispatcher.

- Require a separate signed decision for an exact library-owned review launch,
  with fresh campaign verification, policy/guidance checks, deadline caps and
  revocation checks at credential and provider use.

- Check a freshly prepared launch against current three-slot campaign evidence and
  exact role/quorum/runtime scope, without granting live launch or dispatch authority.

- Assemble campaign evidence one fixed slot at a time from pinned completions,
  previews and separately signed observations, freshly verifying the entire prefix.

- Preview unsigned review observations from pinned campaign completions and selected
  runtime evidence, with explicit independent-attestation requirements and no key use.

- Sequence three bound review probes with independent observer handoff and fresh
  evidence verification, stopping on missing evidence, failure, timeout or cancellation.

- Bind owned review probes to independently pinned campaign slots, rechecking seals,
  profiles and policy at approval and provider use and capping calls by campaign expiry.

- Add offline review campaign preview, private hash-confirmed commitment sealing
  and fresh review of independently pinned three-attempt evidence submissions.

- Evaluate three precommitted review probes with fresh observer, runtime and ledger
  verification, preserving exact profile scope and denying live execution authority.

- Retain private review runtime measurements and verify their request, response and
  worker-cleanup bindings for independent observer inspection.

- Authenticate independent observer records for completed review probes against
  exact approvals, execution windows and reconstructed results, without live authority.

- Compose an owned review probe with fresh signed/local admission at credential and
  provider use, exact payload checks, bounded SDK calls and cancellation cleanup.

- Require independent, short-lived signatures for exact review conformance phases
  alongside local critic/judge approvals, with policy and runtime rechecks.

- Preview explicitly configured guided reviews and aggregate spending through a
  no-dispatch CLI that preserves the credentialed review-conformance launch gate.

- Connect exact critic and judge approval prompts to the brokered review controller,
  with cancellable terminal input, bounded standard/formal timing and formal-only
  exact unused judge-allowance cleanup on decline.

- Inspect saved brokered controller records and held or uncertain spending through
  a read-only CLI, preserving incomplete crash attribution without retry authority.

- Compose brokered critic fan-out, a separately approved judge and retained final
  results under an active execution budget, with owned cancellation cleanup and no
  automatic retry.

- Bind brokered critic/judge approvals to current project guidance, revalidate at
  dispatch boundaries and preserve conservative spending on stale-policy failures.

- Reconstruct, privately retain and verify final review verdicts against complete
  critic/judge evidence, sharing strict judge decoding and deterministic verdict rules.

- Retain request-bound critic responses and recompute valid findings and quorum
  before separately approved judge admission, with read-only evidence verification.

- Bind deferred judge allowances to separately approved exact requests through an
  atomic spending transfer, retained audit lineage and one-use broker issuance.

- Reserve critic calls and a deferred judge allowance atomically, issue each critic
  from its existing hold, and block later pre-reserved calls after pricing violations.

- Add explicit per-call review transfer approval, durable full spending reservation,
  one-use broker issuance and private role/request audit verification.

- Bind canonical model calls to existing one-use isolated brokers, including exact
  provider payloads, local output limits and retained spending on failed responses.

- Add an async isolated broker with awaited worker/guardian cleanup and preserve
  provider spending teardown when callers cancel repeatedly.

- Add a canonical model-backed critic/judge bridge with isolated requests, explicit
  finding IDs, strict JSON decoding and bounded single-exchange behavior.

- Connect frozen guided reviews to terminal `/review`, with explicit launch policy,
  queue/resume checks and retained guidance in snapshot and SQLite artifacts.

- Add guidance-bearing recorded review briefs, exact critic/judge rubric pairing,
  current admission checks and hashed guidance provenance in replayable runs.

- Add exact current role-context checks and a guarded local loader that rejects
  stale guidance, policy changes and mismatched role/scope/content selections.

- Add reviewed immutable role-guidance packets with explicit requirement omissions,
  selected rule/rubric provenance and reconstruction from pinned guidance and policy.

- Add read-only checks against explicit owner-private guidance prohibitions, with
  exact policy hashes, project identity, decision provenance and blocked exit status.

- Add combined requirement/advisory conflict review with pinned revisions, visible
  precedence, unresolved accepted contradictions and stale-assessment rejection.

- Add reviewed project requirement acceptance from explicitly selected briefs/ADRs,
  exact source provenance, guarded whole-set replacement/clear and private history.

- Add explicit advisory conflict assessments with reviewed preferences, unresolved
  and stale status, pinned history, and conflict-aware effective guidance inspection.
- Add reviewed project advisory overrides, explicit replace/omit reasons, pinned
  history and effective-rule provenance. Binding changes require a fresh review.
- Add reviewed private project-guidance attach/show/update/detach, immutable pinned
  snapshots, exact owner/directory identity checks and stale-review rejection.
- Add read-only local project-guidance inspection with versioned advisory descriptors,
  exact content hashes and rule locations, bounded source reads and complete unbound
  snapshots. Include an editable example; attachment is a separate explicit command.
- Allow explicit selection of an exact span from an ordinary assistant reply for
  memory review. Show the complete source and result, bind selection offsets to the
  confirmation, and reuse guarded apply/refresh without automatic extraction.
- Add explicit review and acceptance of structured assistant memory proposals.
  Bind the selected reply and user-chosen scope to a complete preview and guarded
  confirmation; suggestions stay inert until accepted and reviews never resume.
- Add reviewed exact replacement in user/project memory using explicit old/new JSON,
  complete previews and hash confirmation. Share stale-edit and interrupted-write
  protections with selective forgetting; retain one pending review per session.
- Add reviewed selective forgetting for user/project memory. Preview one unique
  exact text span, confirm with a session-bound hash and reject stale revisions.
  Preserve surrounding text, enabled state and historical session context;
  report uncertain writes and require new reviews after resume or interruption.

- Add explicit scoped remember phrases for directly entered terminal requests.
  Ask for missing scope/content, preserve rejected drafts and report saved text
  without dispatching a model turn or loading memory before an explicit refresh.

- Add explicitly scoped terminal memory inspection and editing in full-screen and
  plain/JSON sessions. Preserve session selection until refresh, pause queued work,
  reject edits during active requests and keep pasted/composed chat literal.

- Add explicit mapping-history retention with newest-count, age-cutoff and
  current-registry protections. Review complete bounded inventories, delete at
  most 32 backups, recheck retained files before each deletion and report partial
  unlink/flush progress without changing memory or saved-session identities.

- Add reviewed bulk import of project-memory mappings from a private owner-scoped
  manifest. Expose merge conflict previews and explicit keep/replace policies,
  whole-registry replacement, fresh directory pins and durable prior-state backups.
  Preserve memory documents and existing session identities on both backends.

- Retain the previous project-memory mapping registry before each replacement.
  Add bounded history inspection, reviewed backup/staging restore and exact-file
  cleanup. Preserve corrupt current bytes before recovery, recheck directory pins,
  keep source files and existing session identities, and report partial progress.

- Add explicit project-memory mappings across unrelated worktrees. Preserve the
  selected identity through resume, refresh, SQLite history and storage transfers;
  keep workspace authority unchanged and clear mappings on directory switches.

- Add reviewed project-memory collision resolution with explicit keep, replace,
  append or supplied-text strategies. Preserve root enabled state and source/user
  files; save a durable private prior-root snapshot before guarded replacement.

- Add explicit project-memory recovery previews and guarded cleanup of one exact
  interrupted-publication staging alias. Bind the approved target hash and file
  identities, preserve memory documents, and retain ordinary single-link checks.

- Add preview-bound project-memory copying from a workspace to an empty ancestor
  root. Preserve source documents and session history; reject stale identities,
  changed content and collisions, with atomic no-overwrite publication and fault
  tests. Document interrupted-publication recovery and deferred merge support.

- Plan version 0.1.0 support for Windows hosts through a tested WSL2/Linux deployment
  and full native Windows parity in version 0.1.1. Define platform-neutral identity,
  storage, terminal, credential, process, sandbox, migration, CI, and release gates;
  this planning change enables no current Windows runtime capability.

- Adversarially review the context-management proposal and adopt loss-aware tool
  result envelopes, typed external state, compaction lineage, owner-scoped lexical
  retrieval, cache safety and held-out evaluation. Fixed truncation/delegation
  thresholds and semantic retrieval remain unqualified planning hypotheses.

- Review the project and imported adaptive-reasoning/adversarial-loop plans; add
  revised repository-owned designs and integrate plan §26 with the delivery roadmap.
  Correct stale review examples and specify independent readings, test-binding
  integrity, bounded correction, proxy-versus-label outcomes, feasible statistical
  studies, owner-scoped routing evidence and atomic activation prerequisites.
  This is a planning change and enables no runtime capability.
- Add frozen, label-free analytical comparison schedules with reproducible case
  blocks and balanced arm positions. Assess pinned artifacts for recorded ordering,
  overlap and pre-schedule starts; keep failures and missing timing visible. Add
  a synthetic raw/promoted comparison demo and installed-wheel checks.

- Add explicit raw-data analytical mode with source discovery, a restricted raw
  read-tool profile and null semantic revision. Reuse spending, evidence and private
  export controls; compare raw/promoted arms in offline evaluation. Add examples,
  adversarial tests and same-file Parquet integration.

- Add offline analytical evaluation of private result bundles against frozen
  question, run-identity, source, SQL and cell expectations. Separate exported tasks
  from golden labels, preserve failed/missing assignments, and report unknown usage
  and spending explicitly. Add a packaged synthetic evaluation workflow.

- Add schema-2 analytical answers rendered from checked captured cells, with
  SQL/result/timing/usage lineage, optional private UUID artifacts, offline
  verification, expiry cleanup and CSV exports tied to explicit result IDs.
- Add an opt-in read-only MCP analytical loop with promoted-context and metric
  revision checks, whole-run OpenAI spending reservations, atomic local admission,
  bounded conversations and memory-only content retention. Add synthetic demos,
  adversarial/controller tests and installed-wheel verification.
- Expand MCP schemas with bounded local reference inlining, constraint/format
  validation, and explicit JSON argument wrappers for nullable fields, unions and
  dictionaries. Report encodings and changes; validate declared structured output.

- Add explicit MCP OAuth login/logout for pre-registered public clients, PKCE,
  constrained discovery, OS keychain storage, serialized refresh and revocation
  reporting. Authentication failures never automatically repeat tool calls.

- Add Streamable HTTP MCP with endpoint-bound bearer credentials, DNS pinning,
  TLS verification, pre-decoding response limits, and uncertain-write handling.
  Cover HTTP/SSE, legacy negotiation, TLS and fault cases with real fixtures.

- Add explicit stdio MCP discovery/calls and a canonical tool dispatcher with
  operator-controlled read/write grants, schema lowering reports, environment
  filtering, deadlines, result limits and no automatic write retries.
- Add data-mcp read/write and Ana Lite analysis examples with cross-repository
  Parquet, semantic metric and disposable PostgreSQL integration tests.

- Add a credential-refusing consumption command that fully reverifies an authenticated
  OpenAI calibration decision, requires explicit transfer and reservation consent,
  and atomically burns its deterministic one-use ledger entry into a worst-case held
  schema-2 reservation.
- Add offline prepared-execution verification with exact request, pricing, ledger,
  signature, freshness, and held-state checks; keep broker grant, provider dispatch,
  retry, automatic release, grading, scoring, promotion, and activation disabled.

- Add offline derive/authenticate commands for one independently signed, short-lived
  OpenAI calibration execution decision bound to the fully reverified campaign,
  exact strict provider request, schema-2 spend policy, canonical bounded ledger
  policy, and fresh audit-path/ledger-entry identity.
- Preserve credential, reservation, and send state as false during authentication;
  require explicit local consent and future atomic ledger consumption while denying
  retry, automatic release, grading, scoring, promotion, and routing activation.

- Add backward-compatible schema-2 OpenAI spending policies with explicit
  cache-write rates, worst-case cache-write reservation, and exact cache-write
  settlement across direct, canary, conformance, and skill-runtime paths.
- Fail closed on missing or incoherent schema-2 cache-write usage, preserve legacy
  schema-1 canonical artifacts, and keep the calibration campaign non-authorizing.

- Add a credential-refusing offline campaign planner that subtracts the exact
  18-record conformance seed from the frozen 360-assignment OpenAI calibration
  batch and commits the remaining 342 request hashes in original order.
- Pin six current standard-rate token envelopes and a $15.377973 aggregate maximum,
  conservatively pricing every input token at the higher cache-write rate while
  denying Batch, fast mode, cache discounts, spend reservation, execution, retry,
  grading, scoring, promotion, and activation.

- Add a credential-refusing offline OpenAI conformance converter pinned to the exact
  passed aggregate gate, six reviewed profiles, and 18 qualifying receipt/artifact
  lineages.
- Emit only a private 18-of-360 partial calibration seed that is incompatible with
  `RawResultSet` and denies complete coverage, grading, scoring, promotion,
  activation, and any additional provider request.

- Pin the OpenAI live-conformance exit criterion at three consecutive,
  precommitted, distinct authenticated successes for each of six exact profiles (18
  total), with complete failed-attempt retention and reset-after-failure semantics.
- Define five required provider/operational failure boundaries, isolate deliberate
  ambiguous exposure in disposable ledgers, and keep calibration conversion disabled
  until the complete gate passes.
- Keep CI and release jobs bounded while raising their timeouts to accommodate the
  full quality, audit, build, container, and release-evidence workflow.

- Commit the private deterministic selection of five remaining OpenAI conformance
  probes before paid outcomes, binding exact model/effort profiles, current rates,
  token ceilings, three readiness-receipt hashes, and one fresh $0.15 shared ledger.
- Preserve the campaign commitment as non-authorizing and non-scoreable; every paid
  probe still requires a fresh independent signature and explicit local consent.

- Allow the metadata-only OpenAI readiness command to select one exact model from the
  reviewed registry while preserving Luna as the default, one GET, zero retries, no
  prompt, and every downstream-authority denial.
- Reject unregistered targets before credential access and reject returned or
  substituted receipt identities that differ from the requested model.

- Record the first authenticated live blinded OpenAI conformance probe: one
  independently authorized and observed `gpt-5.6-luna` low-effort assignment, 397
  input tokens, 299 output tokens, 6,992 ms latency, and 439 micro-USD settled.
- Preserve its one-assignment disposition and literal denial of provider authorship,
  billing reconciliation, complete-batch conformance, quality, conversion, grading,
  scoring, promotion, and routing activation; private evidence remains uncommitted.

- Bind storage, truncation, default service tier, streaming, and background controls
  into the exact OpenAI conformance request before independent authorization.
- Reject conflicting request controls before token counting or reservation, preserve
  controller-to-transport generation equality, and keep generation-only controls out
  of the input-token count request.

- Add an independently signed, fixed `gpt-5.6-luna` Responses canary with exact
  token-count/generation binding, a 32-token ceiling, explicit synthetic-transfer
  consent, shared-ledger admission, zero retries, and no tools or user prompt.
- Preserve content-addressed private canary evidence with a manifest-last completion
  marker and offline ledger-backed verification; retain literal billing, grading,
  scoring, promotion, and routing denials.
- Record the first operator-signed live synthetic Responses canary: exact
  `gpt-5.6-luna` access verified with 40 input tokens, 5 output tokens, 14 micro-USD
  retained, zero retries, a settled unblocked ledger, and no downstream authority.

- Force identity encoding at the bounded OpenAI HTTP send boundary after a live
  readiness attempt exposed a zlib decode failure while identity curl returned 200.
- Add schema-2 readiness receipts with a fixed local transport-detail vocabulary;
  retain decoded-size enforcement, zero retries, generic public errors, and all
  downstream authority denials.

- Add an explicit-consent, fixed `gpt-5.6-luna` model-metadata readiness command
  using one bounded, zero-retry official-SDK request and an exclusive private receipt.
- Persist only safe provider failure categories and literal denials of billing or
  Responses verification, retry, spend, grading, scoring, and routing activation.

- Require an independently signed, short-lived authorization for the exact blinded
  conformance transfer and maximum spend before the paid-capable command reads an API
  key; retain the separate explicit local confirmation.
- Enforce authority/observer separation, nested policy windows, timeout coverage,
  domain-separated signatures, and literal denial of retry, release, conversion,
  scoring, promotion, and routing activation.

- Add a no-send conformance ceremony that derives one exact assignment, provider
  request, spend scope, ledger entry, planned audit, observer roster, SDK allowlist,
  and validity policy without credential access, reservation, Docker, or dispatch.
- Require the prepared policy for `openai-conformance` and fail before API-key access
  on identity, window, SDK, blocked-ledger, reused-entry, or output-layout mismatch.

- Add a pre-registered, policy-pinned Ed25519 observer receipt for one successful
  credentialed brokered OpenAI evaluation probe.
- Reverify the independently anchored authorization, private audit chain, exact
  settled ledger entry, blinded assignment, SDK allowlist, and freshness window at
  both observation derivation and authentication.
- Keep provider authorship, billing, failed-send proof, batch conformance, conversion,
  grading, scoring, quality, promotion, and routing activation structurally false.

- Preserve terminal broker provider errors, deadlines, and cancellations as distinct
  schema-3 audit outcomes with measured latency and conservative ledger state.
- Add verification-only failure compilation and exact-batch brokered result assembly;
  the distinct output schema preserves unsuccessful assignments but remains
  incompatible with `RawResultSet`, grading, scoring, retry, release, and promotion.

- Add an explicit-consent OpenAI Admin API billing collector that owns
  `OPENAI_ADMIN_KEY` only in its short-lived process, uses the official SDK through a
  bounded zero-retry client, and retains strict complete usage/cost pages privately.
- Validate closed one-minute/one-day buckets, exact project/API-key/model scope, one
  completion request, cursor completion, duplicate cost groups, and integer-microusd
  totals before collected evidence can feed the existing signable metadata path.
- Keep daily API-key exclusivity and exact request-cost attribution explicitly
  unproven; collection performs billing reads but never sends a model request, signs,
  changes the ledger, releases exposure, retries, promotes, or activates routing.

- Add independently signed OpenAI organization usage/cost evidence that
  reauthenticates exact runtime conformance and publication lineage, requires a
  complete exclusive one-request aggregate, and rejects token or cost mismatch.
- Fix request-level attribution, invoice finality, ledger mutation, budget release,
  retry, quality, promotion, and routing authority to false because documented billing
  exports are aggregate rather than response-ID-bound.
- Add verification-only billing evidence CLI commands that accept no OpenAI credential
  or signing key and expose neither raw evidence, project/API-key identifiers, nor
  response content.

- Add hash-only rolling response-publication history commitments and policy-pinned
  Ed25519 checkpoints that detect deletion, reordering, or divergent replacement while
  accepting legitimate later publications.
- Version response-store policy and persist a gap-free publication sequence so history
  commitments never depend on SQLite's mutable implicit row IDs.
- Add verification-only checkpoint derive/verify CLI commands with no signing key or
  private response/result export and explicit denial of external-retention or
  newest-checkpoint proof.

- Add a policy-pinned Ed25519 runtime-conformance attestation that binds an enrolled
  observer's freshness-bounded OpenAI endpoint, SDK, transport, and credentialed-use
  claims to one exact content-verified skill-runtime publication.
- Add verification-only derive/authenticate CLI commands with explicit live-exchange
  acknowledgement, allowlisted SDK versions, and literal denials of provider
  authorship proof, billing reconciliation, quality, promotion, and activation.

- Add a pinned private skill-runtime response store that atomically retains exact
  provider response bytes and publishes one content-verified, reasoning-free result
  linked to the settled transaction, issuance, route, request, and ledger entry.
- Reject response/result substitution, tool-bearing or reasoning-only publication,
  replay, partial commits, and edited records; expose only verified counts and
  text-only results through safe CLI commands with no raw-response export.

- Add a provider-owning skill-runtime transaction that burns one exact ephemeral
  capability into an fsynced before-send marker before invoking a bounded,
  zero-retry OpenAI transport.
- Settle the already-held reservation at verified actual usage or retain full exposure
  for provider errors, cancellation, timeout, malformed usage, pricing violations,
  lost responses, and ambiguous cross-store failures; no outcome permits retry or
  automatic budget release.
- Add hash-only transaction recovery/status, safe store-management CLI commands, and
  adversarial tests for exact-request binding, concurrency, crash boundaries, and
  secret/prompt/response non-persistence.

- Add a pinned durable broker-grant issuance store that consumes one exact dispatch
  claim while holding current routing, skill, default, admission, and spend guards.
- Add a maximum-30-second memory-only 256-bit bearer with redacted representation,
  one delivery and one hash-bound redemption; it exposes no request bytes and sends
  nothing.

- Add an independent maximum-60-second Ed25519 authority that binds one exact
  admitted skill-runtime request, route, controls, default, and held spend entry.
- Add durable at-most-once consumption under fresh local guards while deliberately
  issuing no bearer grant, authorizing no direct provider dispatch, and sending no
  request.

- Add independent Ed25519 authorization for one exact state-bound skill default
  transition, including installed provenance, latest release control, sequence, and
  expected prior pointer.
- Add a private SQLite default store that atomically consumes the decision and updates
  an immutable revision chain plus current pointer while continuing to deny runtime
  lookup, activation, and all other configuration mutation.

- Add a private content-addressed installed-skill store that consumes exact one-use
  authority, serializes cross-process commits, reconstructs every written byte, and
  durably publishes only completion-marker-last atomic transactions.
- Add read-only install recovery correlation for completed, incomplete, claim-only,
  and unbound states while continuing to deny default changes, runtime lookup,
  automatic recovery, and cleanup.

- Add independent Ed25519 installation authority for exact quarantined persona
  packages, binding the latest release-control anchor, staging manifest, one-use
  claim-store identity, installation target, action, and bounded validity window.
- Add a private durable at-most-once claim ledger and guarded consumption primitive
  that burns authority before side effects and holds release control through the
  caller's commit, while granting no activation or configuration mutation.

- Add a private content-addressed skill quarantine store with exact post-write archive
  reconstruction, semantic verification, completion-marker-last transactions,
  durable atomic rename, idempotent verified reuse, and bounded crash inventory.
- Reauthenticate the complete skill-release lineage and hold a latest-control SQLite
  read guard across staging commit, closing the local check-to-revocation race while
  preserving literal installation, activation, and configuration denial.

- Add independent, expiring Ed25519 skill-release allow/revoke decisions that
  reverify complete release provenance, enforce separation from promotion and
  evaluation authorities, and optionally bind exact retained rollback bytes.
- Add a release-scoped private append-only anchor with a pinned bootstrap floor,
  increasing sequence/time, irreversible revocation, exact latest-state checks, and
  literal denial of installation, activation, and configuration mutation.
- Harden semantic archive verification so in-process objects with copied deployment
  authority fail closed as JSON-loaded archives already did.

- Add current skill-release evidence that semantically reverifies a retained package,
  recomputes both authenticated evaluation lineages, and binds the exact archive to
  its signed promotion receipt while literally denying installation, activation,
  and configuration mutation.
- Add a host-clock CLI gate and adversarial tests for package substitution, receipt
  expiry, evidence tampering, full-lineage verification, and private output.

- Add deterministic retained skill-package archives containing every immutable
  validated byte, per-file and whole-package commitments, semantic descriptor and
  instruction revalidation, explicit project opt-in, and literal denial of
  extraction-adjacent installation, activation, and configuration authority.
- Add private archive and non-extracting verification CLI commands plus adversarial
  coverage for byte tampering, reordering, reserved script paths, forged semantics,
  and authority escalation.

- Add independent Ed25519 persona-skill promotion requiring both fully reverified
  split reports, authority separation from graders/resolvers, policy-bounded expiry,
  deterministic decision recomputation, and literal runtime/configuration denial.
- Add derive/authenticate CLI commands that never accept promotion private keys,
  plus adversarial tests for failed gates, stale decisions, key overlap, and tampering.

- Bind exact inline or persona-skill instructions into evaluation route/request
  identity, including a validated skill-body digest; version skill, candidate/grid,
  plan, and execution contracts accordingly.
- Add sealed paired persona-skill comparisons with prompt-only experimental control,
  fixed independent-group Hoeffding/Bonferroni inference, full dual-grade lineage,
  resource deltas, and literal promotion/activation denial.
- Add an atomic private one-use holdout claim plus seal/score CLI commands and
  adversarial tests for route confounding, underpowered groups, replay, and tampering.

- Add a narrow prompt-only skills foundation with standards-compatible `SKILL.md`,
  an optional validated `mos.yaml`, source-qualified whole-package digests,
  immutable bounded snapshots, explicit project activation, and schema-2 recorded
  run provenance. Executable, credential, and authority-bearing extensions remain
  rejected or deferred.

- Add a pinned append-only routing-control anchor and read-only runtime preflight
  that reject older-message replay, preserve revocations monotonically, reverify the
  complete evidence chain, expire within a signed short window, and grant no dispatch
  or configuration authority.

- Add short-lived routing activation eligibility that fully reverifies authenticated
  promotion and requires three distinct, evaluation-independent Ed25519 signatures
  over exact route/cost/freshness policy, operational attestations, and revocation
  control while denying substitutions, runtime activation, and configuration writes.

- Add independently authenticated routing promotion with policy-level thresholds
  pinned before holdout, deterministic denial on missing or failed evidence, full
  lineage recomputation, Ed25519 authority separation from graders/resolvers, and
  literal runtime-activation denial.

- Add one-attempt frozen-policy holdout evaluation with a private exclusive local
  claim, full calibration/holdout lineage recomputation, profile-level adequacy,
  under-routing, fallback coverage, conservative cost/latency regret, and literal
  promotion/activation denial.

- Add deterministic calibration-only candidate-policy freezing with sealed role
  floors, complete-cost requirements, explicit fallback/fail-closed decisions,
  full lineage recomputation, and literal holdout/promotion/activation denial.

- Add calibration-only scoring for sealed prompt profiles from fully reverified
  dual-grade lineage, with simultaneous confidence correction across every profile,
  route, metric, and both splits and literal promotion/activation denial.

- Add a non-activating, content-addressed routing-study protocol that binds exact
  label-free prompt features, pre-registered numeric partitions, role candidate
  floors and fallbacks, a cost-first objective, and freeze-before-holdout rules.

- Add a dual-lineage scorer that reverifies every private source and authenticated
  grading artifact, uses the existing fixed-matrix statistical engine, retains all
  provenance digests, and emits only literal non-promotable reports.

- Add an offline dual-lineage observation compiler that reconstructs the private
  execution/grading chain, reverifies the complete authenticated resolution, and
  emits a distinct legacy-incompatible contract linked to every source policy and
  digest.

- Add an offline dual-authenticated grading gate that reverifies two distinct
  Ed25519 graders, preserves both signed originals, and requires a policy-disjoint
  signed resolver to cover every conflict exactly. The resulting lineage remains
  explicitly non-promotable and disconnected from compilation and scoring.

- Add Ed25519 authentication for exact route-blind human adjudications, with unique
  public-key trust policies, domain-separated signatures, reverifiable receipts,
  and a verification-only CLI that never accepts grader private keys.

- Add an explicitly acknowledged, one-assignment `openai-conformance` command with
  loop-local SDK clients, immutable offline worker isolation, independent trusted
  authorization, crash-conservative audit/spend records, and non-scoreable output.

- Add a deterministic blinded OpenAI conformance request with strict structured
  `Critique` output, verified through the installed SDK using synthetic transport.

- Compile fully validated broker responses into assignment/audit/spend-bound
  conformance artifacts with usage and hash-linked latency; keep them non-scoreable.

- Bound decoded non-streaming OpenAI HTTP response bodies before SDK model parsing;
  reject compressed/chunked oversize bodies and streaming operations.

- Add `broker-audit-status` for explicit, independently anchored, read-only crash
  inventory; reject self-attestation and never retry or release spend.

- Add crash-conservative broker recovery inventory that cross-checks assignment
  audit phases with exact shared-ledger entry state and never authorizes retry.

- Connect request-bound grants to offline containers through bounded private pipes;
  test tampering, replay, framing, disconnect cancellation and exact cleanup.

- Add host-owned, exact-request single-use provider grants with mandatory shared
  spending admission and adversarial fixture tests; live evaluation remains gated.

- Replace aggregate adjudication with schema-2 per-finding decisions; derive
  detections and false positives and reject unresolved or incomplete grades.
- Add `eval-agreement` for source-bound, descriptive two-grader conflict reports.

- Gate offline route scores on independent group means with fixed-design
  Hoeffding/Bonferroni bounds; preserve pooled Wilson metrics as diagnostics.
- Reject cross-split groups and duplicate briefs; mark missing grouping ineligible.
- Version dataset/gate/plan/report schemas to 2 and report promotion readiness false.

- Generate the production Python CLI baseline from template commit 3d467040.
- Add recorded blind review, quorum, citation validation and policy verdicts.
- Add private artifacts, request-bound cassettes, SQLite metadata and verified replay.
- Add negative tests, strict typing, coverage and package/container checks.
- Add a provider-neutral multi-turn agent protocol and deterministic model registry.
- Add bounded iterations, tool counts, byte budgets, effort fallback and deadlines.
- Add an inert fixture dispatcher, crash-boundary journal and verified agent replay.
- Add the official OpenAI Python SDK and a Responses API canonical adapter.
- Add an explicitly acknowledged, no-tools OpenAI prompt command and live artifacts.
- Track provider tokens separately from local canonical byte safety limits.
- Specify evaluation-gated prompt-difficulty routing across backend, model and effort.
- Add content-addressed offline sweep planning and exact-coverage split scoring.
- Add blinded recorded evaluation execution and provenance-bound adjudication.
- Reject incomplete grading matrices and judgments inconsistent with empty outputs.
- Incorporate the Codex-parity adversarial review and gated extension delivery plan.
