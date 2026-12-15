---
name: implementation
description: Implement approved tasks incrementally with evidence, progress tracking, and regression safeguards.
---

# Implement the plan

1. Read the change's progress, relevant parts of the approved design and plan, feature architecture when needed, and relevant code and tests. Load further context when necessary to implement or verify safely. Reuse existing mechanisms and follow project conventions.
2. Before each task, inspect the relevant project state and confirm its dependencies are satisfied. Select the next ready task and mark it `in progress` in `progress.md`. Follow the approved plan and avoid unrelated changes. Where feasible, first add a test demonstrating a missing behavior or defect and confirm it fails for the intended reason.
3. Implement the task in small steps, including relevant error handling, edge cases, and directly related documentation. Do not conceal failures.
4. Run relevant task checks and broader checks appropriate to the risk. After each task record its ID, commands or other checks, results, limitations, and status. Mark it complete only when its outcome is verified; a failed or unavailable required check is not verification. Record the blocker and do not mark the task complete until it is resolved.
5. If requirements, an approved design, or the plan must materially change, stop forward work and follow the return-to-stage procedure in `AGENTS.md` rather than silently changing it. Record partial implementation and divergence from the last verified architecture.
6. After all tasks are complete, apply the stage gate and wait for approval before `review`. Update the feature architecture after verification as described in `AGENTS.md`.

Preserve unrelated user changes. Stop and explain if a conflict prevents safe progress.
