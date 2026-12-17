# Requirements: agent workflow / orchestrator context and routing

## Initial input and baseline understanding

- Original user input: "jeszcze zostal problem orchestratora, bo czy on zapisuje postep w danym watk? czy wie gdzie kierowac agenta czy on nie gubi kontketu?"
- Initial understanding: The user wants to know whether the orchestrator reliably persists work in the active conversation/thread, routes work to the correct role/agent, and preserves enough context across handoffs or resumptions.
- Initial assumptions and open points: The current workflow repository is the subject. Static instructions and contract tests can establish the intended process, but cannot by themselves prove runtime agent behavior in every conversation. Runtime validation will be user-mediated in a new conversation.

## Goal and context

Establish what the orchestrator is required and equipped to do for checkpointing, role routing, handoff context, and resumption; distinguish documented safeguards from behavior that remains unverified at runtime.

## Scope

- In scope: assess the existing workflow instructions, role/skill routing, progress records, handoff contract, resumption rules, and contract tests; identify concrete gaps and propose or implement narrowly scoped safeguards only after the normal workflow approvals.
- Out of scope: claiming platform-level thread isolation or hidden-context access; changing external agent infrastructure or application code.

## Requirements and acceptance criteria

- [ ] Explain which exact records the orchestrator updates and when, including before/after questions, handoffs, pauses, and stage/task transitions.
- [ ] Verify whether role routing is explicit and whether the receiving role receives the required scope, artifacts, decisions, constraints, and output expectations.
- [ ] Verify how resumption recovers the active change, stage, pending gate/question, next action, and evidence without inferring missing state.
- [ ] Separate documented/static guarantees from runtime behavior that cannot be observed in this repository.
- [ ] After any approved safeguards are available in the user's project, leave a user-mediated fresh-conversation check to verify actual routing, checkpointing, and resumption; do not claim this check passed until the user reports its evidence.
- [ ] Identify concrete gaps and propose minimal safeguards; implement only changes approved through the workflow gates.
- [ ] Add or update contract tests for any approved instruction/template changes.

## Constraints and dependencies

- Follow the full-workflow requirements-first sequence and preserve all existing uncommitted files and user changes.
- The prior change `brainstorm-topic-checkpoints` is completed; its gate records and `architecture.md` are currently uncommitted. Do not overwrite or include those changes in this change's commit without explicit authorization.
- Do not claim that files are automatically written or that context is preserved unless the mechanism and evidence establish that.

## Assumptions and open questions

- Assumption: "in a given thread" means the active change's persisted `progress.md` and stage record, rather than a platform-provided transcript or hidden context.

## Confirmed decisions

- Use full workflow for this change.
- Preserve the previous change's uncommitted gate/architecture records; keep this change in its own directory.
- If the audit finds concrete gaps, prepare and implement minimal safeguards only after the normal workflow gates and approvals.
- Include a user-mediated fresh-conversation test after the audit; the user will run it on the project.
- Use `progress.md` as the single canonical current-handoff checkpoint; do not add a separate `handoff.md` unless future scale requires it.

## Topic checkpoints

Create one concise row when each requirements topic starts and update that same row when it closes; do not leave duplicate active and closed rows for the same topic. Announce topic start and closure to the user. `active` means the topic is current, `resolved` means its blocking questions are settled, and `unresolved` means it was paused or still has blocking questions. Close each topic before moving to another topic or stopping.

| Topic | Status: `active` / `resolved` / `unresolved` | Outcome and confirmed facts/decisions | Assumptions, options, open questions | Next action |
| --- | --- | --- | --- | --- |
| Orchestrator responsibility and desired outcome | resolved | User asks whether the orchestrator saves progress in the thread, routes work correctly, and retains context. If the audit finds concrete gaps, prepare and implement minimal safeguards after the normal workflow gates and approvals. | None blocking for this topic. | Audit documented contracts and identify any design decision requiring approval. |
| Evidence boundary | resolved | Static inspection can establish documented contracts and tests, not whether a fresh runtime conversation follows them. User wants a new-conversation check included after the audit and will run it on the project. | The agent cannot independently inspect the user's other conversation; runtime pass/fail evidence will be user-reported. | Record the boundary in the design and verification criteria. |
| Handoff checkpoint location | resolved | User selected one canonical current-handoff checkpoint in `progress.md`, with concise state/recipient/objective/context/result fields, rather than a separate `handoff.md`. | A separate handoff history could be added later if the single checkpoint proves insufficient; avoid duplicate state now. | Implement and contract-test the selected progress checkpoint after architecture and plan approval. |

## Resume checkpoint

- Pending question: none
- Next action: requirements discovery is complete; see `progress.md` for the architecture-stage gate.
