---
name: brainstorming
description: Discover requirements and resolve ambiguity before designing a feature or change.
---

# Discover requirements

1. Before the first requirements question, create the change's `requirements.md` from `templates/requirements.md` and initialize `progress.md` as described in `AGENTS.md`. Record the original user input, your initial understanding, and initial assumptions/open points separately from confirmed requirements. Inspect the request and referenced materials. Compare them with the relevant feature documentation and code to understand existing behavior and constraints; note discrepancies rather than assuming either is current.
2. Organize requirements discovery into coherent topics, one issue at a time. Before discussing a topic, announce the start of each topic clearly to the user and record it as `active` in the topic checkpoint and `progress.md`.
3. First understand the problem, why it matters, who is affected, and the desired outcome. Identify the scope, expected behavior, constraints, and testable acceptance criteria. Include measurable non-functional requirements such as security, performance, or accessibility when relevant; do not invent thresholds.
4. Distinguish confirmed facts and decisions from assumptions and open questions. Record non-blocking assumptions and their potential impact; do not present them as confirmed.
5. When the problem or a decision affecting the outcome is unclear, ask one focused question at a time; do not ask for information already established by the request or available in the project. Explain meaningful tradeoffs in user-facing behavior where appropriate.
6. Focus on the need and desired behavior rather than proposing a technical architecture. Do not select or recommend a technical solution until the important requirements are understood and blocking questions are resolved. Leave technical alternatives and recommendations to `skills/architecture/SKILL.md`. Record any user-specified technical constraints or mandated solutions faithfully and carry them into design; do not reopen them without reason.
7. Update `requirements.md` incrementally with confirmed decisions, rationale, assumptions, options, open questions, and the next step. Before each question persist its exact wording and pending state; record the answer before the next question. Update the resume point in `progress.md` as described in `AGENTS.md`.
8. Before opening another topic or stopping, announce the closure of each topic clearly to the user. Record its concise outcome, confirmed facts/decisions, assumptions, unresolved questions, and next action; set its status to `resolved` or `unresolved` and update `progress.md` before continuing. If pausing before resolution, close it as `unresolved`; do not imply a decision.
9. On resumption, read `progress.md` first and continue an `active` topic only from saved notes. If its context is insufficient or uncertain, ask the user; close the topic as `unresolved` with the known state and next step rather than inventing unsaved discussion. If writing a checkpoint fails, report the failure and do not claim it was saved or proceed as though it were.

Proceed to grilling only once the problem, desired outcome, scope, and acceptance criteria are understood and blocking questions are resolved; otherwise record the blocker and wait. Use `skills/grilling/SKILL.md` and obtain its separate gate approval before design. Brainstorming is part of the architecture stage; apply the two-review decision gate after the architecture stage, not as an additional gate here.
