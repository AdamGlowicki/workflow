# Agent workflow architecture

This repository provides portable, human-approved workflow instructions, role descriptions, skills, templates, and static contract tests. It guides agents but does not automatically enforce their behavior.

## Full-workflow requirements discovery

For a new full-workflow change, the orchestrator creates `progress.md` and `requirements.md` before asking requirements questions. The requirements record separates the original user input, initial understanding, and initial assumptions/open points from confirmed requirements and decisions.

Requirements discovery is organized into coherent topics. At the start of a topic, the agent announces it and records the topic as `active` in `requirements.md` and the current topic in `progress.md`. At closure, the agent announces the end and updates the same topic checkpoint with its outcome, decisions, assumptions, open questions, and next action. Topics close as `resolved` only when blocking questions are settled; paused or incomplete topics close as `unresolved`. On resumption, `progress.md` directs the agent to the last saved checkpoint; unsaved discussion must not be reconstructed or claimed as persisted.

Brainstorming is part of the architecture stage, not a separate approval gate. Every full-workflow change then goes through grilling before technical design. Grilling has two self-reviews and a separate user decision; approval of that gate does not approve the subsequent architecture stage. Existing stage gates, task gates, and separate commit authorization continue to apply.

## Grilling and recovery

The architect role uses `skills/grilling/SKILL.md` to challenge requirements and records the subject, eight category checkpoints, questions and answers, decisions, evidence, and open issues in the change's `grilling.md`. Applicable categories require a concrete question or scenario, a counterexample or edge case, and its result; non-applicable categories require a reason. The eight categories are goal and scope, assumptions, user scenarios, data and boundaries, errors and interruptions, security and permissions, integrations and dependencies, and acceptance criteria.

The workflow instructs the agent to checkpoint before every question, after every answer, on category changes and before pauses, with `progress.md` holding the current resume point. Issues that change scope, behavior, permissions or verification block design until resolved; other open questions require an owner, decision deadline and next action. These are instructions backed by static contracts, not proof of live compliance.

## Source documents and validation

- `AGENTS.md` is the source of truth for modes, stages, gates, and resumption.
- `skills/brainstorming/SKILL.md` and `skills/grilling/SKILL.md` describe requirements discovery and grilling.
- `templates/requirements.md`, `templates/grilling.md`, and `templates/progress.md` define the persisted checkpoint fields.
- `agents/orchestrator.md` describes orchestration responsibilities.
- `tests/test_workflow.py` checks selected cross-file contracts; it does not simulate or guarantee live agent behavior.

Topic checkpointing depends on the agent writing Markdown records at the instructed boundaries. If writing fails or an interruption occurs before a checkpoint, the latest saved state may be incomplete; the agent must report uncertainty and ask rather than infer.

## Role routing and handoff recovery

The work-to-role table in `AGENTS.md` identifies the portable role instructions for each work type. These role files do not register or invoke platform agents by themselves; when separate delegation is unavailable, the orchestrator performs the work and records that fallback truthfully.

Each change's `progress.md` holds one current handoff checkpoint: `pending` before dispatch, `returned` after work comes back, and `reconciled` only after the orchestrator checks actual changes and records evidence, limitations, blockers, and pending decisions. `none` means there is no active handoff. This checkpoint is durable Markdown state per change, not automatic memory of a conversation thread or a history of every handoff. Contract tests check that instructions and templates describe the expected process; only a user-run fresh-conversation test can provide evidence of live behavior.
