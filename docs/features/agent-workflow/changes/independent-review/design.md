# Architecture / design: independent-review

Document state: proposed change design

## Context and requirements

The change adds REVIEW behavior to a Markdown-only reusable workflow. The current architecture routes modes from `AGENTS.md`, FULL stages and handoffs through `instructions/full-workflow.md`, role scopes through `agents/*.md`, review behavior through `skills/code-review/SKILL.md`, persisted state through templates and static behavior through Python unittest contracts.

Requirements and confirmed decisions are in `requirements.md`; approved grilling is in `grilling.md`. D1 and D2 are confirmed. D3 remains excluded. D4-D6, RED-01 and FIX-01 are recorded in requirements and grilling.

## Acceptance criteria and assumptions

- [ ] AC01: only the main FULL writer persists state and external review identity/limits are accurate.
- [ ] AC02: findings are evidence-based, challenged and may be clean or uncertain.
- [ ] AC03: forward and reverse traces cover combined behavior and approved structure.
- [ ] AC04: exact candidate identity and content/freshness determine evidence applicability.
- [ ] AC05: D1 packet and choice occur only after implementation-stage acceptance.
- [ ] AC06: pending/returned/reconciled handoffs resume exactly once without stale evidence.
- [ ] AC07: pilot observations remain separate from static tests and unexecuted cases.
- [ ] AC08: standalone REVIEW supports all target kinds without a FULL record.
- [ ] AC09: routing includes the new entry and permission scans cover F09 and F12.
- [ ] AC10: gate order, Git policy and verification-versus-finish remain distinct.
- Assumption: `my-agent-workflow/` is the workflow root.
- Assumption: no live delegation environment is assumed until isolation is verified.

## Options considered

- Option A: introduce a generic review engine or runtime code. Rejected: Markdown workflow and YAGNI, with no runtime environment required.
- Option B: add an independent review stage or generic approval state. Rejected: it would violate the existing five-stage lifecycle and status vocabulary.
- Option C, chosen: extend existing Markdown roles, skill, templates and FULL handoff fields; add one `instructions/review-mode.md`, and extend focused static contract tests.

## Chosen solution

Use the existing F01-F16 ownership table from the implementation specification. Preserve a single authoritative rule per responsibility:

- F01 defines reviewer execution identity and limits.
- F02 defines the shared inspection method, report, candidate freshness and reverse/forward traces.
- F04 records FULL-only review rounds and gate records.
- F05-F07 integrate D1 timing, orchestrator routing and resumable handoff fields.
- F09 is the standalone entry procedure.
- F10-F12 expose the four-mode route and starter/resume behavior.
- F13-F14 extend existing tests and active-instruction permission coverage only.
- F15 updates the workflow diagram.
- F16 is deferred until verification proves the behavior.
- F03 is the focused contract test file for T1-T7.

The atomic implementation order is T1 through T7. T1-T3 establish authority, reporting and candidate identity before D1 integration. T4 adds the FULL packet and handoff lifecycle. T5 adds the FULL pilot protocol. T6 adds standalone routing and permissions. T7 completes pilot controls and documentation. F16 is not modified until verification.

Data flow:

1. Owner selects REVIEW or FULL enters its existing review stage.
2. The reviewer reads only the authorized scope and approved sources.
3. The shared F02 method derives expectations, traces evidence and returns text.
4. Standalone review stops after the report.
5. FULL reconciles the report in F06, records it in F04/F07 and applies the existing gate reviews.
6. No implementation, repair, publication or gate approval occurs in the reviewer.

## Contracts and error handling

- Ambiguous mode, reply or candidate freezes writes and resumes from saved state.
- No replay or duplicate handoff advances a gate.
- Changed candidate/authority invalidates the affected evidence and reopens the earliest affected step.
- Missing isolation blocks tool delegation and uses the normal main-session path only if independence is not explicitly required.
- Missing required evidence blocks dependent FULL decisions; clean reports remain valid but may be coverage-limited.
- No D3 Git behavior change is allowed.

## Risks and verification

- Risk: static text matches could falsely imply live behavior. Check: separate structural tests and documented pilot observations; never claim observed behavior without runs.
- Risk: candidate or authority drift. Check: exact revisions, content/mode/layer identity and packet round recheck.
- Risk: new F09/F12 omitted from permission scans. Check: T6 and T14 exact ACTIVE additions.
- Risk: unrelated owner work is included. Check: local manifest and target boundaries.
- Risk: architecture drift from current implementation. Check: T1-T7 contract tests and final provenance comparison.
- Verification due in T12: focused contract tests, full suite, effects coverage, diff checks and trusted provenance comparison.

## Deployment and open decisions

- No deployment or migration is required.
- No live pilot is authorized merely by this design; D6 approval allows the protocol, not execution.
- No implementation path, staging, commit or push is authorized by this design.
- The architecture gate remains pending for the owner's explicit acceptance.

## Resume checkpoint

- Pending question: Owner architecture-stage decision on this proposed design, pending after two stage reviews.
- Next action: Present the architecture gate and stop until accepted or declined.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| r1 | Completeness: requirements and all T1-T7/F01-F16 responsibilities are linked. Live pilot evidence is still due. | Challenge: no generic engine, no D3 change, no pre-implementation edits, and F16 remains deferred. | Pending architecture-stage acceptance |
