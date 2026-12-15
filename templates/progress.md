# Progress: [feature / change]

## State

- Mode: full workflow [explicitly chosen by the user]
- Stage: [architecture / planning / implementation / review / verification / completed]
- Status: [in progress / awaiting decision / blocked / completed]
- Next action: [concrete action or condition for resumption]

## Stage reviews and decisions

| Stage and round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| [Stage, round] | [Findings or none] | [Findings or none] | [Pending / fixes / proceed; scope and risks] |

Add a row for each review round. While waiting, retain the current stage and set status to `awaiting decision`; after fixes, perform a new round. Record decisions and invalidations without deleting earlier history.

## References

- Current feature architecture: [project-relative path; note if absent]
- Change design: [project-relative path; note if absent or recorded below]
- Change plan: [project-relative path; note if absent or recorded below]

## Short design and plan

[For a small change: goal, acceptance criteria, solution, atomic tasks, and verification. Otherwise link separate documents.]

## Tasks

| ID | Task | Status | Verification and result |
| --- | --- | --- | --- |
| T1 | [Task from plan, once prepared] | pending | [Check and result; none before execution] |

Task statuses: `pending`, `in progress`, `blocked`, `completed`. Update after each task; `completed` requires verified evidence.

## Checks and current implementation state

- [Final check, result, and scope]
- [Implemented work, remaining work, and divergence from last verified architecture]

## Decisions and scope changes

- [Decision and impact, including returned stages and invalidated approvals]

## Blockers and next actions

- [Blocker, resumption condition, or next action]
