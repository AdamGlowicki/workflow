---
name: planning
description: Create an atomic implementation plan with dependencies and concrete verification for each task.
---

# Plan the change

1. Create `plan.md` from `templates/plan.md` at the start of planning. Base it on the approved design, requirements, current feature architecture, and relevant project code. Compare the current state with the design to identify the work; link the relevant documents.
2. Split the work into milestone tasks with one independently measurable outcome each. Each task has one outcome and 1–3 related technical steps; it may contain multiple separately identified test cases (`TC`), each with its own evidence. A task without an independently measurable outcome is not ready for approval. If the owner could accept one result and reject another, make them separate tasks. Assign stable IDs such as `T1` and `T2`. Map each acceptance criterion and its source decision to the task or tasks that implement it and to a verification method.
3. For each task specify its inputs, linked requirement and acceptance-criterion IDs, approved source decision IDs, authorized observable effects, exclusions and invariants, files, actual prerequisites, 1–3 concrete technical steps, and evidence. Describe each test case with preconditions, action, observable expected result, independent expected-result source, and prohibited effects where relevant.
4. State when each result becomes due: during a case, at task completion, at integration, or at feature verification. Keep future evidence `PLANNED` until it is due and actually observed; missing task evidence blocks task completion, while legitimately later integration evidence remains pending.
5. Order tasks by their actual dependencies. Record risks, unresolved decisions, and actions needing authorization. Check the plan for coverage and verify that proposed commands and tools are appropriate and available without executing destructive operations. Record unavailable tools or unverified commands rather than assuming they work; do not require commits.
6. Update `plan.md` incrementally as tasks, dependencies, verification, decisions, and questions emerge. Checkpoint pending questions and the next action before asking or stopping, and update the concise resume point in `progress.md`. Track task details and status in `implementation.md` when implementation starts.
7. Apply the stage gate in `instructions/workflow-gates.md`; begin implementation only after approval. If the user requested only a plan, stop at the plan.
