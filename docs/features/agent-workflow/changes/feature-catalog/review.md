# Review: agent workflow / feature catalog

## Whole-change review

- Scope and evidence: Same agent reviewed requirements, approved design and plan, the actual instruction diff, both new templates, static tests and task evidence. The review was not independent.
- Findings:
  - **R2 — medium, `AGENTS.md:29`, `tests/test_workflow.py:431-432`:** when changed feature behavior cannot be verified, instructions say to flag the lack of verification and notify the user but do not say to persist the warning with the affected catalog entry. An agent could mention it only in the conversation, leaving a later reader with an apparently current entry. The static check accepts that ambiguity. Explicitly retain the last confirmed description, mark the entry or its catalog-visible status unverified, and test the requirement, while preserving the separately agreed no-catalog-after-refusal behavior.
- Decision: User authorized fixing R2 and repeating the required reviews; no approval to proceed to verification was given.
- Follow-up, round 2: R2 is resolved at the instruction-contract level. The revised instructions require retaining the last confirmed description, marking the affected entry as unverified, creating only clearly provisional entries in an existing catalog, and clearing the mark after verification. They retain the no-catalog-after-refusal and write-failure rules. The template and static contract reflect the change. No additional finding identified in the repeated whole-change review.
- Follow-up, round 3: Verification finding V1 was fixed in T1: automatic catalog maintenance is scoped to light/full, and test-mode changes to the catalog require a separate specific user instruction. Static contracts cover both clauses. Rechecking the whole change identified no additional finding.
- Follow-up, round 4: Revalidated the review against the user's revised acceptance criterion and the approved design and plan. Implementation behavior is unchanged; R2 and V1 remain resolved at the instruction-contract level. No additional finding identified.
- Hypotheses, limitations, and unresolved risks: The user deferred the fresh-conversation test for later production use; it remains unperformed and static checks do not prove agent compliance.

## Resume checkpoint

- Pending question: none.
- Next action: Resume final static verification.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Same agent checked that the whole-change review compares the actual changes with requirements, design, plan and available checks. R2 is recorded with its triggering condition and impact; no missing scope found. Limitation: this is not an independent review. | Same agent separately checked R2 against the user's answer about an unverified entry, absent catalogs and refusal, plus the 21 static tests. R2 remains actionable; fresh-conversation behavior remains unverified. No additional finding identified. | User authorized fixing R2 and repeating reviews; both gate reviews were performed by the same agent. |
| 2 | Same agent rechecked the whole-change review against requirements, approved design and plan, actual instructions, templates, tests and T1 evidence. R2's documented resolution addresses its stated cause; no further finding identified. Limitation: the review is not independent and static checks do not prove agent behavior. | Same agent separately rechecked R2 for an existing entry, a missing entry in an existing catalog, absent catalog, refusal, later verification, confirmed deletion and failed writes; also checked initialization and mode boundaries. No new finding identified. The required fresh-conversation test remains unperformed. | User approved the review stage and transition to verification; both gate reviews were performed by the same agent. |
| 3 | Same agent rechecked the whole-change review, V1 fix, approved mode boundaries and T1 evidence. V1 is addressed at the instruction-contract level; no additional finding identified. Limitation: the review is not independent and does not establish live behavior. | Same agent separately rechecked QA permission boundaries, first-use state, light/full maintenance, R2's unverified entries, refusal and static test scope. No new finding identified; live testing remains deferred by the user. | User approved the review stage and transition to static verification; both gate reviews were performed by the same agent. |
| 4 | Same agent rechecked the whole-change review against the revised requirements, approved design and plan and existing T1 evidence. No implementation behavior changed and no new finding was identified. | Same agent separately rechecked R2, V1, mode boundaries, consent and recovery, and that deferred live behavior is not described as verified. No additional finding identified; the review remains same-agent, not independent. | User approved the review-stage revalidation and transition to final static verification; both gate reviews were performed by the same agent. |
