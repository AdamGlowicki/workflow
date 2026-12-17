# Architecture / design: agent workflow / brainstorm topic checkpoints

Document state: proposed change design

## Context and requirements

Long requirements-discovery conversations can make the current topic, decisions, and unresolved questions difficult to recover, and the user may not know when the agent is saving the discussion. Current instructions require incremental updates and checkpoints before questions, but they do not define or require user-visible topic boundaries.

Requirements: `docs/features/agent-workflow/changes/brainstorm-topic-checkpoints/requirements.md`.

The change is limited to full-workflow requirements discovery. It preserves the original problem statement, makes topic boundaries explicit in conversation, and ties those boundaries to persisted records.

## Acceptance criteria and assumptions

- [ ] `requirements.md` captures the initial problem statement, initial understanding, and assumptions separately from confirmed requirements before the first brainstorming question.
- [ ] The agent clearly announces the start of each brainstorming topic.
- [ ] Before moving to another topic or stopping, the agent clearly announces closure and records the topic outcome, confirmed decisions, assumptions, open questions, and next action.
- [ ] `progress.md` identifies the current or most recently closed topic and a concrete resume action.
- [ ] An interrupted topic is closed as unresolved, with known facts/options and the next step recorded; it is not represented as decided.
- [ ] On resumption of a topic still marked active, the agent uses only saved notes, closes it as unresolved if it cannot be completed, and asks rather than inventing missing context.
- [ ] Static contract tests cover the requirements template, progress template, brainstorming skill, and orchestrator instructions.
- [ ] README accurately describes topic checkpoints and the remaining limitation that instructions do not enforce model behavior.
- Assumption: a topic is one coherent requirements issue; it is closed as resolved or explicitly unresolved before the agent changes topics.

## Options considered

- Add only a sentence to the brainstorming skill: smallest change, but leaves no structured place for topic state and little regression coverage.
- Add explicit topic announcements, checkpoint structure in both records, routing instructions, and contract tests: chosen because it connects user-visible behavior with resumable state and makes the contract testable.

## Chosen solution

Update the full-workflow instructions and record templates:

1. Add an `Initial input and baseline understanding` section to `templates/requirements.md` with separate fields for the original user input, initial understanding, and assumptions/open points, clearly separated from confirmed requirements.
2. Add a topic-checkpoint section to `templates/requirements.md` with a topic name, state (`active`, `resolved`, or `unresolved`), concise outcome, decisions/options/open questions, and next action.
3. Add a current brainstorming topic field to `templates/progress.md`. At topic start, announce the topic and record it as active before discussion. At topic closure, announce the closure and checkpoint the result before asking about or starting a different topic. For interruption, close as unresolved and record the resumption action.
4. Update `skills/brainstorming/SKILL.md`, `AGENTS.md`, and `agents/orchestrator.md` to make the sequence and user-visible announcements mandatory. Keep the existing question-level checkpoint rule and all approval gates; topic boundaries complement rather than replace them.
5. Add contract tests that check the required instructions and template fields, and update the README's description of checkpointing and interruption limits.

No runtime service or new automation is introduced. Existing Markdown records remain the source of persisted workflow state.

## Contracts and error handling

- Topic status is explicit: `active`, `resolved`, or `unresolved`; only `resolved` indicates that the topic's blocking questions have been settled.
- The agent updates the records before moving on. If writing a checkpoint fails, it reports the failure and does not claim the topic was saved or proceed as if context were persisted.
- On resumption, `progress.md` identifies the current topic and the agent reads `requirements.md` to recover its last saved checkpoint. If a topic remains `active` after interruption, continue only from saved notes and close it as unresolved if more context is needed; if the available record is ambiguous, ask rather than infer.
- The full workflow uses these rules. Light mode and test mode retain their distinct existing processes.

## Risks and verification

- Instruction and string-contract tests prove that the rules and fields exist, not that an agent follows them in a live conversation. A fresh user-mediated conversation is still needed to validate runtime behavior.
- Extra structure can become repetitive; use concise topic summaries and avoid copying a transcript.
- Verify with `python3 tests/test_workflow.py`, formatting checks, and a consistency check of the templates and references.

## Deployment and open decisions

- No migration or external deployment. Updated workflow files must be copied into consuming projects following the README update procedure.
- No unresolved design decision; user approved full workflow and the topic-boundary and unresolved-topic behavior during requirements discovery.

## Resume checkpoint

- Pending question: none
- Next action: none; the design was implemented and final verification was approved with the live-compliance limitation recorded.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Requirements alignment: checked the user's original concern, initial-input/assumption preservation, explicit topic announcements, persisted outcomes, interrupted-topic handling, and boundary with existing gates against the requirements and proposed components. All are covered; no blocking omissions. Limitation: this is a design review, not runtime evidence. | Risk/edge-case review: checked active/resolved/unresolved states, save failures, resumption from active topics, and the risk of implying unsaved discussion was preserved. The design requires saved notes only and a clear unresolved state; no blocking issue found. Limitation: static tests cannot prove live behavior. | User approved proceeding to planning. Live compliance remains unverified until a fresh behavioral check. |
