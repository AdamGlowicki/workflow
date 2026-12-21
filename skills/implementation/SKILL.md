---
name: implementation
description: Implement approved tasks incrementally with evidence, progress tracking, and regression safeguards.
---

# Implement the plan

1. At the start of implementation create `implementation.md` from `templates/implementation.md`, or resume the existing record. Read progress, relevant parts of the approved design and plan, feature architecture when needed, and relevant code and tests. Reuse existing mechanisms and follow project conventions.
2. Before each task, inspect the relevant project state and confirm its dependencies are satisfied. Select the next ready task and mark it `in progress` in `implementation.md`; update the resume point in `progress.md`. Follow the approved plan and avoid unrelated changes. Where feasible, first add a test demonstrating a missing behavior or defect and confirm it fails for the intended reason.
3. Implement the task in small steps, including relevant error handling, edge cases, and directly related documentation. Do not conceal failures.
   Maintain the project feature catalog as directed by `AGENTS.md`: reflect confirmed behavior after verification, visibly mark unverified changes in an existing catalog and preserve existing history. Do not create a catalog without separate permission after an initial refusal.
4. Run relevant task checks and broader checks appropriate to the risk. Update `implementation.md` throughout the work, including task IDs, actual changes, commands or other checks, results, limitations, decisions, deviations, remaining work, and status. After each task perform the implementation task gate in `instructions/workflow-gates.md`: two self-reviews, recorded results, a summary, and an explicit user decision before another task. After approval ask separately whether to commit, and wait for the answer. Checkpoint the pending task ID and question in `progress.md`. Mark a task complete only after required checks, both reviews, and the user's approval; a failed or unavailable required check is not verification.
5. If requirements, an approved design, or the plan must materially change, stop forward work and follow the return-to-stage procedure in `instructions/full-workflow.md` rather than silently changing it. Record partial implementation and divergence from the last verified architecture.
6. After all tasks have passed their task gates, apply the separate implementation stage gate and wait for approval before `review`. Update the feature architecture after verification as described in `instructions/full-workflow.md`.

Preserve unrelated user changes. Stop and explain if a conflict prevents safe progress.
