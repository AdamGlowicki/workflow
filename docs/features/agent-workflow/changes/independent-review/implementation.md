# Implementation: independent-review

## Task implementation drafts

### T1 · Resolve reviewer write and identity boundaries

- Draft version: v1
- Related decisions: D4 v1, D5 v1
- Requirement / AC: REQ-003 / AC01
- Proposed file structure:
  - `MOD agents/reviewer.md`
  - `MOD skills/code-review/SKILL.md`
  - `ADD tests/test_review_contract.py`
- File responsibilities:
  - `agents/reviewer.md`: single reviewer role scope, execution identity, read-only limits and return destination.
  - `skills/code-review/SKILL.md`: shared analysis/report method and explicit FULL-only record boundary.
  - `tests/test_review_contract.py`: T1 contract checks for write boundaries and execution identity.
- Data flow: owner/FULL handoff supplies scope -> reviewer identity and limits in F01 -> shared F02 method -> in-chat return only -> main FULL writer records allowed evidence.
- Baseline and deferred checks:
  - Baseline: recheck HEAD and working-tree state after draft approval.
  - Deferred: T1 neighboring T2-T7 contract suite and full regressions after later tasks.
- Test and TDD plan:
  - `test_reviewer_write_boundary`: independent expected result = F01/F02 prohibit reviewer writes and external review returns findings only while preserving main FULL recording.
  - `test_reviewer_identity`: independent expected result = execution source, inherited context and enforced isolation are distinct; a role name cannot prove identity or independence.
- RED: add and run only the approved named test against unchanged F01/F02; require nonzero count, the predicted failure and no unrelated failure.
- GREEN: one minimal change in F01/F02 and minimal test support enough to make the named case pass.
- REFACTOR: only while green, within the draft and no scope expansion.
- VERIFY: rerun the same case, both T1 cases, neighboring contract checks and file/whitespace checks due at T1.
- Exclusions and invariants:
  - No delegate repair, project/record write, approval, publication, task start or secondary delegation.
  - No reviewer replacement of implementer task self-reviews.
  - Preserve existing security-review and implementer ownership instructions.
- Side effects:
  - Intended test and instruction files only.
  - No Git staging, commit, push, network, installer or editor configuration.
- Deferred evidence: live isolation and delegated execution evidence are not claimed by static T1 tests.
- Risks: current reviewer instruction may grant stage/progress recording; T1 must narrow external review while preserving main-agent authority.
- Recovery: unexpected GREEN, failure or uncertain effect stops all edits and follows the separate diagnosis/repair process.
- Owner decision source: plan r1 accepted; D4/D5; exact T1 draft pending this gate.

## Task gate reviews and decisions

| Task | Draft / report round | Review 1 | Review 2 | Owner decision |
| --- | --- | --- | --- | --- |
| T1 | Draft v1 / Report R1 | Completeness/alignment: F01 and F02 now state sole-writer, read-only, return-only and identity boundaries; F03 test file covers both named cases. D4/D5 preserved; no out-of-draft file responsibility. | Challenge: no evidence of live agent enforcement is claimed; static contract only proves text. No repair authority, delegation or publication behavior introduced. | Pending exact report acceptance |

## T1 report R1

- Approved draft: v1
- AC/evidence: AC01; 2 focused tests passed; full suite 147 tests passed.
- Actual files: `agents/reviewer.md`, `skills/code-review/SKILL.md`, `tests/test_review_contract.py`.
- TDD evidence:
  - `test_reviewer_write_boundary`: valid RED, expected recording-boundary failure, one minimal GREEN, one approved R1 repair for a capitalization mismatch, verified GREEN.
  - `test_reviewer_identity`: valid RED, missing execution-source failure, minimal GREEN, verified GREEN.
  - F02 boundary: valid RED in the same case, minimal GREEN, verified GREEN.
- Refactor: none required.
- Remaining tasks: T2-T7.
- Prohibited effects: no staging, commit, push, network, test execution outside verification, agent delegation or project writes beyond draft paths.
- Limitations: live delegation isolation and agent behavior remain unverified; static tests are structural.

### T2 · Standardize a defensible result

- Draft version: v1
- Related decisions: G-004 r1
- Requirement / AC: REQ-004 / AC02
- Proposed file structure:
  - `MOD skills/code-review/SKILL.md`
  - `MOD templates/review.md`
  - `MOD tests/test_review_contract.py`
- File responsibilities:
  - `skills/code-review/SKILL.md`: shared finding evidence, challenge, clean/uncertain report and report-vs-gate separation.
  - `templates/review.md`: store FULL whole-change findings and separately labelled gate reviews.
  - `tests/test_review_contract.py`: T2 contract checks for finding evidence, clean/uncertain reports and review/gate distinction.
- Data flow: approved sources -> shared F02 traces -> confirmed/rejected/uncertain findings -> FULL F04 record; standalone REVIEW stops in conversation.
- Baseline and deferred checks:
  - Baseline: T1 verified; staged T1 index preserved.
  - Deferred: T3 candidate identity and T4 handoff integration.
- Test and TDD plan:
  - `test_finding_evidence`
  - `test_clean_and_uncertain_reports`
  - `test_review_is_distinct_from_gate_reviews`
- RED: add/run each named test against unchanged target, one at a time.
- GREEN: one minimal change per case within F02/F04/test paths.
- REFACTOR: none unless green within approved draft.
- VERIFY: rerun focused cases and full suite due at T2.
- Exclusions and invariants: no finding permits edits; no no-comment report implies PASS.
- Side effects: instruction, template and test files only.
- Deferred evidence: live review observations remain PLANNED.
- Risks: T1 staged F02/F03 index differs from working F02 content; recheck staged and worktree state before T2 edits.
- Recovery: unexpected result blocks edits and follows FIX-01.

## T5 report R1

- Approved draft: v1
- AC/evidence: AC07; 13 contract tests passed; full suite 158 tests passed.
- Actual file: `tests/effects/AGENT_SESSIONS.md` with FULL REVIEW pilot protocol R01-R05/R07-R11.
- TDD evidence: valid RED for missing heading/cases, minimal GREEN appended protocol, verified GREEN.
- Refactor: none required.
- Remaining: live pilot runs require separate authorization; T6-T7 remain.
- Limitations: no live observations; all pilot cases are UNVERIFIED.

| Task | Draft / report round | Review 1 | Review 2 | Owner decision |
| --- | --- | --- | --- | --- |
| T5 | Draft v1 / Report R1 | Completeness/alignment: R01-R05/R07-R11 are separated with setup, evidence and controls. | Challenge: static presence does not prove agent behavior; no live session was run. | Pending exact report acceptance |

## T6 report R1

- Approved draft: v1
- AC/evidence: AC08/AC09; 17 contract tests passed; active permission scan passed; full suite 162 tests passed.
- Actual files: F01, F09-F14 and F13/F14 test updates as specified.
- TDD evidence: four mode, standalone entry/exit, starter scope and permission coverage have focused RED/GREEN evidence with authorized test repairs.
- Refactor: none required.
- Remaining: T7.
- Limitations: live standalone behavior remains UNVERIFIED; static routing and permission coverage only.

| Task | Draft / report round | Review 1 | Review 2 | Owner decision |
| --- | --- | --- | --- | --- |
| T6 | Draft v1 / Report R1 | Completeness/alignment: four-mode entry, F09 standalone procedure and exact ACTIVE coverage are wired. | Challenge: no mode switch, QA, catalog or project writes introduced; live routing remains unobserved. | Pending exact report acceptance |

### T7 · Complete workflow integration and documentation

- Draft version: v1
- Related decisions: D1/D2/D6
- Requirement / AC: REQ-001, REQ-002, REQ-006 / AC07, AC10
- Proposed file structure:
  - `MOD tests/test_review_contract.py`
  - `MOD tests/effects/AGENT_SESSIONS.md`
  - `MOD docs/features/agent-workflow/workflow-cycle.md`
- File responsibilities:
  - F03: standalone pilot and workflow-flow contracts.
  - F08: R06/R12 probes and complete paired matrix.
  - F15: D1 flow converging before gate reviews and separate verification/finish.
- Test and TDD plan:
  - `test_standalone_probe_contract`
  - `test_review_flow_documentation`
- Exclusions: F16 unchanged until verification; no live session and no Git policy change.
- Side effects: test and pilot protocol text plus workflow-cycle diagram.

### T6 · Add the standalone fourth mode

- Draft version: v1
- Related decisions: D2 v1, D5 v1
- Requirement / AC: REQ-002, REQ-005 / AC08, AC09
- Proposed file structure:
  - `MOD agents/reviewer.md`
  - `MOD tests/test_review_contract.py`
  - `ADD instructions/review-mode.md`
  - `MOD AGENTS.md`
  - `MOD README.md`
  - `MOD new-project-config/global-copilot-instructions-template.md`
  - `MOD tests/test_workflow.py`
  - `MOD tests/test_instruction_contract.py`
- File responsibilities:
  - F09 standalone entry/read-only/report/exits.
  - F10 four-mode routing and REVIEW exclusions.
  - F11-F12 user/starter guidance and resume boundaries.
  - F13-F14 four-choice and exact active-scan coverage.
- Test and TDD plan:
  - `test_four_mode_selection`
  - `test_standalone_entry_and_exit`
  - `test_starter_scope`
  - `test_review_permission_scan_coverage`
- RED: add/run each named test against unchanged target, one at a time.
- GREEN: one minimal change per case within the draft.
- VERIFY: focused cases, existing mode and active-instruction tests, full suite.
- Exclusions: no catalog, project write, FULL record, QA/test execution or external effect.
- Side effects: instruction, README, starter and tests only.
- Recovery: unexpected result blocks edits and follows FIX-01.
- Owner decision source: plan r1 accepted; D1/D2/D4/D5/D6; exact T2 draft pending.

## T2 report R1

- Approved draft: v1
- AC/evidence: AC02; 5 focused contract tests passed; full suite 150 tests passed.
- Actual files: `skills/code-review/SKILL.md`, `templates/review.md`, `tests/test_review_contract.py`.
- TDD evidence:
  - `test_finding_evidence`: valid RED, missing reachable trigger, minimal GREEN, verified GREEN.
  - `test_clean_and_uncertain_reports`: initial GREEN reviewed and strengthened after owner authorization; strengthened RED, missing Never infer PASS, minimal GREEN, verified GREEN.
  - `test_review_is_distinct_from_gate_reviews`: valid RED, missing explicit separation, minimal GREEN, verified GREEN.
- Refactor: none required.
- Remaining tasks: T3-T7.
- Prohibited effects: no finding permits edits or approval; no clean report inferred from silence.
- Limitations: static contract only; live review behavior remains separately unverified.

| Task | Draft / report round | Review 1 | Review 2 | Owner decision |
| --- | --- | --- | --- | --- |
| T2 | Draft v1 / Report R1 | Completeness/alignment: F02/F04 cover evidence, challenge, clean/uncertain and gate separation; F03 tests protect the contract. | Challenge: static text is not live behavior; no fix or auto-acceptance introduced. T2 combined with T1 must be rechecked in integration. | Pending exact report acceptance |

### T3 · Bind review to the actual candidate

- Draft version: v1
- Related decisions: G-004 r1
- Requirement / AC: REQ-004 / AC03, AC04
- Proposed file structure:
  - `MOD skills/code-review/SKILL.md`
  - `MOD templates/review.md`
  - `MOD tests/test_review_contract.py`
- File responsibilities:
  - F02: PR, range/commit, staged and local candidate identity plus freshness.
  - F04: round/candidate/source/freshness record.
  - F03: candidate-kind, local-layer and content-freshness contract tests.
- Data flow: explicit target kind -> exact base/head/layers -> source revisions -> evidence freshness -> report applicability.
- Baseline and deferred checks:
  - Baseline: T2 full suite 150 passed.
  - Deferred: T4 handoff and T7 integration.
- Test and TDD plan:
  - `test_candidate_kinds`
  - `test_local_layers`
  - `test_content_freshness`
- RED: add/run each named test against unchanged target, one at a time.
- GREEN: one minimal change per case within F02/F04/test paths.
- REFACTOR: none unless green within approved draft.
- VERIFY: rerun T3 cases, F03 full discovery and full suite.
- Exclusions and invariants: no PR-only review absorbs unrelated local work; staged candidate never certified from unstaged-only evidence.
- Side effects: instruction, template and test files only.
- Deferred evidence: live candidate freshness remains unobserved.
- Risks: staged T1 index plus unstaged T2 changes must be distinguished; no unstaging or index repair without authority.
- Recovery: unexpected result blocks edits and follows FIX-01.
- Owner decision source: plan r1 accepted; exact T3 draft pending.

## T3 report R1

- Approved draft: v1
- AC/evidence: AC03/AC04; 8 focused contract tests passed; full suite 153 tests passed.
- Actual files: `skills/code-review/SKILL.md`, `templates/review.md`, `tests/test_review_contract.py`.
- TDD evidence:
  - `test_candidate_kinds`: valid RED, missing kind table, minimal GREEN, verified GREEN.
  - `test_local_layers`: valid RED, missing layer manifest, minimal GREEN, verified GREEN.
  - `test_content_freshness`: valid RED, missing same-ID/administrative/recheck rules, minimal GREEN, one approved test-case repair R2, verified GREEN.
- Refactor: none required.
- Remaining tasks: T4-T7.
- Prohibited effects: PR-only and staged candidates remain separated; no stale old evidence can certify changed content.
- Limitations: static contracts and no live local Git comparison execution.

| Task | Draft / report round | Review 1 | Review 2 | Owner decision |
| --- | --- | --- | --- | --- |
| T3 | Draft v1 / Report R1 | Completeness/alignment: candidate kinds, local layers and freshness are traceable to AC03/AC04 and section 6. | Challenge: static tests cannot prove Git execution; no index mutation or candidate object creation was performed. | Pending exact report acceptance |

## T4 report R1

- Approved draft: v1
- AC/evidence: AC05/AC06/AC10; 12 contract tests passed; full suite 157 tests passed.
- Actual files: F03-F07 and F06 orchestrator routing.
- TDD evidence: packet trigger, review choices, handoff resume and return reconciliation have focused RED/GREEN or approved repair evidence.
- Refactor: none required.
- Remaining tasks: T5-T7.
- Git: staging/commit/push remain deferred per feature-end policy; no index mutation by T4.
- Limitations: live handoff and manual fresh-thread behavior remain UNVERIFIED static checks only.

| Task | Draft / report round | Review 1 | Review 2 | Owner decision |
| --- | --- | --- | --- | --- |
| T4 | Draft v1 / Report R1 | Completeness/alignment: D1 trigger, choices, handoff and reconciliation are in F03-F07 responsibilities. | Challenge: no automatic dispatch, replay or D3 Git timing change; live isolation remains unverified. | Pending exact report acceptance |

### T5 · Define the FULL pilot

- Draft version: v1
- Related decisions: D6 v1
- Requirement / AC: REQ-006 / AC07
- Proposed file structure:
  - `MOD tests/test_review_contract.py`
  - `MOD tests/effects/AGENT_SESSIONS.md`
- File responsibilities:
  - F03: verify the FULL pilot protocol contract.
  - F08: executable human pilot protocol R01-R05/R07-R11 with observed/unverified separation.
- Baseline and deferred checks:
  - Baseline: T4 suite 157 passed.
  - Deferred: live probes require separate environment authorization.
- Test and TDD plan:
  - `test_full_review_probe_contract`
- RED: add/run the named test against unchanged T5 target.
- GREEN: one minimal protocol/test change.
- VERIFY: focused and full suite.
- Exclusions and invariants: no live agent run, no new evidence status, no T18/effects coverage change.
- Side effects: test contract and pilot protocol text only.
- Recovery: unexpected result blocks edits and follows FIX-01.

### T4 · Integrate D1 into FULL

- Draft version: v1
- Related decisions: D1 v1, D3 excluded
- Requirement / AC: REQ-001, REQ-007 / AC05, AC06, AC10
- Proposed file structure:
  - `MOD tests/test_review_contract.py`
  - `MOD templates/review.md`
  - `MOD instructions/full-workflow.md`
  - `MOD agents/orchestrator.md`
  - `MOD templates/progress.md`
- File responsibilities:
  - F03: packet, choice, handoff and reconciliation contract checks.
  - F04: review round, candidate and gate record.
  - F05: D1 packet and recovery lifecycle.
  - F06: sole-writer routing and reconciliation.
  - F07: fresh review choice and handoff pointers.
- Data flow: implementation-stage acceptance -> packet R1/C1 -> owner manual/refusal/delegation choice -> matching report -> reconciliation -> existing gate reviews.
- Baseline and deferred checks:
  - Baseline: T1-T3 suite 153 passed.
  - Deferred: T7 end-to-end documentation integration.
- Test and TDD plan:
  - `test_packet_trigger`
  - `test_review_choices`
  - `test_handoff_resume`
  - `test_return_reconciliation`
- RED: add/run each named test against unchanged target, one at a time.
- GREEN: one minimal change per case within F03-F07.
- REFACTOR: none unless green within approved draft.
- VERIFY: focused cases, existing handoff tests, full suite and Git-policy checks.
- Exclusions and invariants:
  - No packet before implementation-stage acceptance.
  - No ambiguity dispatch or replay.
  - No staging/commit/push timing change.
- Side effects: instruction/template/test files only.
- Deferred evidence: live delegation remains UNVERIFIED unless separately authorized.
- Risks: T1 staged index and unstaged T2/T3 changes must not be overwritten or reclassified.
- Recovery: unexpected result blocks edits and follows FIX-01.
- Owner decision source: plan r1 accepted; D1/D3; exact T4 draft pending.

## T7 report R1

- Approved draft: v1
- AC/evidence: AC07/AC10; 19 contract tests passed; full suite 164 tests passed.
- Actual files: F03, F08 and F15.
- TDD evidence: standalone probe and workflow-flow documentation valid RED/GREEN.
- Refactor: none required.
- Remaining: implementation-stage gate reviews and final Git decisions.
- F16: remains deferred to verification.

| Task | Draft / report round | Review 1 | Review 2 | Owner decision |
| --- | --- | --- | --- | --- |
| T7 | Draft v1 / Report R1 | Completeness/alignment: R06/R12 and D1/verification/finish diagram integration are present. | Challenge: live pilot remains UNVERIFIED; static and observed evidence stay separate. | Pending exact report acceptance |

## Repair draft v2

- Scope: F1 status consistency, F2 Mermaid review-flow IDs, F3 candidate manifest.
- Approved paths: only `progress.md`, `implementation.md`, `review.md`, `workflow-cycle.md`, `tests/test_review_contract.py`.
- Authority: owner accepted draft v2 and repair scope.
- TDD: case `test_stage_gate_status_consistency` established RED and is in GREEN phase; `test_review_flow_single_merged_id` is next.

## Implementation stage gate r1

### Review 1 — completeness and alignment

Scope: T1-T7, F01-F15, AC01-AC10 and D1-D6. T1-T7 task reports are accepted. Static contracts and full suite pass. F16 remains deferred to verification. Git publication behavior remains unchanged.

### Review 2 — defects, regressions and integration risk

Scope: combined T1-T7 behavior, existing modes, handoff lifecycle and test integration. No task grants publication or gate authority. Live pilot, live standalone review and independent provenance are unverified and must remain separate from static PASS. Staging/commit/push are not inferred from task acceptance.

Owner decision and unresolved risks: implementation-stage gate r1 accepted by owner. Live evidence and approved provenance remain blockers for completion claims. External R1 reconciliation found F1-F4 and requires separate defect/manifest decisions before the review gate can advance.
