# Change plan: agent workflow / grilling skill

## Goal and references

Add mandatory, checkpointed grilling before design without bypassing the existing architecture, implementation, review and verification gates.

- Requirements: `docs/features/agent-workflow/changes/grilling-skill/requirements.md`
- Approved design: `docs/features/agent-workflow/changes/grilling-skill/design.md`
- Current feature architecture: `docs/features/agent-workflow/architecture.md`
- Existing workflow contracts and static tests: `AGENTS.md` and `tests/test_workflow.py`

## Tasks

### T1. Integrate recoverable grilling into full workflow

- Outcome: A single complete, testable full-workflow contract for grilling, including its skill, record, recovery, decision gate and documentation. These pieces are inseparable for the behavior to be usable without contradictory instructions.
- Inputs: Approved requirements and design; existing brainstorming, architecture, orchestrator, architect, progress and review contracts.
- Files:
  - `skills/grilling/SKILL.md`, `templates/grilling.md`, `templates/progress.md`
  - `AGENTS.md`, `agents/architect.md`, `agents/orchestrator.md`
  - `skills/brainstorming/SKILL.md`, `skills/architecture/SKILL.md`, `skills/code-review/SKILL.md` as needed for consistent handoff and review
  - `tests/test_workflow.py`, `README.md`, `docs/features/agent-workflow/workflow-cycle.md`
  - `docs/features/agent-workflow/architecture.md` only after verification confirms the implemented state
- Dependencies: none.
- Steps:
  1. Add focused tests for the skill and template, all eight categories and concrete evidence requirements, checkpoint cadence, blocker handling, two self-reviews and separate decision, ordering before design, role routing, and resuming a pending question or gate. Check that the new contracts fail before implementation. Update existing assertions that explicitly describe the old brainstorming-to-design sequence without weakening unrelated gates.
  2. Add the skill and record template; define the category inventory and per-category evidence, statuses, exact pending question, history, owner/deadline and next action for open issues. Make the minimum a floor, not a substitute for additional relevant cases.
  3. Wire mandatory grilling into full-workflow routing, the architect and orchestrator, brainstorming-to-design transition, progress template, approvals, recovery and existing-record compatibility. Require the agreed blocker rule and prevent inferred approval or fabricated evidence.
  4. Update README and the workflow diagram to show the separate grilling gate and persisted records. Preserve light and test mode behavior, all existing task and stage gates, and separate commit authorization.
  5. Run checks, inspect cross-file consistency, record actual evidence in `implementation.md`, conduct two task self-reviews, and stop at the T1 decision. Update feature `architecture.md` only after final verification, not during the task.
- Verification:
  - Run `python3 tests/test_workflow.py` and require the complete suite to pass, including focused regression contracts.
  - Run `git diff --check` after staging or otherwise explicitly checking any new files; check the diagram and cross-file paths/order.
  - Inspect the exact template fields and instructions for all eight categories, minimum concrete analysis, question/answer checkpointing, blockers, fixes/re-review, resumption and no fabricated approvals. Static checks do not prove live agent compliance.

## Risks and decisions

- Existing changes may be in flight under older instructions. Preserve evidence and gate history; never infer or manufacture earlier grilling or approval, and ask if the required action is unclear.
- A mandatory category pass costs time. Each category must be addressed or have a specific non-applicability reason; depth beyond the minimum is adapted to the change.
- A user may not know an owner or deadline for an open issue; ask rather than invent, and keep the grilling decision blocked until the required record is complete.
- This plan does not authorize implementation, a commit, or a push. Static contract tests cannot guarantee behavior in a real conversation.

## Completion criteria

- [ ] T1: mandatory grilling after brainstorming and before design, with separate self-reviews and user decision, is consistently routed and documented.
- [ ] T1: all eight categories and concrete minimum analysis are represented and checked.
- [ ] T1: `grilling.md` records agreed fields, checkpoint cadence and open issues; `progress.md` enables recovery without fabricated approvals.
- [ ] T1: identified scope, behavior, permissions or verification issues block design; deferred questions have an owner, deadline and next action.
- [ ] T1: prior gates, user decisions, light/test modes, and existing records are preserved; tests and review evidence are recorded.
- [ ] Verification: current architecture is updated only after implemented state is verified; runtime behavior remains explicitly unverified until observed.

## Resume checkpoint

- Pending question: none.
- Next action: implement T1 and stop at its separate task gate.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Alignment review: mapped approved requirements and design to the single complete contract, its files and checks; coverage includes all categories, evidence, checkpoint cadence, blocker rule and separate gate. No missing requirement found. Limitation: this reviews a plan, not implementation. | Feasibility and edge-case review: checked the existing workflow contracts, test entry point, old sequencing assertions, recovery, existing changes, separate approvals and delayed architecture update. No blocker found. Both reviews were performed by the same agent; live compliance requires separate evidence. | User approved T1 and the transition to implementation. No commit authorized. |
