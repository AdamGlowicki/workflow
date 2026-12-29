# Implementation: [feature / change]

## Tasks and evidence

| ID | Task | Status | Actual changes, checks, results, limitations |
| --- | --- | --- | --- |
| T1 | [Task from plan] | pending | [Work and evidence, or none] |

Task statuses: `pending`, `in progress`, `awaiting decision`, `blocked`, `completed`. A task is complete only after required checks, both task-gate reviews, and explicit user approval. Record pending and remaining tasks as well as work already done.

## Task implementation drafts and approvals

For every task, submit and receive approval of the exact draft version before editing any deliverable, including tests, fixtures, templates, or configuration. Keep draft history and approval provenance; an approval field written by an agent is not evidence of owner approval.

### Task implementation draft

| Field | Draft content |
| --- | --- |
| Task ID | [Exact identifier] |
| Draft version | [Exact revision] |
| Status | [Proposed / awaiting approval / approved / superseded] |
| Owner decision source | [Verifiable reference to the original reply or `pending`] |
| Related decisions, requirements, and ACs | [Approved decision IDs/revisions and linked REQ/AC IDs] |
| Goal and scope | [Measurable result and included work] |
| Exclusions and invariants | [Explicitly excluded effects and behavior that must stay unchanged] |
| Baseline and deferred checks | [Observed behavior, existing components, baseline results, deferred checks, and their effects] |
| Proposed file structure | [Actual tree; mark `[NEW]`, `[MODIFY]`, `[DELETE]`, `[MOVE]`, or `[READ ONLY]`] |
| File responsibilities | [One responsibility, public contract, dependencies/import direction, and prohibited duties for each path] |
| Branching logic and dependency direction | [Single-key mapping or verified scoped exception; ordered range rules and boundary cases; allowed/prohibited imports and cycles] |
| Data flow | [Sources, transformations, decisions, state, side effects, and observable result] |
| Implementation steps | [Minimum steps; do not include complete production code] |
| Test and TDD plan | [Case ID, AC, inputs, observable result, independent expected-result source, defect detected, expected RED, GREEN, REFACTOR, and VERIFY] |
| Final verification | [Exact commands, purpose, environment, output paths, side effects, evidence due stage, and capability assessment] |
| Risks and alternatives | [Regressions, dependencies, open questions, and consequences] |
| Decision question | [Alternatives and consequences first, then one yes/no question in Polish naming only this task and draft version, e.g. "Czy zatwierdzasz draft v2 zadania T3?"] |

## TDD case evidence

Record each case independently. Keep pre-draft reproductions distinct from a valid post-approval RED. Do not infer an unrun phase.

| Case ID / AC | Test and command | Tested revision and executed count | RED: failure and predicted reason | GREEN attempt authorization and state | GREEN: same-test result | REFACTOR: change or none needed | VERIFY: due checks, skips, result and evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [TC-001 / AC-001] | [Test name and exact command] | [Revision and nonzero count] | [Observed output or not run with reason] | [Owner reply, attempt start, last verified effect, and recovery state] | [Observed output or not run with reason] | [What changed or why none] | [Checks, counts, skips, outcomes and references] |

## Failure report

Complete before asking for diagnosis or repair approval. Keep unknowns explicit; do not fill missing facts with a proposed cause.

| Field | Evidence |
| --- | --- |
| Task / AC / case | [IDs] |
| Draft version / phase / attempt | [Exact revision, phase and attempt number] |
| Failure kind and status | [Unexpected failure / regression / environment failure / flaky / missing evidence / AC mismatch / architecture mismatch / draft mismatch] |
| Command and tested state | [Exact command, revision, relevant inputs, executed count, skips, exit code and output reference] |
| Expected versus actual | [Approved expected behavior versus observed result] |
| Confirmed facts versus hypotheses | [Separate observations from unverified cause or impact] |
| Supported cause or unknown | [Evidence-based cause, or next required diagnostic] |
| Affected scope | [Possible neighboring cases, files, modules, and gates] |
| Recommended repair | [One minimal proposal with exact paths, effects and alternatives] |
| FIX-01 and repair authority | [Current owner source for the operating rule and separate owner reply for this named proposal/attempt; otherwise blocked] |
| Attempt state | [Not started / in progress / uncertain / failed / verified; last confirmed effect and remaining steps] |
| Checks to rerun | [Original failure, dependencies, mandatory checks, and both self-reviews] |
| Pending decision and next permitted action | [One precise owner question and what remains blocked] |

When a new file, path, responsibility, contract, dependency, or scope is needed, stop before the change; prepare a revised draft, explain the delta, and wait for fresh approval. A repair also needs its separate repair decision.

## Task report

| Field | Result |
| --- | --- |
| Task ID / approved draft | [IDs and exact version] |
| Report revision / review round | [Unique report revision and current review round] |
| Technical status / owner acceptance | [PASS / blocked / incomplete; acceptance pending / accepted / rejected] |
| Next pending decision | [One specific decision, or none] |
| Acceptance question | [Asked only once this report exists: one yes/no question in Polish, e.g. "Czy akceptujesz wynik zadania T3 dla draftu v2 przedstawiony w raporcie R4?"] |

Summarize the goal, actual scope, changed paths and one responsibility per file. Compare every actual change with the approved draft and identify deviations or none. Link the case-level TDD evidence above.

| Decision ID and revision / technical basis | AC ID | Expected result and prohibited effects | Actual observed result | Evidence and tested state |
| --- | --- | --- | --- | --- |
| [Approved source] | [AC ID] | [Approved outcome and invariants] | [Observed result; distinguish not run] | [Test/run reference, revision, count, skips and output] |

- Forward check: [every AC due for this task, evidence and any missing result]
- Reverse check: [every added, changed or removed effect and its authorization; report unauthorized effects as blockers]
- Required checks: [command, tested state, counts, skips, result, and unavailable checks]
- Review 1 — correctness and requirements: [scope, evidence, findings, impact and limitations]
- Review 2 — quality and risk: [separate scope, evidence, findings, impact and limitations]
- Risks and limitations: [remaining issues, or `none identified`]
- User decision: [accept this report revision / request changes; preserve exact reply source]

Technical `PASS` does not constitute owner acceptance. Reissue the report after a material change or evidence invalidation. A rejected result keeps the task open and blocks the next task and Git actions.

## Task gate reviews and decisions

| Task ID and round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| [T1, round] | [Findings or none] | [Findings or none] | [Pending / declined / accepted; scope and risks] |

Preserve all rounds and decisions. After approved fixes, record a new round. Approval for a task does not approve the implementation stage gate.

## Task commit decisions

| Task ID / report revision | Reviewed base / branch / exact candidate tree | Commit permission | Commit or reason not committed |
| --- | --- | --- | --- |
| [T1 / report revision] | [Base, branch, and exact tree reference] | [Pending / approved / refused] | [Commit ID, declined, or blocker] |

Ask separately after each task report is accepted. Task acceptance or staging permission is not permission to commit.

## Task staging decisions

| Task ID | Exact paths and hunks inspected | Staging permission | Result / reason not staged |
| --- | --- | --- | --- |
| [T1] | [Paths, hunks, starting index and content reference] | [Pending / approved / refused] | [Outcome; do not alter index without permission] |

## Task push decisions

| Task ID / commit | Remote, branch and commits reviewed | Push permission | Result / reason not pushed |
| --- | --- | --- | --- |
| [T1] | [Exact destination and revision(s)] | [Pending / approved / refused] | [Outcome; commit approval does not imply push] |

## Decisions, deviations, and remaining work

- [Decision and rationale; differences from the plan or last verified architecture]

## Resume checkpoint

- Pending question: [exact wording and status, or none]
- Next action: [next step or resumption condition]

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| [Round] | [Findings or none] | [Findings or none] | [Pending / declined / accepted; scope and risks] |
