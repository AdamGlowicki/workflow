# Architecture / design: agent workflow / orchestrator context and routing

Document state: proposed change design

## Context and requirements

The user wants to establish whether the orchestrator persists progress in the active thread/change, routes work to the correct role, and preserves enough context across handoffs and resumptions. The audit found the current intended behavior is stronger than an automatic thread-memory mechanism:

- Each full-workflow change has its own `progress.md` and stage records. Instructions require checkpointing before questions/stops and after meaningful decisions; on resume, the orchestrator reads `progress.md` first and checks the actual gate/evidence.
- `AGENTS.md` maps work types to portable roles and skills. Roles are not automatically registered platform agents; if delegation is unavailable or not permitted, the entry agent performs the role itself and must say so.
- The handoff instructions already require passing change/task IDs, mode, stage/activity, status/pending gate, document paths/decisions, objective, allowed changes, and expected output; returned results include evidence, limitations, blockers, and pending decisions.
- Existing static tests check role files, skill assignments, resume rules, and some handoff safeguards. They do not prove runtime compliance or that each handoff receives the full context packet. Role-to-work mapping coverage is less direct than the skill checks.
- There is no thread identifier or automatic per-message persistence contract. A progress file is durable project state for a change, not a platform transcript; anything not saved may be lost.

Requirements: `docs/features/agent-workflow/changes/orchestrator-context-routing/requirements.md`.

## Acceptance criteria and assumptions

- [ ] Describe accurately that persistence is per change in Markdown records, not automatic thread memory.
- [ ] Make the handoff packet explicit and persist a concise handoff checkpoint before dispatch.
- [ ] Require the orchestrator to reconcile a returned handoff against actual artifacts, record evidence/blockers/decisions, and close the handoff checkpoint before continuing.
- [ ] Verify stage/work-to-role routing with contract tests, while retaining role-to-skill tests.
- [ ] Preserve the existing fallback when specialized agents are unavailable; never claim an independent agent ran when the entry agent performed the work.
- [ ] Preserve current task/stage approval and commit gates.
- [ ] Leave a user-mediated fresh-conversation test for actual checkpoint/routing/resumption behavior; do not claim runtime success until user-reported evidence exists.
- Confirmed design decision: use `progress.md` as the single source of truth for the current handoff, with concise state, recipient, objective, context, expected output, and return/reconciliation fields. Do not add a separate `handoff.md`.

## Options considered

- Rely on current prose only: much of the behavior is already specified, but the exact handoff state and test coverage are less explicit and easy to overlook.
- Add a separate `handoff.md`: separates dispatch data but introduces another record to find, maintain, and reconcile.
- Add a concise handoff checkpoint to `progress.md` and test it against role routing: chosen as the smallest persistent extension to the existing first-read checkpoint.

## Chosen solution

1. Extend `templates/progress.md` with an optional handoff checkpoint: state (`none`, `pending`, `returned`, `reconciled`), target role and whether it is an actual separate agent or same-agent fallback, bounded objective/allowed changes, context paths and relevant decisions, expected output, and returned evidence/blockers/decision.
2. Extend `AGENTS.md` and `agents/orchestrator.md`: before dispatch set the checkpoint to pending and pass the same context packet; after return reconcile the result with actual files/checks, persist evidence and any user decision, then mark reconciled before further work. Never clear a pending approval or infer that the handoff itself approves work.
3. Keep the existing routing table as source of truth; extend tests to assert work-type-to-role mapping and all required handoff payload fields in the instructions/template, alongside existing role-skill tests.
4. Update README and feature architecture to clarify per-change durable Markdown checkpointing versus unavailable automatic thread memory, and that routing is instructed/fallback-based rather than platform-enforced.
5. After approved changes are installed in the user's project, the user conducts a fresh-conversation test covering the selected role, saved checkpoint, and resumption. Record the observed evidence separately from static tests.

No separate handoff document, new service, thread identifier, or runtime agent registry is introduced.

## Contracts and error handling

- `progress.md` is a concise resume pointer and records the current handoff state; detailed task/stage evidence remains in the appropriate stage document.
- `pending` means a handoff has been dispatched but results are not yet reconciled. The orchestrator must not continue as if the work completed.
- `returned` means a result was received but not yet checked against workspace artifacts. `reconciled` means the output, changes, evidence, limitations, and pending decisions were inspected and persisted.
- `none` means no handoff is active. The entry agent's direct-role fallback is recorded truthfully.
- If checkpoint writing or reconciliation fails, report the failure and stop before treating the work as complete.
- This contract cannot guarantee that a platform follows instructions, writes files, or has isolated thread context; those require live evidence.

## Risks and verification

- Static contract tests can prevent instruction drift but cannot prove behavior. A user-mediated fresh-conversation check is an explicit acceptance item.
- Adding a handoff block to every progress record may add noise; keep the fields concise and mark unused handoff state `none`.
- Verify with the workflow test suite, diff/record consistency checks, and later user-reported live test evidence.

## Deployment and open decisions

- No runtime service or migration. Consumers must copy the updated workflow files into their projects.
- User selected a canonical handoff block in `progress.md`: it is the required first-read resume file, whereas a separate `handoff.md` would create a second state record that could diverge. A linked history can be added later if the concise checkpoint becomes insufficient.
- No unresolved design decision. User-mediated fresh-conversation validation is still required after implementation.

## Resume checkpoint

- Pending question: "Czy zatwierdzasz wymagania i projekt architektury, żebym przeszedł do planowania, czy chcesz poprawki?"
- Next action: wait for the user's architecture-stage decision; do not start planning until explicit approval.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Alignment review: checked the user's concerns and confirmed scope against requirements and proposed components. The plan distinguishes per-change records from automatic thread memory, audits routing/handoffs/resumption, and includes only minimal approved safeguards plus the user-run live check. The design represents existing behavior and its limitation without claiming a runtime guarantee. No blocking omissions. | Risk/edge-case review: checked role fallback, pending/returned/reconciled handoff states, user decisions at gates, active-change recovery, unsaved-context loss, multiple records, and the risk of duplicate handoff sources. The chosen canonical `progress.md` checkpoint reduces divergence; no separate thread or handoff service is claimed. No blocking issue. Limitations: static review cannot prove platform behavior; user-mediated test remains required. | User approved proceeding to planning. |
