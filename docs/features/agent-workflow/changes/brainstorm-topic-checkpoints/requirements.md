# Requirements: agent workflow / brainstorm topic checkpoints

## Initial input

> "mam wrazenie ze dlugi brainstorming powoduje jednak utrate kontekstu i brak zapisywania zmian do plikow"

The user wants the original problem and the first understanding/assumptions preserved before brainstorming questions begin, and wants explicit, communicated topic boundaries that serve as clear checkpoints.

## Goal and context

Make long requirements-discovery conversations easier to follow and resume by explicitly announcing when a brainstorming topic starts and ends, and persisting the result at those boundaries.

## Scope

- In scope: record the original user input and initial understanding/assumptions before the first brainstorming question; explicitly communicate topic start and end; checkpoint topic outcomes and unresolved items in the requirements record and resume state in `progress.md`.
- Out of scope: changing architecture, planning, implementation, review, commit, or verification gates.

## Requirements and acceptance criteria

- [ ] Preserve the user's initial problem statement in `requirements.md` before asking brainstorming questions.
- [ ] Record the initial understanding and any assumptions separately from confirmed requirements before asking the first question.
- [ ] Clearly announce the start of each brainstorming topic to the user.
- [ ] Clearly announce the end of each topic and record its outcome, confirmed decisions, assumptions, and unresolved questions before opening another topic or stopping.
- [ ] Keep `progress.md` aligned with the current topic and resume action so an interrupted discussion can be resumed without guessing.
- [ ] If a topic is unresolved, record it as unresolved and state what remains; do not imply a decision or silently drop it.
- [ ] If resuming a topic still marked active after an interruption, continue only from saved notes, close it as unresolved if it cannot be completed, and ask rather than reconstruct unsaved details.
- [ ] Add static contract coverage for the topic-boundary and checkpoint instructions.

## Constraints and dependencies

- Follow the full-workflow requirements-first sequence and existing checkpoint rules in `AGENTS.md`.
- Brainstorming remains part of the architecture stage and is not an extra approval gate.
- Preserve the existing stage and task approval gates.

## Assumptions and open questions

- Topic boundaries should follow a single coherent requirements question or issue; the agent must close and checkpoint it before moving to a different topic.
- If context is interrupted during an active topic, `progress.md` must identify that topic and its latest saved state; the record must not claim unsaved discussion was persisted.

## Confirmed decisions

- Use full workflow for this change.
- Communicate topic boundaries explicitly: the agent says when it begins discussing a topic and when it closes that topic.
- Use those boundaries as explicit persistence breakpoints instead of relying on the vague phrase "after each meaningful decision."
- Preserve the initial problem statement in the requirements record.
- If an active topic must be paused before resolution, close and checkpoint it as unresolved with the current facts, options, open question, and next step; resume from that checkpoint later.

## Resume checkpoint

- Pending question: none
- Next action: none; requirements discovery is complete and the change is closed. See `progress.md` for the final state.
