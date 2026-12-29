---
name: grilling
description: Challenge requirements through structured scenarios, assumptions, gaps, and resumable decision checkpoints.
---

# Grill the requirements

Run for every full-workflow change after brainstorming and before design, even for small changes. The architect role owns this activity; do not claim a separate agent ran if the entry agent performs it.

## Approved behavior boundary

Only behavior justified by the current approved grilling decisions may be introduced or changed. Before approval, compare proposals with the user's stated intent and constraints, label unresolved items as proposals, and do not change deliverables. Preserve existing behavior unless a change was approved. Silence, convention, a passing test, an accepted draft, or an agent recommendation cannot add a requirement. A later explicit correction immediately suspends conflicting work; reconcile it with the approved revision before proceeding. Keep decision and approval evidence tied to the exact revision.

1. Read `requirements.md` and the relevant project context. Create `grilling.md` from `templates/grilling.md` at the start; set `progress.md` to the grilling activity and link the record. Clearly announce and record the subject and scope being examined before questioning.
2. Before each category, announce what is being examined and record it as current. Examine every category below. Record a result or a specific reason it does not apply; a bare checkbox is not sufficient. For every applicable category, record at least one concrete question or scenario, consider a possible counterexample or edge case, and record its result. This is a minimum, not a limit: pursue further cases when needed to understand the change. Track each category as `not started`, `active`, `resolved`, `unresolved` or `not applicable`; do not mark it resolved when required evidence is missing.

   - **Goal and scope**: desired outcome, affected users, exclusions and conflicts.
   - **Assumptions**: what is assumed, what supports it and what happens if it is false.
   - **User scenarios**: normal, alternate and unexpected user actions.
   - **Data and boundaries**: input validity, empty values, limits and existing data.
   - **Errors and interruptions**: failures, retries, partial work and recovery.
   - **Security and permissions**: access boundaries, sensitive information and relevant risks.
   - **Integrations and dependencies**: external systems, compatibility and unavailable dependencies.
   - **Acceptance criteria**: observable outcomes, verification and ambiguous success or failure.

3. Distinguish evidence and confirmed decisions from proposals, assumptions and unverified hypotheses. Assign each behavior decision a stable ID and revision, link it to requirement and acceptance-criterion IDs, and record the source of any owner decision. Ask focused questions rather than inventing answers, owners or dates. Record category status, examined scenarios and assumptions, questions and answers, decisions and rationale, gaps and status, evidence or sources, and the owner, decision deadline and next action for open questions. Record confirmed requirement changes in `requirements.md` without erasing decision history.
4. Before the existing grilling gate, prepare one concise, versioned behavior summary in `grilling.md`. Record each decision's actor, preconditions, trigger, observable result, permitted side effects, limits and invariants, independent positive evidence, meaningful counterexample, and open issues with affected requirements or tasks. Keep the full requirement and acceptance-criterion definitions in `requirements.md`; link to them instead of maintaining competing copies. A pending row has no approval source.
5. Ask for approval of the identified summary revision as part of the existing grilling gate, not as a separate approval for each row. The approval applies only to the identified revision and content. Preserve submitted revisions, their status and the original reply reference. An agent-written summary, status field or copied decision cannot establish approval. Do not begin design with a material open issue.
6. Persist the exact pending question and current state in `grilling.md` and `progress.md` before every question; persist the answer and resulting decisions after every answer, on category changes and before pausing. If a checkpoint cannot be written, report the failure and stop. On resumption read `progress.md` first, then `grilling.md` and relevant requirements; if a decision or context is missing, ask instead of reconstructing it.
7. Before design, resolve every identified issue that changes scope, behavior, permissions or verification. Other open questions require an owner, decision deadline and next action; if any are unknown, ask and do not invent them. Mark missing coverage or unresolved blockers in both records, set progress to `blocked` and do not start design. If more user input can resolve a blocker, record and ask the focused question before waiting.
8. After coverage and required decisions are complete, perform two self-reviews using `skills/code-review/SKILL.md`: first check coverage and alignment with requirements and decisions; second re-examine gaps, contradictions, edge cases and evidence. Record both scopes, findings and limitations in `grilling.md`; do not claim independent reviewers when the same agent performs both.
9. Record the separate grilling gate and exact pending question in `grilling.md` and `progress.md`, summarize the subject, results, open risks and reviews, and ask the user to choose fixes or proceed. Stop and wait for explicit approval even when there are no findings. If fixes are requested, record and perform only agreed corrections, update affected requirements, repeat both self-reviews and ask again. On approval, record the decision and accepted non-blocking risks in both records. Only if no blockers remain, mark grilling `completed` and update `progress.md` to the design activity. Never proceed to design with a blocker or infer gate, stage, commit or push approval.
