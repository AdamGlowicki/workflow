# Requirements: agent workflow / grilling skill

## Initial input and baseline understanding

- Original user input: "ok, dodajmy  ten grilling jako skill i wplecmy go we flow, to jest bardzo wazney etpa musimy mu posiwcic duzo czasu, postepy grillingu tez mussza byc zpaisywane"
- Initial understanding: Add an explicit grilling skill to the workflow to challenge assumptions and uncover gaps and edge cases, give the activity sufficient attention, and persist its progress so it can be resumed.
- Initial assumptions and open points: The exact position and approval boundaries, depth, stopping criteria, and persistence format need clarification. Current instructions contain requirements discovery and later edge-case reviews, but do not require a systematic grilling activity during discovery.

## Goal and context

Make critical examination of requirements and assumptions an explicit, recoverable part of the full workflow before important gaps reach implementation.

## Scope

- In scope: grilling skill, its integration into the workflow, and persistent progress.
- Out of scope: changes to external agent platforms or claims that instructions guarantee runtime behavior.

## Requirements and acceptance criteria

- [ ] A distinct grilling skill guides systematic questioning of assumptions, gaps, and edge cases.
- [ ] In full workflow, grilling happens after brainstorming and before architectural design.
- [ ] Grilling is mandatory for every full-workflow change, including small changes; the depth is adapted to the change while every category is covered or justified as not applicable.
- [ ] Before grilling, clearly describe what is being examined; after grilling, stop for a separate explicit user decision before design.
- [ ] Before that decision, perform and record two self-reviews; do not describe them as independent agents if one agent performs both.
- [ ] Grilling receives sufficient attention rather than being treated as a cursory check; define observable expectations without inventing a time threshold.
- [ ] Cover every category: goal and scope, assumptions, user scenarios, data and boundaries, errors and interruptions, security and permissions, integrations and dependencies, and acceptance criteria. Persist a result or a reason why each category does not apply.
- [ ] In each applicable category record at least one concrete question or scenario, consider a possible counterexample or edge case, and record the result.
- [ ] Before design, resolve all identified issues that change scope, behavior, permissions, or how the result is verified. Record other unresolved questions with an owner and decision deadline.
- [ ] Grilling progress is persisted and recoverable after interruption; agree what is recorded and where.
- [ ] Keep detailed grilling progress in a separate `grilling.md` per change and the resume point in `progress.md`.
- [ ] Save before every question, after every answer, on category changes, and before pausing.
- [ ] For each category, record topic and status, examined scenarios and assumptions, questions and answers, decisions and rationale, gaps and their status, evidence or sources, and owner, decision deadline and next action for open issues.
- [ ] Verify instruction integration and persistence contracts, while distinguishing static checks from actual runtime behavior.

## Constraints and dependencies

- Preserve the existing requirements-first sequence and explicit user approval gates unless the user approves a change.
- Instructions and Markdown records cannot guarantee that an agent complies at runtime.

## Assumptions and open questions

- None blocking for requirements discovery. Runtime compliance remains unverified until separately observed.
- User noted that terms such as "istotne" and "blokujące" leave too much room for interpretation; coverage and closure need concrete criteria.

## Confirmed decisions

- User selected full workflow for this change.
- User requested a separate skill integrated into the workflow, with substantial attention and persisted progress.
- User selected grilling after brainstorming and before architectural design.
- User requires a separate decision after grilling before design and a clear description of what is being grilled.
- User requires two self-reviews before the separate grilling decision.
- User requires all eight listed categories to be addressed, each with a recorded result or justification for not applying.
- User requires issues changing scope, behavior, permissions, or verification to be resolved before design; other open questions remain recorded with an owner and decision deadline.
- User selected a separate `grilling.md` per change for detailed progress, with the resume point in `progress.md`.
- User requires checkpoints before each question, after each answer, on category changes, and before pauses.
- User approved recording category status, scenarios, assumptions, questions and answers, decisions and rationale, gaps and status, evidence or sources, and owner, decision deadline and next action for open issues.
- User requires grilling for every full-workflow change, including small changes, with analysis depth adapted to the change and all categories addressed.
- User requires at least one concrete question or scenario, a possible counterexample or edge case, and its result in each applicable category.

## Topic checkpoints

| Topic | Status: `active` / `resolved` / `unresolved` | Outcome and confirmed facts/decisions | Assumptions, options, open questions | Next action |
| --- | --- | --- | --- | --- |
| Placement and approval boundaries | resolved | Grilling runs after brainstorming and before design, clearly describes its subject, and stops for a separate user decision after two self-reviews. | None blocking for placement and approval. | Define depth and stopping conditions. |
| Depth and stopping conditions | resolved | Cover all eight categories or record why not applicable. Resolve issues changing scope, behavior, permissions, or verification before design; record other questions with owner and decision deadline. | No fixed duration was specified; coverage and blocking criteria define completion. | Clarify persistence and resumption. |
| Persistence and resumption | resolved | Use `grilling.md` and `progress.md`; save before each question, after each answer, on category changes and before pauses. Record category status, scenarios, assumptions, questions and answers, decisions and rationale, gaps, sources, and open-issue owner, decision deadline and next action. | None blocking for persistence. | Clarify when grilling is mandatory. |
| Applicability | resolved | Grilling is mandatory for every full-workflow change, including small changes; depth varies but all categories are addressed. | No exception specified for full-workflow changes. | Define minimum work for each applicable category. |
| Minimum category analysis | resolved | Each applicable category requires at least one concrete question or scenario, a possible counterexample or edge case, and its result. | None blocking. | Begin design under the current workflow. |

## Resume checkpoint

- Pending question: none.
- Next action: proceed to architectural design under the existing workflow; present the design and two stage reviews for the user's decision before planning.
