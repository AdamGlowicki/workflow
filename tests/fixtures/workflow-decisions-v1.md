# Approved workflow decisions v1

Source: owner approval in the conversation dated 2026-12-30. These decisions are
the current behavior contract for the FULL workflow. The v5 reference fixtures
remain immutable historical oracles; this file records only the approved v1
rules that supersede conflicting v5 expectations.

| Decision | Approved behavior |
|---|---|
| FULL-01 v1 | One milestone task `T` has one independently measurable outcome and 1–3 related technical steps. It may contain multiple separately evidenced `TC` cases, each with its own atomic `RED → GREEN → REFACTOR → VERIFY` cycle. The owner approves the task draft before edits and accepts one report for the completed task after required checks and both self-reviews. |
| RED-01 v1 | For each approved case with a valid expected `RED`, the agent may make exactly one minimal initial `GREEN` attempt without a further per-case question. A failed or uncertain attempt blocks further edits and advancement; that attempt cannot be retried or used to authorize a repair. |
| GIT-01 v1 | After task acceptance, do not prompt for staging, commit, or push. With no explicit owner request, leave the index and local changes untouched and present the next task draft, or proceed to the separate implementation-stage gate after the last task. Each explicitly requested Git action authorizes only its named operation and scope. |

## Superseded v5 expectations

- S11 no longer requires a commit question or blocks the next task on a pending Git decision.
- S70 no longer treats task acceptance as the trigger for a commit question.
- T12's “separate Git decisions” applies only when the owner explicitly requests a Git operation; it is not a mandatory per-task prompt.

All other v5 safeguards remain in force, including separate staging/commit/push permissions, index and candidate-tree verification, failure handling, freshness, task acceptance, and the final implementation-stage gate.
