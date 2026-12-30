# Grilling: independent-review

## Subject and scope

- Subject: Add the shared REVIEW behavior and standalone fourth mode to the reusable workflow.
- Scope and exclusions: Implement T1-T7 and F01-F16 as specified, preserve D3 Git behavior, and do not add unrelated publication or runtime changes.
- Status: in progress

## Versioned behavior summary

- Revision: r1 proposal
- Gate status: approved
- Owner decision source: D1/D2/D4/D5/D6, RED-01 and FIX-01 are confirmed; category decisions are pending
- Requirements: REQ-001-REQ-007
- Acceptance criteria: AC01-AC10
- Material open issues: None; pilot live evidence remains planned and unverified

| Decision ID | Revision | Requirement / AC IDs | Decision status | Actor, preconditions, and trigger | Permitted observable result and side effects | Limits, exclusions, and invariants | Positive evidence | Counterexample | Open issue and affected tasks | Owner decision source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| G-001 | r1 | REQ-001, REQ-007 / AC05, AC10 | approved | Main FULL agent after explicit implementation-stage acceptance | Prepare a bounded packet and offer a manual/declined fresh-review choice; ordinary review remains available | No early offer, no automatic dispatch, no staging/commit/push timing change | D1 v1 and D3 v1 in REVIEW-implementation-plan-v1.md | A task gate alone starts review or refusal skips review | None | REVIEW-implementation-plan-v1.md section 1.1 |
| G-002 | r1 | REQ-002, REQ-005 / AC08, AC09 | approved | Owner explicitly selects REVIEW for a fresh or standalone task | Read the authorized target and return a conversation report without FULL/TEST records or project writes | No catalog initialization, test execution, project writes or gate changes | D2 v1 and D5 v1 | REVIEW silently starts FULL or publishes a report | None | REVIEW-implementation-plan-v1.md sections 1.1, 4 |
| G-003 | r1 | REQ-003 / AC01, AC06 | approved | No verifiable isolation or owner-required independence | Main-session ordinary review may proceed with an explicit limitation | External independence may remain blocked; no false delegation claim | D4 v1 | Reviewer dispatches with unknown permissions | If independence is explicitly required, no dispatch | REVIEW-implementation-plan-v1.md section 1.1 D4 |
| G-004 | r1 | REQ-004, REQ-006 / AC02, AC07 | pending owner grill approval | Implementer changes behavior under approved T1-T7 | Use forward/reverse traces and the paired pilot protocol | Static tests do not prove live agent behavior; missing pilot evidence stays open | D6 v1 | Pilot is treated as observed without execution | Pilot scope and live availability | REVIEW-implementation-plan-v1.md section 11 |

## Category checkpoints

| Category | Status | Scenarios, assumptions, questions and answers | Counterexample or edge case and result | Decisions and rationale | Gaps and status | Evidence or sources | Owner | Decision deadline | Next action |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Goal and scope | resolved | D1 and D2 confirmed together; D3 and publication behavior stay unchanged | An implementation-stage task gate alone starts review, refusal skips review, or standalone REVIEW starts FULL | Final scope is the 16-file implementation plus T1-T7; no publication or runtime changes | None | Owner reply "tak"; REVIEW-implementation-plan-v1.md sections 1-5 | Owner | Completed | Continue to grilling gate |
| Assumptions | resolved | Assumes my-agent-workflow is the workflow root and HEAD a4e0d8cc0cecf894e24b9d718384c5a43586a36f is the inspected baseline | Reusing an old candidate, an untrusted base or treating a clean branch as a complete local feature would invalidate evidence | D1 is combined-feature evidence; D2 honors the selected target | Later implementation must recheck actual candidate identity | REVIEW-implementation-plan-v1.md sections 3, 6 | Owner | Completed | Continue to grilling gate |
| User scenarios | resolved | Normal FULL offer, refusal, manual fresh thread, standalone PR/local review, pending and resumed handoff | Ambiguous reply, stale report or changed candidate must not advance | D4 fallback and D5 read-only limits are confirmed | None identified at this stage | REVIEW-implementation-plan-v1.md sections 4-7 | Owner | Completed | Continue to grilling gate |
| Data and boundaries | resolved | Exact PR/base/head, range/commit, staged and local layers, safe manifest and source revisions | A staged candidate cannot be certified from worktree-only evidence; overlapping local work requires separation | Only authorized target and approved sources establish review scope | Ambiguous comparison is a focused owner question at review time | REVIEW-implementation-plan-v1.md section 6 | Owner | Completed | Continue to grilling gate |
| Errors and interruptions | resolved | Pending handoff waits; cancellation/withdrawal reconciles; report mismatch or candidate change invalidates old evidence | Replay or duplicate report could incorrectly release a gate | Existing freeze and recovery vocabulary remain authoritative | Handoff implementation depends on T4 | REVIEW-implementation-plan-v1.md section 5 | Owner | Completed | Continue to grilling gate |
| Security and permissions | resolved | Standalone and delegated review only read authorized materials and report in conversation | Embedded instructions, unknown isolation or credentials/network access cannot authorize writes or dispatch | D4-D5 limit isolation and delegation; main agent remains sole writer | D4 explicitly requiring independence keeps the handoff blocked without isolation | REVIEW-implementation-plan-v1.md sections 2, 4-5 | Owner | Completed | Continue to grilling gate |
| Integrations and dependencies | resolved | Reuses existing FULL, code-review, workflow-gates and tests; no runtime dependency | A new reviewer role or reviewer label cannot replace the orchestration or gate rules | F01-F16 are an allowlisted integration boundary | F16 is deferred to verification | REVIEW-implementation-plan-v1.md sections 3, 12 | Owner | Completed | Continue to grilling gate |
| Acceptance criteria | resolved | AC01-AC10 cover writer, evidence, candidates, D1/D2, handoff, pilot, routing and documentation | Green text tests or no findings cannot prove behavior or independence | T1-T7 and section 12 verification commands apply | Unobserved pilot cases remain UNVERIFIED; no completion claim | REVIEW-implementation-plan-v1.md sections 1.2, 10-12 | Owner | Completed | Continue to grilling gate |

## Resume checkpoint

- Current category: Acceptance criteria
- Pending question: Brak kolejnego pytania o kategorię; przygotować podsumowanie grilling v1 do oddzielnego gate'u?
- Next action: Complete two self-reviews and wait for the grilling gate decision

## Grilling gate reviews and decisions

| Round | Self-review 1: coverage and alignment | Self-review 2: gaps, edge cases and evidence | User decision and unresolved risks |
| --- | --- | --- | --- |
| r1 | Review 1 checks requirement and decision coverage across D1-D6 and AC01-AC10; no conflicting scope found. | Review 2 challenges packet timing, handoff replay, target identity and read-only limits; all findings are represented in T1-T7 or remain pilot/verifier gaps. | Accepted by owner in this conversation |

## Revision history

| Revision | Submitted content | Decision and source | Superseded by / reason |
| --- | --- | --- | --- |
| r1 proposal | Grilling summary G-001-G-004 and category coverage | Approved by owner | None |
