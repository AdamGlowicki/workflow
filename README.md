# Agent workflow

A reusable, human-approved workflow for feature design, atomic planning, implementation, review, and verification. The instructions are in English; agents should communicate in the user's language. This is a set of instructions, not an automated enforcement system.

## Install in a project

Copy this repository's files into `my-agent-workflow/` in your project, excluding its `.git` directory and local `workspace/`. For example, from the project root, after cloning this repository elsewhere:

```bash
mkdir -p my-agent-workflow
rsync -a --exclude='.git' --exclude='workspace' /path/to/workflow/ my-agent-workflow/
```

Replace `/path/to/workflow/` with your clone's path. Review the copied files before adding them to your project's version control. The local `workspace/` is optional and ignored by the workflow's `.gitignore`.

Add a reference to this workflow in the project's existing agent instructions, or create a root `AGENTS.md` if your agent supports it. Do not overwrite existing instructions. The workflow's `AGENTS.md` is the source of truth for mode selection, resumption, and all other workflow behavior; do not duplicate those rules in the project's instructions:

```text
Before each new task, read my-agent-workflow/AGENTS.md and follow its
mode-selection and workflow instructions. On resumption, follow its
context-recovery instructions.
```

Agent products differ in how they discover instructions and skills. Confirm your agent can read the referenced files; a nested `AGENTS.md` or `skills/` directory alone may not be discovered automatically.

## Use

For each new task, the agent asks you to choose light mode, full workflow, or test mode. Light mode skips workflow skills, feature records, and stage gates, while preserving normal project and safety instructions. If the chosen mode is no longer clear from the conversation, the agent asks again. A template or progress record is not proof of your choice; after full workflow is chosen, the progress record is used to recover the stage and status.

In full workflow the agent identifies or creates the feature's documentation under `docs/features/` unless the project specifies another location. A change has its own progress record, design, and atomic plan; small changes can keep the design and plan in the progress record. Choosing a mode does not approve a pending stage gate.

The routing table in `AGENTS.md` directs the agent to the skill for its current work and to `code-review` for each stage gate; it does not need to load all skills upfront. After each stage the agent performs two reviews, summarizes the results, and waits for your decision to fix or proceed. It records the current stage, reviews, decisions, and task evidence in `progress.md`. When resuming, point it to the feature or change; it reads that record first and checks the relevant project state before continuing. Actual context usage depends on the agent and its environment.

In test mode the agent uses `skills/qa-testing/SKILL.md`, asks for the task if needed and always asks for the base branch. It assesses branch changes against requirements, proposes a QA plan, and waits for approval before running tests. Approved safe local checks can then run; risky or uncertain operations require separate permission. The report is delivered in the conversation unless you request a file. QA does not modify project code without a separate, specific instruction.

## Update

Update the separate clone with `git pull`, inspect its changes, then copy the desired updated files into each project and review the resulting project diff. Preserve any project-specific customizations and feature documentation. Before resuming a record created with the earlier Polish workflow, map its stage values: `architektura` → `architecture`, `planowanie` → `planning`, `implementacja` → `implementation`, `przegląd` → `review`, `weryfikacja` → `verification`, `zakończono` → `completed`. Map status values: `w toku` → `in progress`, `oczekuje na decyzję` → `awaiting decision`, `zablokowane` → `blocked`, `ukończone` → `completed`. Reconcile tasks, review evidence, and actual project state with the new instructions; preserve decision history and never infer approval from an old record.

Cloning this repository directly inside another repository creates a nested Git repository: the outer repository does not automatically track its contents as ordinary files. Copying without `.git`, as above, makes the workflow files ordinary project files. A Git submodule is a separate alternative and requires explicit submodule management.

## Check the workflow

Run `python3 tests/test_workflow.py` from this directory. The checks cover repository structure and key cross-file workflow contracts; they do not prove an agent will obey the instructions.
