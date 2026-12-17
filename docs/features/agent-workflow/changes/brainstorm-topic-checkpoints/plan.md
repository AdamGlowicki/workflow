# Change plan: agent workflow / brainstorm topic checkpoints

## Goal and references

Make long brainstorming sessions easier to follow and resume by preserving the initial request and assumptions, announcing topic boundaries, and persisting resolved or unresolved topic checkpoints.

- Requirements: `docs/features/agent-workflow/changes/brainstorm-topic-checkpoints/requirements.md`
- Approved design: `docs/features/agent-workflow/changes/brainstorm-topic-checkpoints/design.md`
- Current feature architecture: absent; relevant source of truth is `AGENTS.md`, the brainstorming skill, role instructions, templates, and contract tests.

## Tasks

### T1. Adding topic-scoped brainstorming checkpoints

- Outcome: Full-workflow instructions, record templates, README guidance, and static contract tests consistently define the initial-input record and explicit topic start/end/checkpoint behavior.
- Inputs: Approved requirements and design; existing `AGENTS.md`, `agents/orchestrator.md`, `skills/brainstorming/SKILL.md`, templates, README, and tests.
- Files:
  - `AGENTS.md`
  - `agents/orchestrator.md`
  - `skills/brainstorming/SKILL.md`
  - `templates/requirements.md`
  - `templates/progress.md`
  - `tests/test_workflow.py`
  - `README.md`
- Dependencies: none
- Steps:
  1. Add separate fields for the initial user input, initial understanding, and assumptions/open points to the requirements template.
  2. Add structured topic checkpoint fields to the requirements template and a current-topic field to the progress template.
  3. Require the agent to announce topic start and closure, checkpoint outcomes before changing topics or stopping, and close paused topics as unresolved. Preserve existing per-question checkpoints, mode-specific behavior, and approval gates.
  4. Define resumption from saved notes only; if an interrupted topic remains active, close it as unresolved when necessary and ask rather than invent unsaved context.
  5. Add contract assertions for the template fields and instructions; update README guidance to describe topic checkpoints and the remaining non-enforcement limitation.
- Verification: Run `python3 tests/test_workflow.py` from `my-agent-workflow/` (all tests pass); run `git diff --check`; inspect tracked and untracked Markdown for whitespace, cross-reference, and status consistency.

## Risks and decisions

- Contract tests verify documented rules, not live model compliance; a user-mediated fresh-conversation check is needed to validate runtime behavior.
- Keep topic checkpoints concise to avoid duplicating a conversation transcript.
- No commit or push is part of the task unless separately authorized after the task gate.

## Completion criteria

- [x] Initial user input, initial understanding, and assumptions are recordable before the first question (T1; inspect requirements template and contract test).
- [x] Topic start/end are explicit user-visible announcements and persistence boundaries in the documented workflow (T1; inspect skill, orchestrator contract, and tests; live behavior remains unverified).
- [x] Resolved, unresolved, active, interrupted, and resumed topic states are documented (T1; inspect templates, instructions, and tests).
- [x] Static contract suite and formatting/consistency checks pass (T1; run listed checks).
- [x] README accurately describes topic checkpoint behavior and runtime limitations (T1; inspect README).

## Resume checkpoint

- Pending question: none
- Next action: none; T1 was approved, implemented, reviewed, and verified at the static-contract level.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Requirements alignment: mapped each approved requirement and design criterion to T1 and an observable check. The single task is one cohesive, independently verifiable workflow-contract change; scope and no-commit authorization are explicit. No omissions found. Limitation: review checks plan quality, not implementation. | Feasibility/risk review: confirmed repository paths and test command exist, template/instruction/test/README changes fit one cohesive task, and the planned checks include untracked Markdown inspection beyond `git diff --check`. Static tests still cannot establish live compliance. No blocking issue found. | User approved T1 and transition to implementation; final verification and completion later approved with live compliance unverified. |
