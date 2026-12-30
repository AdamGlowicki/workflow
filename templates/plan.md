# Change plan: [feature / change]

## Goal and references

[Goal and project-relative paths to the change design, current architecture, and requirements where available.]

## Tasks

Each task `T` is one milestone with one independently measurable outcome and 1–3 related technical steps. It may contain multiple `TC` cases; each case has its own TDD cycle and evidence. Example: one validation outcome may cover invalid input, valid creation, and duplicate-click cases. A separate history-filter outcome is a different task. If the owner could accept one outcome and reject another, split them.

### T1. [Task name]

- Outcome: [one independently measurable outcome and how it will be observed]
- Requirement IDs: [REQ IDs]
- Acceptance criterion IDs: [AC IDs implemented by this task]
- Source decision IDs: [approved grilling decision IDs and revisions]
- Authorized observable effects: [only effects justified by the linked decisions]
- Exclusions and invariants: [effects that must remain absent or unchanged, with a counterexample/assertion]
- Inputs: [requirements, artifacts, or data needed]
- Files: [project-relative paths]
- Dependencies: [task IDs or none]
| Case ID | AC ID | Preconditions | Action | Observable expected result | Independent expected-result source | Prohibited effects | Evidence due stage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [TC-001] | [AC-001] | [Starting state] | [Input or action] | [Expected observation] | [Requirement or independent source, not the implementation under test] | [Forbidden result or `none identified`] | [case / task / integration / feature] |
- Steps: [1–3 related technical steps in order, including each case's RED → GREEN → REFACTOR → VERIFY cycle for behavior changes]
- Verification: [actual command/check, expected result, tested inputs]
- Evidence due stage: [case / task / integration / feature]
- Evidence status: [PLANNED until the result is due and observed; then provide the evidence reference]

## Risks and decisions

- [Risk, blocker, or action requiring approval]

## Completion criteria

- [ ] [AC ID, implementing task ID(s), observable result, prohibited effect where relevant, evidence due stage, and verification method]

## Resume checkpoint

- Pending question: [exact wording and status, or none]
- Next action: [next step]

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| [Round] | [Findings or none] | [Findings or none] | [Pending / declined / accepted; scope and risks] |
