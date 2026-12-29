---
name: systematic-debugging
description: Find the root cause of a defect using reproducible evidence before changing code.
---

# Debug systematically

1. Capture the expected and actual behavior, environment, exact task/draft/case, command, output, exit status and tested state. Inspect changes before any command and preserve the original evidence.
2. On any unexpected failure, stop deliverable edits and advancement. Use only authorized read-only observations until the failure is classified. Do not retry, change tests, update snapshots, roll back, or delegate a fix to make the failure disappear.
3. Distinguish confirmed facts from hypotheses and classify the issue under `Failure and repair decisions` in `instructions/full-workflow.md`. If the cause is unknown, request one scoped diagnostic; diagnostic permission never authorizes a repair. A separate issue needs evidence that it predates and is unaffected by the change and blocks no required result.
4. Once a defect is supported, prepare the required failure report and proposed minimal repair. Verify current `FIX-01` owner authority, but remember that approving an operating rule does not authorize this concrete fix. Wait for the separate explicit repair decision before editing.
5. Make only the approved repair once. After interruption, inspect actual effects; continue only verified unfinished steps of that attempt and never replay an applied or uncertain edit. A failed attempt requires a fresh report and decision.
6. Rerun the original failure, dependent and due mandatory checks, then repeat both self-reviews. Report evidence and remaining uncertainty; do not claim a root cause or successful verification that the evidence does not establish.
