# Progress: [feature / change]

## State

- Stage: [architecture / planning / implementation / review / verification / completed]
- Activity: [requirements discovery / design / current work; during implementation include task ID]
- Current brainstorming topic: [topic and latest saved state; or none / not applicable]
- Current grilling category: [category and latest saved state; or none / not applicable]
- Status: [in progress / awaiting decision / blocked / completed]
- Pending question: [exact wording and status, or none]
- Next action: [the single action currently permitted, or the condition for resumption]

## Decision and attempt state

- Active role: [role or `not yet assigned`]
- Active task ID: [task ID or `not yet due`]
- Active acceptance criteria and case IDs: [IDs or `not yet due`]
- Grilling status and approved revision: [status, revision and source, or `not yet due`]
- Current TDD phase and round: [case, RED / GREEN / REFACTOR / VERIFY, round, or `not yet due`]
- Pending decision type: [requirements / operating rule / grilling / architecture / plan / draft / diagnosis / scope / repair / task acceptance / staging / commit / push / fresh review choice / stage approval / final acceptance / none]
- Decision source: [current owner reply reference, `pending`, or `not yet due`]
- Decision freshness checked: [current / stale / unverifiable / not yet due, with source and scope comparison]
- Applicable draft version: [version or `not yet due`]
- Report revision: [current report or `not yet due`]
- Freshness status: [current / stale / unverifiable / not yet due]
- Freshness findings and required revalidation: [decision/evidence changes and checks or approvals required]
- First GREEN attempt state: [case, authority, not started / in progress / uncertain / completed, or `not yet due`]
- Repair proposal and attempt: [ID, attempt number and status, or `not applicable`]
- Authorization status: [not yet due / pending / verified / refused / withdrawn / consumed / unknown]
- Last verified effect: [observed effect and source, or `none`]

Use `not yet due` only before a field applies. Use `missing` when a value already required at this stage cannot be established. Do not treat a checkpoint field as proof of owner authorization.
Record a Git decision only for an explicit current owner request. No request means no pending Git decision and does not block the next task draft or the implementation-stage gate.

## Evidence freshness

- Tested revision and relevant inputs: [revision plus content/mode/config/dependency state]
- Changed paths since the evidence: [paths or `none`]
- Checks due now: [check and result/evidence reference, or `missing`]
- Checks planned for a later stage: [check and due stage, or `none`]

## References

- Current feature architecture: [project-relative path; note if absent]
- Requirements: [path]
- Grilling: [path; note if not created]
- Design: [path]
- Plan: [path]
- Implementation: [path]
- Review: [path]
- Verification: [path]

## Latest checkpoint

- Summary: [brief state, blocker, or partial implementation]
- Latest gate: [last verified gate, decision and source; task ID or stage, round, status, and detailed record link]

[Update the resume point throughout work. Keep detailed decisions, task evidence, and review history in the corresponding stage document.]

## Current handoff

- State: `none` / `pending` / `returned` / `reconciled`
- Permission verification: [explicit user authorization source; terminal/file/Git/network/connector boundary; enforced isolation evidence; or `not delegated`]
- Mode context: [current conversation mode; informational only, not authorization]
- Target role and execution: [role; separate agent or same-agent fallback; not applicable when state is `none`]
- Task, decision sources and exclusions: [IDs, exact current decision sources, and prohibited scope]
- Bounded objective and permitted files/actions: [objective, allowed files, analysis/review only, and explicit prohibitions]
- Context paths and confirmed decisions: [relevant records, project context, and prior gate decisions]
- Expected output, evidence and return condition: [result, evidence required, and handoff completion condition]
- Before/after reconciliation: [observed state and checked changes/evidence, or `pending`]
- Returned evidence, limitations, blockers, pending user decision: [result after return; update before marking reconciled]
