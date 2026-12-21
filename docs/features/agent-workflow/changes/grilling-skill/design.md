# Architecture / design: agent workflow / grilling skill

Document state: proposed change design

## Context and requirements

Current full workflow starts architecture with requirements discovery, then proceeds directly to design. The existing brainstorming skill separates assumptions from confirmed requirements, and later review gates consider edge cases, but there is no dedicated, mandatory grilling activity with its own progress record and decision before design.

The user requests a separate skill and a substantial, recoverable grilling activity for every full-workflow change. The agreed requirements, categories, checkpoint cadence, completion criteria, and user decisions are in `requirements.md` in this change directory.

## Acceptance criteria and assumptions

- [ ] Each full-workflow change performs grilling after brainstorming and before design, describes its subject, performs two self-reviews and waits for a separate user decision.
- [ ] All eight agreed categories have a result or a reason for non-applicability; each applicable category has at least one concrete question or scenario, a counterexample or edge case, and its result.
- [ ] Identified issues that change scope, behavior, permissions or verification block design until resolved; other open questions have an owner, decision deadline and next action.
- [ ] `grilling.md` captures agreed details and is checkpointed before every question, after every answer, on category changes and before pauses; `progress.md` enables recovery.
- [ ] The user may request corrections, followed by two fresh self-reviews and a new decision; the later architecture gate remains separate.
- [ ] Static tests cover ordering, routing, gate behavior, template fields and recovery; runtime compliance is not inferred from them.

## Options considered

- Extend brainstorming only: fewer files, but no distinct skill or dedicated progress and decision as requested.
- Add a separate agent: could provide another perspective when supported, but would not itself guarantee independent execution or address checkpointing. The existing architect role can perform the activity.
- Add a dedicated skill and per-change record within the architecture stage: chosen because it gives grilling its own activity and decision without inventing a new top-level stage or duplicating the architecture gate.

## Chosen solution

1. Keep `architecture` as the top-level stage and use the sequence `requirements discovery` → `grilling` → `design`. The orchestrator routes grilling to the architect role and loads a new `skills/grilling/SKILL.md`; no separate agent is implied.
2. Create `grilling.md` from a new template when grilling begins. Announce and record the precise subject and scope. Cover the eight categories agreed in requirements: goal and scope, assumptions, user scenarios, data and boundaries, errors and interruptions, security and permissions, integrations and dependencies, and acceptance criteria. For each category, record the result or a specific reason it does not apply; for each applicable category record at least one concrete question or scenario, a counterexample or edge case, and the result.
3. Keep the agreed detailed fields in `grilling.md`, including decisions, rationale, evidence or sources, issue status, and owner, decision deadline and next action for unresolved questions. Record confirmed requirement changes in `requirements.md` with their rationale; do not allow it to contradict `grilling.md`. Keep `progress.md` as the concise resume pointer to the current category, exact pending question and gate.
4. Persist the current state before every question, after every answer, on category changes and before pauses. On resumption read `progress.md` first, then `grilling.md` and relevant requirements. If state or a decision is missing, ask rather than reconstruct it. If writing fails, report it and stop.
5. Before proceeding to design, resolve all identified issues that change scope, behavior, permissions or how results are verified. Other unresolved questions may remain only with their owner, decision deadline and next action explicitly recorded; ask if these are unknown rather than inventing them.
6. Conduct two separate self-reviews of the grilling record and relevant requirements: first coverage and decisions, then gaps, contradictions, edge cases and evidence. Record both and stop at a distinct user decision. On fixes, record the decision, make agreed corrections, update affected requirements, repeat both reviews and ask again. Proceed to design only after explicit approval and no blocking issue remains. Approval of grilling is not approval of the architecture stage or a commit.
7. Update routing and recovery instructions, the architect role, brainstorming/design handoff, progress template, README, workflow diagram and static contract tests. Keep the current feature architecture as the last verified snapshot until final verification, when its update is due.

## Contracts and error handling

- Use the existing `in progress`, `awaiting decision`, and `blocked` status vocabulary. Persist exact pending questions and the category or grilling gate so a resumed agent does not confuse it with the later architecture gate.
- Mark missing required coverage, unknown ownership/deadline for a deferred question, failed checkpoint writes, or unresolved scope/behavior/permissions/verification issues explicitly; do not proceed to design or claim approval. A user decision does not resolve a blocker by itself.
- Record non-applicability with a concrete reason, not a bare checkbox. Preserve earlier answers and review rounds when revising a decision; do not claim independent agents for same-agent self-reviews.
- For existing changes already past this point, preserve actual recorded history; never fabricate grilling, retroactive approval, or evidence. Decide how to handle a missing grilling record before continuing and ask the user if the required action is unclear.
- `grilling.md` stores the detailed work, `requirements.md` stores confirmed requirements, and `progress.md` stores the resume pointer. No automatic thread memory or platform-enforced routing is claimed.

## Risks and verification

- A mandatory eight-category pass adds time even for small changes; depth varies with the change, but required results or reasoned non-applicability are not skipped.
- A minimum of one scenario or question per applicable category is a floor, not evidence that all cases have been covered; identify additional cases where needed and document limits.
- Run the existing workflow suite with new focused contract tests and inspect changes for correct graph order, gates, persistence, and resumed pending decisions. Static assertions cannot establish actual agent behavior; report that limitation.

## Deployment and open decisions

- No external agent service or new stage is required. Updated workflow instructions, skill, template and supporting documents must be available to consuming projects.
- Existing change records must retain their history and decisions; do not silently invent past grilling.
- No unresolved design decision has been identified. No commit or push is authorized by this design.

## Resume checkpoint

- Pending question: none.
- Next action: prepare the atomic implementation plan and present its two stage reviews for a separate decision.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Requirements and design alignment: checked the user's eight categories, minimum concrete analysis, separate skill, placement, self-reviews, separate decision, checkpoint cadence and record fields against the proposed components. All are represented. Limitation: this is a design review, not runtime evidence. | Risk and recovery review: examined blocking and deferred issues, write failure, resumed pending decisions, repeated reviews after fixes, existing changes, and separation from the architecture gate. No blocking design finding. Static tests and instructions will not guarantee live compliance. Both reviews were performed by the same agent. | User approved requirements and design and authorized planning. No implementation or commit authorized. |
