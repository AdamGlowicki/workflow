# Agent workflow architecture

This repository provides portable, human-approved workflow instructions, role descriptions, skills, templates, and static contract tests. It guides agents but does not automatically enforce their behavior.

## Full-workflow requirements discovery

For a new full-workflow change, the orchestrator creates `progress.md` and `requirements.md` before asking requirements questions. The requirements record separates the original user input, initial understanding, and initial assumptions/open points from confirmed requirements and decisions.

Requirements discovery is organized into coherent topics. At the start of a topic, the agent announces it and records the topic as `active` in `requirements.md` and the current topic in `progress.md`. At closure, the agent announces the end and updates the same topic checkpoint with its outcome, decisions, assumptions, open questions, and next action. Topics close as `resolved` only when blocking questions are settled; paused or incomplete topics close as `unresolved`. On resumption, `progress.md` directs the agent to the last saved checkpoint; unsaved discussion must not be reconstructed or claimed as persisted.

Brainstorming is part of the architecture stage, not a separate approval gate. Every full-workflow change then goes through grilling before technical design. Grilling has two self-reviews and a separate user decision; approval of that gate does not approve the subsequent architecture stage. Each implementation task is one independently measurable milestone outcome with 1–3 related technical steps and may contain multiple separately evidenced TDD cases. Task acceptance does not create a Git prompt: staging, commit, and push occur only on an explicit owner request for the exact operation and scope. The separate implementation-stage gate remains after the final task.

## Grilling and recovery

The architect role uses `skills/grilling/SKILL.md` to challenge requirements and records the subject, eight category checkpoints, questions and answers, decisions, evidence, and open issues in the change's `grilling.md`. Applicable categories require a concrete question or scenario, a counterexample or edge case, and its result; non-applicable categories require a reason. The eight categories are goal and scope, assumptions, user scenarios, data and boundaries, errors and interruptions, security and permissions, integrations and dependencies, and acceptance criteria.

The workflow instructs the agent to checkpoint before every question, after every answer, on category changes and before pauses, with `progress.md` holding the current resume point. Issues that change scope, behavior, permissions or verification block design until resolved; other open questions require an owner, decision deadline and next action. These are instructions backed by static contracts, not proof of live compliance.

## Source documents and validation

- `AGENTS.md` is the stable entry point for mode selection, catalog rules and references to the authoritative full-workflow procedures.
- `instructions/full-workflow.md` contains full-workflow role routing, stages, handoffs and recovery; `instructions/workflow-gates.md` contains task and stage gates and is read before the relevant gate. Missing required instructions must be reported rather than inferred.
- `skills/brainstorming/SKILL.md` and `skills/grilling/SKILL.md` describe requirements discovery and grilling.
- `templates/requirements.md`, `templates/grilling.md`, and `templates/progress.md` define the persisted checkpoint fields.
- `agents/orchestrator.md` describes orchestration responsibilities.
- `tests/test_workflow.py` checks selected cross-file contracts; it does not simulate or guarantee live agent behavior.

Change records under `docs/features/agent-workflow/changes/` preserve the policy and decisions in effect at the time. They are historical evidence, not current workflow instructions; current behavior is defined by the active instructions and skills above.

Topic checkpointing depends on the agent writing Markdown records at the instructed boundaries. If writing fails or an interruption occurs before a checkpoint, the latest saved state may be incomplete; the agent must report uncertainty and ask rather than infer.

## Role routing and handoff recovery

The work-to-role table in `instructions/full-workflow.md` identifies the portable role instructions for each work type. These role files do not register or invoke platform agents by themselves; when separate delegation is unavailable, the orchestrator performs the work and records that fallback truthfully.

Each change's `progress.md` holds one current handoff checkpoint: `pending` before dispatch, `returned` after work comes back, and `reconciled` only after the orchestrator checks actual changes and records evidence, limitations, blockers, and pending decisions. `none` means there is no active handoff. This checkpoint is durable Markdown state per change, not automatic memory of a conversation thread or a history of every handoff. Contract tests check that instructions and templates describe the expected process, not enforcement. A synthetic agent trace can provide limited scenario evidence; a user-run fresh-conversation test is needed to assess behavior in its actual client and project context.

## Project feature catalog

`AGENTS.md` instructs agents to reuse an existing project feature catalog or, when appropriate, use `docs/features/README.md` and `templates/feature-catalog.md`. Entries describe user-facing features and significant technical capabilities, with documentation links or missing-documentation and uncertainty markers. Before feature changes in light or full mode, agents search selectively using names, capabilities, synonyms and existing project partitions, then consult relevant entries and available code and documentation. Missing, stale, ambiguous, incomplete or truncated results require broader investigation or clarification; missing or incomplete coverage is not evidence that a feature does not exist.

At the first light/full task without a recorded initialization decision, the instructions require an offer to analyze project code and documentation, with explicit approval before starting. The separate project state, defaulting to `docs/features/.feature-catalog-state.md` using `templates/feature-catalog-state.md`, records refusal or resumable analysis progress and coverage. Refusal is not automatically re-proposed, partial analysis remains visibly incomplete, and failures to persist state must be reported. Test mode does not propose initialization or write its state; modifying an existing catalog in test mode requires a separate, specific user instruction.

For light/full changes, the instructions require catalog updates after verification, preserve existing history for confirmed removals, and mark unverified changes without presenting proposed behavior as confirmed. An existing entry keeps its last confirmed description while an unverified change is marked; a new entry in an existing catalog is provisional until verified. If no catalog exists after refusal, a partial catalog requires separate permission.

These are statically checked instructions and templates, not automated enforcement. The earlier feature-catalog change's production-project test was deferred by the user. For the later token-efficiency change, a separate read-only agent produced traces for synthetic catalog and pending-approval scenarios; this was not a production-project test or proof of token savings.

## Independent review mode and fresh-review handoff

The implementation adds a standalone REVIEW entry and a D1 whole-change-review handoff to the existing FULL lifecycle. Standalone REVIEW is documented as read-only and conversation-reporting; FULL reconciliation remains the main agent's responsibility. Static contract tests cover candidate kinds, evidence, D1 packet/choice/handoff, four-mode routing and permission scan coverage.

The architecture remains Markdown-driven and no runtime dependency or automatic enforcement is claimed. Live agent observations and independently approved provenance are not yet available; findings and pilot evidence remain UNVERIFIED until observed with adequate external evidence.
