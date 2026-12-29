# Requirements: [feature / change]

## Initial input and baseline understanding

- Original user input: [brief quotation or faithful summary of the request, before brainstorming questions]
- Initial understanding: [agent's current understanding of the problem and desired outcome]
- Initial assumptions and open points: [label assumptions and unknowns; use "None identified" when appropriate]

## Goal and context

[What problem is being solved and for whom?]

## Scope

- In scope: [items]
- Out of scope: [items]

## Requirements and acceptance criteria

Give every material requirement and acceptance criterion a stable, unique ID. Trace each criterion to its requirement and record how its expected result will be verified.

### Requirement register

| Requirement ID | Requirement | Source and reference | Status: `proposed` / `pending decision` / `confirmed` / `rejected` / `superseded` | Acceptance criterion IDs |
| --- | --- | --- | --- | --- |
| REQ-001 | [One observable requirement] | [User reply, document section, or source path and symbol/lines; write `unknown` when unresolved] | [Status] | [AC-001] |

### Acceptance criteria

| Acceptance criterion ID | Requirement ID(s) | Preconditions | Action | Observable expected result | Prohibited behavior | Verification method | Planned task | Evidence when due |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AC-001 | REQ-001 | [Starting state] | [Input or action] | [Independently observable result] | [Forbidden effects or `none identified`] | [Check and independent expected-result source] | [Task ID or `not yet assigned`] | [PLANNED until due; then evidence reference] |

## Constraints and dependencies

- [Constraint or dependency]

## Assumptions and open questions

- [Assumption and impact, option, or open question]

## Decisions and provenance

Keep proposals separate from owner decisions. A proposal, summary, test result, repository record, or agent statement is not evidence of owner approval.

| Decision ID | Revision | Related requirement / AC IDs | Proposal or exact decision | Status: `proposed` / `pending decision` / `confirmed` / `rejected` / `superseded` | Source and reference | Rationale, consequences, and superseded decision |
| --- | --- | --- | --- | --- | --- | --- |
| D-001 | [Revision] | [REQ-001 / AC-001] | [Label a proposed outcome as a proposal; for a decision preserve the owner's meaning] | [Status] | [For an owner decision, the original reply or verifiable conversation reference; otherwise `none`] | [Reason and impact] |

Use `unknown` for a material fact whose source has not been verified. Cite repository facts with a path and symbol or line range, or cite the applicable command and tested revision. Do not mark a decision `confirmed` without an attributable, current owner reply.

## Topic checkpoints

Create one concise row when each requirements topic starts and update that same row when it closes; do not leave duplicate active and closed rows for the same topic. Announce topic start and closure to the user. `active` means the topic is current, `resolved` means its blocking questions are settled, and `unresolved` means it was paused or still has blocking questions. Close each topic before moving to another topic or stopping.

| Topic | Status: `active` / `resolved` / `unresolved` | Outcome and confirmed facts/decisions | Assumptions, options, open questions | Next action |
| --- | --- | --- | --- | --- |
| [Topic] | [Status] | [Concise summary] | [Unresolved points or none] | [Next step or resume point] |

## Resume checkpoint

- Pending question: [exact wording and status, or none]
- Next action: [next step]
