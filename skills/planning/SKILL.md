---
name: planning
description: Create an atomic implementation plan with dependencies and concrete verification for each task.
---

# Plan the change

1. Create `plan.md` from `templates/plan.md` at the start of planning. Base it on the approved design, requirements, current feature architecture, and relevant project code. Compare the current state with the design to identify the work; link the relevant documents.
2. Split the work into atomic tasks with one independently verifiable outcome each. Assign stable IDs such as `T1` and `T2`. Map each acceptance criterion to the task or tasks that implement it and to a verification method.
3. For each task specify its inputs, expected outcome and files, actual prerequisites, concrete steps, and a check with the expected result. Include tests before behavioral changes where feasible, edge cases, regressions, integration, documentation, and migrations when applicable.
4. Order tasks by their actual dependencies. Record risks, unresolved decisions, and actions needing authorization. Check the plan for coverage and verify that proposed commands and tools are appropriate and available without executing destructive operations. Record unavailable tools or unverified commands rather than assuming they work; do not require commits.
5. Update `plan.md` incrementally as tasks, dependencies, verification, decisions, and questions emerge. Checkpoint pending questions and the next action before asking or stopping, and update the concise resume point in `progress.md`. Track task details and status in `implementation.md` when implementation starts.
6. Apply the stage gate in `instructions/workflow-gates.md`; begin implementation only after approval. If the user requested only a plan, stop at the plan.
