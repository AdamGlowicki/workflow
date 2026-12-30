# Requirements: independent-review

## Initial input and baseline understanding

- Original user input: "Read the attached implementation specification in full. Implement the REVIEW mode according to this specification using the existing FULL WORKFLOW."
- Initial understanding: Implement the independent review behavior and standalone fourth mode in the workflow repository, following the supplied atomic plan and existing FULL gates.
- Initial assumptions and open points: D1 and D2 are confirmed. D3 is excluded. D4, D5 and D6 are open and require separate owner decisions.

## Goal and context

Add a defensible REVIEW capability to the reusable workflow: a mandatory fresh-review offer after FULL implementation-stage acceptance, and a standalone fourth mode supporting PR, branch, commit/range and local change comparisons without requiring a FULL record.

## Scope

- In scope: the 16 implementation/documentation paths in REVIEW-implementation-plan-v1.md, T1-T7, the shared review method, candidate identity, FULL handoff lifecycle and standalone REVIEW routing.
- Out of scope: D3 publication policy changes, new Git timing or push behavior, agent or host installation, CI, hooks, providers, authentication, runtime dependencies or automatic agent creation.

## Requirements and acceptance criteria

### Requirement register

| Requirement ID | Requirement | Source and reference | Status: `proposed` / `pending decision` / `confirmed` / `rejected` / `superseded` | Acceptance criterion IDs |
| --- | --- | --- | --- | --- |
| REQ-001 | In every FULL change, offer a complete bounded fresh whole-change review after implementation-stage acceptance, without changing existing review gates or Git policy. | REVIEW-implementation-plan-v1.md section 1.1 D1 v1; section 5 | confirmed | AC01, AC05, AC06, AC10 |
| REQ-002 | REVIEW is a fourth standalone mode for PR, branch, commit/range and local comparison targets, without a FULL record. | REVIEW-implementation-plan-v1.md section 1.1 D2 v1; section 4 | confirmed | AC08, AC09 |
| REQ-003 | Reviewer execution and persistence boundaries keep the main FULL agent as the sole writer and prevent review-only actors from changing project state or gates. | REVIEW-implementation-plan-v1.md sections 2, 4-5 | pending decision | AC01, AC06 |
| REQ-004 | Review findings use independent evidence, candidate freshness, challenged hypotheses and an allowed clean or uncertain report. | REVIEW-implementation-plan-v1.md section 8 | proposed | AC02, AC03, AC04, AC07 |
| REQ-005 | Standalone review is read-only, conversation-reporting and does not switch to FULL, TEST or QA. | REVIEW-implementation-plan-v1.md sections 4-6 | pending decision | AC08, AC09 |
| REQ-006 | Evaluation may use the paired pilot cases only under an explicitly approved pilot scope. | REVIEW-implementation-plan-v1.md section 11 | pending decision | AC07 |
| REQ-007 | Preserve the existing stage, task, gate, staging, commit and push behavior exactly. | REVIEW-implementation-plan-v1.md section 2 and D3 | confirmed | AC05, AC10 |

### Acceptance criteria

| Acceptance criterion ID | Requirement ID(s) | Preconditions | Action | Observable expected result | Prohibited behavior | Verification method | Planned task | Evidence when due |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AC01 | REQ-001, REQ-003 | FULL implementation stage is complete and accepted; review is the current stage | Construct and reconcile review handoffs | Only the main FULL writer persists shared state; reviewer identity, context and limits are accurate | Delegate writes, repairs, approves or asks gate decisions | T1/T4 contract tests and manual review | T1, T4 | PLANNED |
| AC02 | REQ-004 | An applicable review target and sources are available | Apply the shared review method | Findings are supported and challenged; clean and uncertain reports are allowed | Unsupported confirmed findings or PASS by silence | T2 contract tests and report review | T2 | PLANNED |
| AC03 | REQ-004 | Approved behavior and candidate are available | Trace forward and reverse | Forward AC and reverse effect traces cover combined behavior and structure | Tracing only changed lines or a candidate test that self-authorizes itself | T2/T3 contract tests | T2, T3 | PLANNED |
| AC04 | REQ-004 | Candidate or authority is current | Compare exact revisions and content | Exact comparison and content changes determine evidence applicability | Using old evidence for a changed candidate or merged clean branch for local atoms | T3/T4 contract tests | T3, T4 | PLANNED |
| AC05 | REQ-001, REQ-007 | Implementation stage accepted | Prepare and offer the D1 packet | Packet appears at the correct stage; refusal preserves ordinary review; manual choice does not dispatch | Early packet, dispatch, skipped review or Git timing change | T4 tests and workflow-cycle review | T4 | PLANNED |
| AC06 | REQ-001, REQ-003 | A handoff is pending or interrupted | Resume and reconcile a matching report | A handoff reconciles exactly once without invalid authority advancing a gate | Replay, unrelated report or stale candidate release | T4 contract tests | T4 | PLANNED |
| AC07 | REQ-004, REQ-006 | Pilot scope is approved | Evaluate paired protocol cases | Observed, unverified and independent expected results remain separate | Inferring agent compliance from static instructions or changing D1/D2 | T5/T7 protocol and due pilot checks | T5, T7 | PLANNED |
| AC08 | REQ-002 | Fresh project/task with an explicit REVIEW selection | Review an authorized target | D2 works for PR, branch, range/commit and local change without a FULL record | Catalog initialization, project writes or FULL gate changes | T6 contract tests and standalone probes | T6 | PLANNED |
| AC09 | REQ-002, REQ-005 | Entry instruction is loaded | Select REVIEW from the live menu | Routing includes the starter and permission scan includes F09 and F12 | Missing route or active-path permission finding | T6 contract tests | T6 | PLANNED |
| AC10 | REQ-001, REQ-007 | Candidate is complete | Inspect workflow and diagram | Gate order, Git policy and verification-versus-finish separation remain accurate | Recursive review, combined finish gate or push delay | T7 and verification | T7, verification | PLANNED |

## Constraints and dependencies

- Existing repository is at HEAD a4e0d8cc0cecf894e24b9d718384c5a43586a36f and has no pending local work.
- The implementation plan is the supplied attachment; D1 v1 and D2 v1 are confirmed decisions.
- D3 is explicitly excluded and must not change Git behavior.
- T1-T7 must run in order; no task implementation may begin before discovery, grilling and all required gates.
- RED-01 and FIX-01 operating decisions do not appear in the supplied request or repository and must be confirmed before the first GREEN or repair. These are separate from draft approval.

## Assumptions and open questions

- Assumption: `my-agent-workflow/` is the workflow repository target named in the file plan.
- Open: none; FIX-01 is confirmed

## Decisions and provenance

| Decision ID | Revision | Related requirement / AC IDs | Proposal or exact decision | Status: `proposed` / `pending decision` / `confirmed` / `rejected` / `superseded` | Source and reference | Rationale, consequences, and superseded decision |
| --- | --- | --- | --- | --- | --- | --- |
| D1 v1 | v1 | REQ-001 / AC01, AC05, AC06, AC10 | Add a mandatory complete packet and optional fresh review choice after implementation-stage acceptance. | confirmed | REVIEW-implementation-plan-v1.md section 1.1; supplied owner reply referenced by the plan | Owner confirmed in prior conversation; refusal retains ordinary review |
| D2 v1 | v1 | REQ-002 / AC08, AC09 | Add REVIEW as a fourth standalone mode and support every listed target kind. | confirmed | REVIEW-implementation-plan-v1.md section 1.1; supplied owner reply referenced by the plan | Owner confirmed in prior conversation |
| D3 | proposed | REQ-007 / AC05, AC10 | Preserve staging, commit and push timing and boundaries; no change in this implementation. | confirmed out-of-scope | REVIEW-implementation-plan-v1.md section 1.1 D3 | Explicitly excluded open decision |
| D4 | v1 | REQ-003 / AC01, AC06 | Main-session ordinary review may be used only when isolation is not verified and independence is not required; disclose limitation. | confirmed | Owner reply "tak" in this conversation; REVIEW-implementation-plan-v1.md section 1.1 D4 | Explicitly accepts the proposed fallback and scope |
| D5 | v1 | REQ-003, REQ-005 / AC01, AC08, AC09 | Review actors may read authorized material and return text only. | confirmed | Owner selected "Tak — read-only i raport w rozmowie (Recommended)" in this conversation; REVIEW-implementation-plan-v1.md sections 1.1 D5, 4.2 | No execution, writes, delegation or repair |
| D6 | v1 | REQ-006 / AC07 | Run/record the 12 paired pilot cases as proposed. | confirmed | Owner reply "tak" in this conversation; REVIEW-implementation-plan-v1.md sections 1.1 D6, 11 | Pilot cannot change D1/D2 automatically |
| RED-01 | v1 | TDD implementation | Allow only one minimal GREEN attempt for each approved case after valid RED; never authorize repair. | confirmed | Owner reply "tak" after explanation in this conversation; skills/test-driven-development/SKILL.md section 6 | Separate FIX-01 remains required for repairs |
| FIX-01 | v1 | Repair and unexpected outcomes | Require a separate owner decision for each named repair, with at most one consumed attempt per approval. | confirmed | Owner reply "tak" in this conversation; instructions/full-workflow.md failure and repair decisions | No repair authority from RED-01, draft approval or task acceptance |

## Topic checkpoints

| Topic | Status: `active` / `resolved` / `unresolved` | Outcome and confirmed facts/decisions | Assumptions, options, open questions | Next action |
| --- | --- | --- | --- | --- |
| scope and confirmed decisions | resolved | D1/D2/D4/D5/D6, RED-01 and FIX-01 confirmed; D3 excluded; repository at a clean reference HEAD | None | Proceed to grilling |

## Resume checkpoint

- Pending question: Czy zakres obejmuje dokładnie oba wyniki: D1 w FULL po akceptacji implementation stage oraz D2 jako standalone czwarty tryb, bez zmiany D3 i bez nowych polityk publikacji?
- Next action: Record the owner reply to Goal and scope, then continue grilling
