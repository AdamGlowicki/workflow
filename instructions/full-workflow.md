# Full workflow procedures

These procedures are part of the workflow instructions referenced by `AGENTS.md`. Read `instructions/workflow-gates.md` before the relevant implementation task or stage gate. Resolve instruction paths relative to the workflow directory, and project paths relative to the project root.

## Roles and handoffs

The entry agent acts as orchestrator: read `agents/orchestrator.md` for coordination after choosing full workflow or test mode. Roles define responsibility and scope; skills define how to do the work. Use the role appropriate to the current work, not all role files at once:

| Work | Role definition |
| --- | --- |
| Requirements discovery and architecture | `agents/architect.md` |
| Grilling | `agents/architect.md` |
| Planning | `agents/planner.md` |
| Implementation and its two task self-reviews | `agents/implementer.md` |
| Whole-change and stage-gate reviews | `agents/reviewer.md` |
| Final verification | `agents/verifier.md` |
| Test mode | `agents/qa.md` |

These are portable role instructions, not automatically registered tool-specific agents. When the environment supports and permits delegation, the orchestrator may start a separate agent for the bounded role; it must give that agent this file, the selected role, required skill paths, relevant context, constraints, and output location. Otherwise the entry agent performs the role itself and states that it did so. Follow environment delegation and user-approval rules; do not claim independent agents or reviews when they were not used. Task-gate reviews remain self-reviews by the implementer of that task; delegation to a different reviewer does not replace them.

Before handing off full-workflow work, initialize `progress.md` and the document for the current activity from its template if this is the start of that activity. For new architecture-stage requirements discovery, initialize `progress.md` and `requirements.md`; do not initialize `design.md` until requirements discovery is complete. For later stages, create their stage document only after the preceding stage gate is approved. Checkpoint the records and never overwrite existing ones. Before dispatch, set the Current handoff state in `progress.md` to `pending` and fill the target role/execution mode, change and task IDs, mode, stage/activity, current status and pending gate, context paths and confirmed decisions, bounded objective and allowed changes, and expected output; pass the same context packet to the receiving role. On return, mark the handoff `returned`, inspect actual workspace changes and checks, persist the returned evidence, limitations, blockers, and pending user decision in the appropriate stage record and `progress.md`, and only then mark it `reconciled`. Do not continue while a handoff is pending or unreconciled. For same-agent fallback, state that no separate agent ran and reconcile only after recording the work and evidence. The receiving role reads only the needed role, skill, and project context, preserves checkpoints, and returns changes, evidence, limitations, blockers, and any pending user decision. If it cannot communicate with the user directly, it checkpoints the question and returns it to the orchestrator, which asks the user and supplies the response on resumption. Test mode uses the QA plan and scope in the conversation instead of creating progress files. Use one writer for shared documents at a time; the orchestrator reconciles results with actual artifacts before acting. A handoff or agent completion never authorizes a gate, commit, or push.

For a **new full-workflow change**, the orchestrator must begin with requirements discovery: initialize `progress.md` and `requirements.md`, read `skills/brainstorming/SKILL.md`, and record the original user input, initial understanding, initial assumptions/open points, confirmed goal, scope, acceptance criteria, constraints, and blocking questions before asking the first requirements question. Organize discovery into coherent topics. Announce the start of each topic and record it as active in the requirements checkpoint and `progress.md`; announce its closure and persist the outcome, decisions, assumptions, open questions, and next action before opening another topic or stopping. Close a paused topic as unresolved. On resumption, use only saved notes for an active topic; if context is uncertain, ask rather than reconstruct it. If checkpoint writing fails, report the failure and do not claim it was saved. Do not propose technical solutions or create `design.md` until requirements discovery is complete; if a blocking requirement remains, stay in that activity and ask. Before any resumption or handoff, read `progress.md` and confirm the current activity and any required prior gate decision. Do not create or work from a downstream-stage artifact while the preceding stage gate is pending; only after explicit approval may the orchestrator advance `progress.md` and begin that stage. If the record does not establish approval, stop and ask rather than infer it.

For every full-workflow change, follow requirements discovery → grilling → design within the architecture stage. Start `grilling.md` from `templates/grilling.md`, describe the subject, and follow `skills/grilling/SKILL.md`. Before creating `design.md` or proposing a technical solution, complete the category coverage, resolve blockers, perform two self-reviews and obtain explicit approval at the separate grilling gate. A grilling approval is not architecture-stage approval or authorization to commit. Do not infer completion or approval from a role's return.

## Routing and stages

After the user chooses full workflow, use the current change's `progress.md` to identify its stage and status; for a new change, initialize it as described under **State, resumption, and returning to a stage**. Then read only the skills required for the current work in the table below. Skill discovery is not guaranteed: explicitly open the indicated file if it is not already loaded. Do not load all skills, templates, or feature documents in advance. Read relevant project instructions, source, tests, and artifact sections as needed to perform the work and both reviews correctly. When waiting for a gate decision or reporting a completed change, no stage skill is needed unless further work or re-review is required.

| Work | Skill to read | When |
| --- | --- | --- |
| Requirements discovery | `skills/brainstorming/SKILL.md` | During the architecture stage, before design |
| Grilling | `skills/grilling/SKILL.md` | After requirements discovery and before design, for every full-workflow change |
| Architecture | `skills/architecture/SKILL.md` | When designing or revising the architecture |
| Threat modeling | `skills/threat-modeling/SKILL.md` | When a change affects material security risks |
| Planning | `skills/planning/SKILL.md` | When preparing or revising the plan |
| Migration and rollout planning | `skills/migration-rollout-planning/SKILL.md` | When data, interfaces, configuration, or rollout compatibility changes |
| Implementation | `skills/implementation/SKILL.md` | When implementing approved tasks |
| Test-driven development | `skills/test-driven-development/SKILL.md` | For behavior changes where a focused test can express the expected result |
| Systematic debugging | `skills/systematic-debugging/SKILL.md` | For bug fixes and unexpected behavior |
| Whole-change review | `skills/code-review/SKILL.md` | During the review stage |
| Security review | `skills/security-review/SKILL.md` | When reviewing security-sensitive changes |
| Verification | `skills/verification/SKILL.md` | During final verification |
| Accessibility and compatibility checks | `skills/accessibility-compatibility-checks/SKILL.md` | When applicable to the changed behavior |
| Exploratory testing | `skills/exploratory-testing/SKILL.md` | When preparing or executing approved exploratory QA |
| Agent coordination | `skills/agent-coordination/SKILL.md` | When coordinating delegated work |
| Implementation task gate | `skills/code-review/SKILL.md` | Before the two self-reviews after each completed implementation task |
| Stage gate | `skills/code-review/SKILL.md` | Before the two reviews after each stage, including review and verification |

Within the same working context, reuse an already loaded skill; re-read it if its contents changed or are no longer available. A new stage or a return to a previous stage requires its relevant skill, not the skills of every prior stage. Load only the template needed for the document being created: `templates/progress.md`, `templates/requirements.md`, `templates/grilling.md`, `templates/architecture.md` for the design or feature architecture, `templates/plan.md`, `templates/implementation.md`, `templates/review.md`, or `templates/verification.md`.

The stages run in order: `architecture`, `planning`, `implementation`, `review`, and `verification`. Apply the task gate after each implementation task and the stage gate after each stage. If the user requests analysis, a plan, or a review only, do not implement. Respect the user's chosen scope and artifact locations.

## Feature documentation

Use the location requested by the user or established by the project. Otherwise use:

```text
docs/features/<feature>/
├── architecture.md              # current implemented feature
└── changes/<change>/
    ├── requirements.md          # brainstorming and agreed requirements
    ├── grilling.md              # examined assumptions, scenarios, decisions and grilling gate
    ├── design.md                # proposed change and architecture gate
    ├── plan.md                  # atomic implementation plan
    ├── implementation.md        # actual work and task evidence
    ├── review.md                # whole-change review
    ├── verification.md          # final checks and acceptance evidence
    └── progress.md              # resume point and document links
```

Choose short, unambiguous feature and change names. Search for existing documentation first; ask if multiple features plausibly match and the choice is unclear. Each change has its own directory and `progress.md`; do not overwrite previous change records. For changes spanning multiple features, identify the primary feature and link the others.

Create `progress.md` and `requirements.md` at the start of brainstorming; create `grilling.md` at the start of grilling and each remaining change document from its corresponding template at the start of its stage or, for `design.md`, at the start of design after the grilling gate. This applies to small changes too: keep their documents concise instead of merging or omitting them. Brainstorming and grilling are part of the `architecture` stage; brainstorming has no separate gate, while grilling has its own gate. Use the `progress.md` activity field to distinguish requirements discovery, grilling and design.

`architecture.md` describes the last verified implemented feature; `requirements.md` records confirmed requirements, assumptions, and questions for this change; `design.md` records the proposed design and its differences from the existing feature; `plan.md` maps that gap to tasks; `implementation.md` records actual work and deviations; `review.md` records the whole-change review; and `verification.md` records final evidence. Do not present proposals as implemented. During planning compare requirements, the current architecture and relevant code with the design. During implementation compare actual work with the plan. Update feature `architecture.md` only after verification confirms the implemented state.

### Incremental checkpoints

Update the current document throughout the work, not only at stage completion. Record confirmed decisions and their rationale separately from assumptions, options, unresolved questions, evidence, and next actions; summarize relevant conversation, not a transcript. After each meaningful user decision or discovery, persist it before asking the next question or continuing work. Before asking a question, record its exact wording and that it is awaiting an answer; after the answer, record the decision and clear or update the pending question. Before stopping or moving on, update the current document and the concise resume point in `progress.md`. If a write fails, report the failure and do not claim the checkpoint was saved.

Each stage document owns its detailed findings, decisions, evidence and gate-review history; `progress.md` contains the current stage, activity, status, pending question, next action, brief gate summary and links, not a duplicate transcript. During implementation, `implementation.md` additionally tracks every task's status, evidence, remaining work, and task-gate rounds. Keep completed stage records and previous review rounds. If the checkpoint and stage document disagree, inspect the available evidence and conversation; ask if their current state cannot be established. If an approved requirement, design, or plan must change later, follow the return-to-stage procedure and preserve prior decisions and their supersession. Do not overwrite another stage's record as a shortcut.

Keep feature documentation outside the ignored workflow `workspace/` and respect the project's version-control conventions. Do not change ignore rules or commit without authorization. Record relevant decisions, evidence, and blockers, but never secrets or other confidential data.

## State, resumption, and returning to a stage

After the user chooses full workflow and before brainstorming, create `progress.md` from `templates/progress.md` with stage `architecture`, activity `requirements discovery`, status `in progress`, and the intended artifact paths; create `requirements.md` from `templates/requirements.md` before the first requirements question. In `requirements.md`, preserve the initial user input, initial understanding, and assumptions/open points separately from confirmed requirements. During discovery announce each coherent topic's start, record it as active in `requirements.md` and `progress.md`, then announce closure and checkpoint its outcome, confirmed decisions, assumptions, open questions, and next action before moving to another topic or stopping. A topic paused before resolution is closed as unresolved. On resumption, read `progress.md` first and continue only from saved notes; ask rather than infer missing context. If checkpoint writing fails, report the failure and stop. Keep the activity at `requirements discovery` until the problem, desired outcome, scope, and acceptance criteria are understood and blocking questions are resolved or recorded as blockers. Then change the activity to `grilling`, create `grilling.md`, and complete the separate grilling gate before changing the activity to `design` or creating `design.md`. Stages are `architecture`, `planning`, `implementation`, `review`, `verification`, and `completed`. Status is independent: `in progress`, `awaiting decision`, `blocked`, or `completed`. Only advance after approval at the gate; do not create or start work on the next stage's artifact before that approval.

On resumption, identify the change and read `progress.md` first, then the current activity's document and skill, plus only the relevant portions of other documents, feature architecture, code, and checks needed to verify the recorded state and continue safely. For `architecture`, use `requirements.md` during requirements discovery and `design.md` during design; consult requirements during design. The recorded stage is not proof of completion. If multiple changes could be intended, ask which to resume. Check available conversation for a more recent answer than the checkpoint; if a decision, pending question, or next action cannot be established, ask again rather than guess. If status is `awaiting decision`, inspect the gate record and relevant reviewed artifacts for material changes, summarize the pending gate, and wait for its decision; never infer approval from silence. If a reviewed artifact changed materially since review, read the review skill, repeat both reviews and request a new decision. Merely recording review results, status, or a decision in `progress.md` does not invalidate reviews; likewise, administrative checkpoint and gate-history updates in stage documents do not invalidate reviews. Changes to substantive design, requirements, plan, code, or other reviewed content do.

During grilling, read `grilling.md` after `progress.md` and recover the current category, exact pending question, blockers and gate decision. Before design, verify the recorded grilling reviews and explicit user decision; never infer grilling approval. If changed reviewed content invalidates the reviews, repeat both and request a new decision. For an existing change already past grilling under older instructions, preserve its actual history; do not invent retroactive grilling or approval, and ask the user how to proceed if the required action is unclear.

For an implementation task gate, recover the task ID, task status, check evidence, review rounds, pending question, and decision from `implementation.md` and `progress.md`. A task awaiting decision is not approved: wait for explicit task-gate approval, not merely a mode choice or earlier plan approval. If the task's reviewed content changed, re-run affected checks, repeat both self-reviews, and request a new decision. If a task was approved but its separate commit decision is pending or unclear, ask before proceeding; never infer commit authorization. If the gate type or decision is unclear, ask the user rather than start another task. A separate stage gate follows approval of the final task and its commit decision.

For an older change without separate stage documents, preserve the original record and decision history. Create missing documents for work already started from the current templates and transfer or link existing information without inventing evidence or approval; identify gaps explicitly. Link the documents from `progress.md`, create later-stage documents when their work begins, and ask if the current activity or pending decision remains unclear.

When blocked, retain the stage, set status to `blocked`, and record the reason and condition for resumption. Reconcile stale progress with the project state before continuing; do not overwrite unrelated work.

If work reveals that an approved design or plan must materially change, stop forward work, explain the impact, and ask the user before revising it. On approval to revise, record the reason and return to the earliest affected stage (`architecture` for design or requirements changes, `planning` for plan-only changes). Set that stage to `in progress`, mark affected later-stage approvals and task evidence as needing revalidation, and retain prior decisions and results as history. Revise the affected artifacts, repeat the stage gate, and obtain fresh approval for each subsequently revisited stage. Do not carry on implementing against an invalidated plan. If the user declines, record the blocker rather than silently changing scope.

During partial implementation or interruption, record what is actually implemented, what remains, and any known divergence from `architecture.md` in `implementation.md`, with a brief pointer in `progress.md`. The architecture is a last verified snapshot until final verification updates it; it may temporarily lag behind code. Do not mark the change completed if required checks or approval are missing.

After verification confirms the implemented state, update `architecture.md`; after the verification gate and explicit approval to finish, set stage and status to `completed`. Each subsequent change starts a new record at `architecture`.
