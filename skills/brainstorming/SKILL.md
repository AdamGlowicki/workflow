---
name: brainstorming
description: Discover requirements and resolve ambiguity before designing a feature or change.
---

# Discover requirements

1. Before the first requirements question, create the change's `requirements.md` from `templates/requirements.md` and initialize `progress.md` as described in `AGENTS.md`. Inspect the request and referenced materials. Compare them with the relevant feature documentation and code to understand existing behavior and constraints; note discrepancies rather than assuming either is current.
2. Identify the goal, users, scope, expected behavior, constraints, and testable acceptance criteria. Include measurable non-functional requirements such as security, performance, or accessibility when relevant; do not invent thresholds.
3. Distinguish confirmed facts and decisions from assumptions and open questions. Record non-blocking assumptions and their potential impact; do not present them as confirmed.
4. When a missing decision blocks the design or changes the outcome, ask one focused question at a time; do not ask for information available in the project. Explain meaningful tradeoffs where appropriate.
5. For significant changes, discuss viable options and recommend one. Obtain required decisions before implementation.
6. Update `requirements.md` incrementally with confirmed decisions, rationale, assumptions, options, open questions, and the next step. Before each question persist its exact wording and pending state; record the answer before the next question. Update the resume point in `progress.md` as described in `AGENTS.md`.

Produce agreed scope and acceptance criteria, or record the decision blocking progress. Brainstorming is part of the architecture stage; apply the two-review decision gate after the architecture stage, not as an additional gate here.
