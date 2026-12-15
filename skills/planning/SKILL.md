---
name: planning
description: Create an atomic implementation plan with dependencies and concrete verification for each task.
---

# Plan the change

1. Base the plan on the approved design, requirements, current feature architecture, and project state. Link relevant documents or refer to the short design in `progress.md`.
2. Split the work into atomic tasks with one independently verifiable outcome each. Assign stable IDs such as `T1` and `T2`. Map each acceptance criterion to the task or tasks that implement it and to a verification method.
3. For each task specify its inputs, expected outcome and files, actual prerequisites, concrete steps, and a check with the expected result. Include tests before behavioral changes where feasible, edge cases, regressions, integration, documentation, and migrations when applicable.
4. Order tasks by their actual dependencies. Record risks, unresolved decisions, and actions needing authorization. Check the plan for coverage and verify that proposed commands and tools are appropriate and available without executing destructive operations. Record unavailable tools or unverified commands rather than assuming they work; do not require commits.
5. Write `plan.md` from `templates/plan.md` for a substantial or multi-step change; for a small change, keep a short plan in `progress.md`. Record task IDs and initial status in `progress.md`.
6. Apply the stage gate in `AGENTS.md`; begin implementation only after approval. If the user requested only a plan, stop at the plan.
