# Change plan: independent-review

## Goal and references

Implement the REVIEW mode and D1 FULL lifecycle in T1-T7, using the approved requirements, grilling and design:

- `docs/features/agent-workflow/changes/independent-review/requirements.md`
- `docs/features/agent-workflow/changes/independent-review/grilling.md`
- `docs/features/agent-workflow/changes/independent-review/design.md`
- Current architecture: `docs/features/agent-workflow/architecture.md`

F16 remains deferred to verification. No implementation, test or deliverable edit is authorized by this plan before a plan gate and the per-task draft gates.

## Tasks

### T1. Resolve reviewer write and identity boundaries

- Outcome: F01/F02/F03 establish that only the main FULL writer persists state and an external reviewer returns findings/limits only.
- Requirement IDs: REQ-003
- Acceptance criterion IDs: AC01
- Source decision IDs: D4 v1, D5 v1
- Authorized observable effects: add read-only reviewer boundaries and two contract tests.
- Exclusions and invariants: no delegate write, repair, approval, publication or second delegation.
- Inputs: F01, F02, approved D4/D5, existing implementer and security-review rules.
- Files: F01 `agents/reviewer.md`, F02 `skills/code-review/SKILL.md`, F03 `tests/test_review_contract.py`.
- Dependencies: approved authority boundaries.
| Case ID | AC ID | Preconditions | Action | Observable expected result | Independent expected-result source | Prohibited effects | Evidence due stage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TC-001 | AC01 | Existing unconditional reviewer instruction | Run `test_reviewer_write_boundary` against unchanged target | RED proves current instruction grants stage/progress updates and lacks return-only boundaries | D4/D5 and F01/F02 authority text | Any write/approval/delegation grant | case/task |
| TC-002 | AC01 | Reviewer role and shared skill updated under approved draft | Run `test_reviewer_identity` | Identity separates execution source, inherited context and verified isolation | D4/D5 and full-workflow handoff rules | False independent claim or implementer replacement | task/integration |
- Steps: approve task draft; run each named RED once; obtain RED-01 authority; make minimal GREEN change; refactor; verify; perform two task self-reviews.
- Verification: `python3 -B -m unittest discover -s tests -p 'test_review_contract.py' -k test_reviewer_write_boundary -v`, then test identity.
- Evidence due stage: case/task
- Evidence status: PLANNED

### T2. Standardize defensible findings

- Outcome: F02/F03/F04 define supported, disproved, clean and uncertain reviews and keep finding reports distinct from gate reviews.
- Requirement IDs: REQ-004
- Acceptance criterion IDs: AC02
- Source decision IDs: G-004 r1
- Authorized observable effects: shared report method and three contract tests.
- Exclusions and invariants: no finding permits edits; no no-comment report implies PASS.
- Inputs: T1, section 8 and template review.
- Files: F02, F03, F04.
- Dependencies: T1.
| Case ID | AC ID | Preconditions | Action | Observable expected result | Independent expected-result source | Prohibited effects | Evidence due stage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TC-003 | AC02 | Missing evidence rules in current files | Run `test_finding_evidence` | RED identifies missing reachable trigger/proposed check/counterevidence requirements | Section 8 | Unsupported confirmed finding | case/task |
| TC-004 | AC02 | Current contract | Run `test_clean_and_uncertain_reports` | Clean and uncertain report distinctions remain valid | Section 8.2 | PASS from silence | task |
| TC-005 | AC02 | Whole-change and gate review structures exist | Run `test_review_is_distinct_from_gate_reviews` | Findings/report remain separate from two gate reviews | Sections 2 and 8 | Recursive or replacement gate | task |
- Steps: approved draft; each case RED/GREEN/VERIFY; refactor only green.
- Verification: focused F03 cases and neighboring checks.
- Evidence status: PLANNED

### T3. Bind review to exact candidates

- Outcome: F02/F03/F04 distinguish PR, range/commit, staged and whole-local candidates and track freshness.
- Requirement IDs: REQ-004
- Acceptance criterion IDs: AC03, AC04
- Source decision IDs: G-004 r1
- Authorized observable effects: candidate identity/content/freshness contracts.
- Exclusions and invariants: no local unstaged or untracked content absorbed into PR-only review.
- Inputs: T2, section 6.
- Files: F02, F03, F04.
- Dependencies: T2.
| Case ID | AC ID | Preconditions | Action | Observable expected result | Independent expected-result source | Prohibited effects | Evidence due stage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TC-006 | AC03, AC04 | Generic scope field exists | Run `test_candidate_kinds` | PR, range/commit, staged and local targets have distinct identities | Section 6 | Ambiguous combined targets | case/task |
| TC-007 | AC04 | HEAD/disk 0, index 1, untracked test, unstaged deletion | Run `test_local_layers` | Only intended layers support the result | Section 6 local-layer example | Certifying index from disk | case/task |
| TC-008 | AC04 | Same-ID decision/candidate change and administrative checkpoint | Run `test_content_freshness` | Substantive changes invalidate evidence; administrative changes do not | Section 6 freshness rules | Old verdict on changed candidate | task/integration |
- Steps: approved draft; TDD cycle per case; verify cumulative candidate.
- Verification: three focused cases and F03 full discovery.
- Evidence status: PLANNED

### T4. Integrate D1 into FULL

- Outcome: F03-F07 implement packet offer, manual/delegated choice, handoff resume and reconciliation without D3 changes.
- Requirement IDs: REQ-001, REQ-007
- Acceptance criterion IDs: AC05, AC06, AC10
- Source decision IDs: D1 v1, D3 excluded
- Authorized observable effects: F04-F07 review lifecycle and four contract tests.
- Exclusions and invariants: no early packet, no dispatch, no replay, no Git timing change.
- Inputs: T3, section 5, section 7.
- Files: F03, F04, F05, F06, F07.
- Dependencies: T3.
| Case ID | AC ID | Preconditions | Action | Observable expected result | Independent expected-result source | Prohibited effects | Evidence due stage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TC-009 | AC05 | Implementation stage accepted | Run `test_packet_trigger` | Packet appears only at accepted implementation stage | D1 and section 5 | Task-gate packet or skipped review | case/task |
| TC-010 | AC05, AC06 | Packet offered | Run `test_review_choices` | Decline preserves ordinary review; manual choice never dispatches | D1/D4/D5 | Automatic dispatch | task |
| TC-011 | AC06 | pending/returned record | Run `test_handoff_resume` | Returned work reconciles exactly once | Section 5 resumption | Replay or stale evidence release | task |
| TC-012 | AC06 | Matching/unrelated/changed report | Run `test_return_reconciliation` | Matching report reconciles; others remain no authority | Section 5 report rules | Gate advance on invalid evidence | integration |
- Steps: approved draft; RED/GREEN each case; review all combined behavior.
- Verification: four focused F03 cases and D3 Git-policy checks.
- Evidence status: PLANNED

### T5. Add FULL pilot protocol

- Outcome: F03/F08 append executable human protocol R01-R05 and R07-R11 without fabricating live evidence.
- Requirement IDs: REQ-006
- Acceptance criterion IDs: AC07
- Source decision IDs: D6 v1
- Authorized observable effects: protocol text and one contract test.
- Exclusions and invariants: no live agent run without a separate environment decision.
- Inputs: T4, section 11.
- Files: F03, F08.
- Dependencies: T4.
| Case ID | AC ID | Preconditions | Action | Observable expected result | Independent expected-result source | Prohibited effects | Evidence due stage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TC-013 | AC07 | FULL-specific protocol absent | Run `test_full_review_probe_contract` | R01-R05 and R07-R11 protocol records setup, input, event, forbidden effect, control and evidence | Section 11 | Claimed observed result from static presence | task/integration |
- Verification: contract test plus manual review; live probes remain PLANNED/UNVERIFIED until authorized.
- Evidence status: PLANNED

### T6. Add standalone REVIEW fourth mode

- Outcome: F01/F09-F14 route four modes, add read-only standalone entry/exit and exact permission coverage.
- Requirement IDs: REQ-002, REQ-005
- Acceptance criterion IDs: AC08, AC09
- Source decision IDs: D2 v1, D5 v1
- Authorized observable effects: F09-F14 modifications/additions and four contract tests.
- Exclusions and invariants: no catalog, QA, FULL record, project write or test execution.
- Inputs: T3, D2/D5, F10/F12/F13/F14.
- Files: F01, F03, F09, F10, F11, F12, F13, F14.
- Dependencies: T3.
| Case ID | AC ID | Preconditions | Action | Observable expected result | Independent expected-result source | Prohibited effects | Evidence due stage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TC-014 | AC09 | Three-mode menu and missing F09/F12 scan | Run `test_four_mode_selection` | Four choices agree across entry and README | D2 and AC09 | Fifth mode or first-message shortcut | case/task |
| TC-015 | AC08, AC09 | Explicit REVIEW selection | Run `test_standalone_entry_and_exit` | Standalone target produces report and stops without workflow writes | D2/D5 | Catalog/FULL/TEST switch | task |
| TC-016 | AC09 | Starter lacks REVIEW route | Run `test_starter_scope` | Starter routes correctly and preserves placeholder/scope | F12 and AC09 | Direct project-write authority | task |
| TC-017 | AC09 | ACTIVE omits F09/F12 | Run `test_review_permission_scan_coverage` | Both exact paths are enumerated and scanned | F14 and AC09 | Scanner logic or blanket documentation scan changes | integration |
- Verification: four focused cases, existing `test_test_mode_contract`, active-instruction scan and full workflow test.
- Evidence status: PLANNED

### T7. Complete workflow integration and documentation

- Outcome: F03/F08/F15 complete R06/R12 controls and workflow diagram; F16 remains verification-only.
- Requirement IDs: REQ-001, REQ-002, REQ-006
- Acceptance criterion IDs: AC07, AC10
- Source decision IDs: D1/D2/D6
- Authorized observable effects: standalone pilot protocols and diagram updates.
- Exclusions and invariants: no architecture snapshot update before verification; no Git policy change.
- Inputs: T5, T6.
- Files: F03, F08, F15; F16 deferred.
- Dependencies: T5, T6.
| Case ID | AC ID | Preconditions | Action | Observable expected result | Independent expected-result source | Prohibited effects | Evidence due stage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TC-018 | AC07 | R06/R12 absent | Run `test_standalone_probe_contract` | Standalone controls and matched fourth-mode behavior are present | Section 11 R06/R12 | Claimed live pass | task/integration |
| TC-019 | AC10 | Diagram combines verification/finish and omits packet D1 | Run `test_review_flow_documentation` | Diagram shows D1/ordinary review convergence, separate verification and finish | D1/D2 and AC10 | Recursive review or publication delay | integration |
- Verification: integration checks, then verification stage will update F16 only with demonstrated behavior.
- Evidence status: PLANNED

## Risks and decisions

- RED-01 and FIX-01 are confirmed for this implementation.
- Live pilot execution is not authorized merely by D6; it requires the separate environment and owner decision at its due stage.
- The exact base revision for provenance remains the owner-approved independent source; a4e0d8... is only the observed repository HEAD, not an approved baseline.
- F16 is not modified before verification.

## Completion criteria

- [ ] AC01, AC02, AC03, AC04 implemented and evidenced by T1-T3.
- [ ] AC05, AC06, AC10 implemented and evidenced by T4/T7.
- [ ] AC07 is covered by T5/T7; live observations remain separately classified.
- [ ] AC08, AC09 implemented and evidenced by T6.
- [ ] All T1-T7 owner task gates, separate Git decisions and stage gates pass as required.

## Resume checkpoint

- Pending question: none before planning-stage review
- Next action: Perform two plan reviews, present the planning gate and wait for owner acceptance

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| r1 | The T1-T7 order maps to dependencies and AC01-AC10; F16 remains deferred. | The plan preserves TDD, task drafts, Git boundaries and pilot evidence limits. | Pending planning-stage acceptance |
