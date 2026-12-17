# Change plan: agent workflow / orchestrator context and routing

## Goal and references

Make progress persistence and role handoffs explicit and testable, while accurately distinguishing per-change Markdown checkpoints from automatic thread memory and static contracts from runtime behavior.

- Requirements: `docs/features/agent-workflow/changes/orchestrator-context-routing/requirements.md`
- Approved design: `docs/features/agent-workflow/changes/orchestrator-context-routing/design.md`
- Current feature architecture: `docs/features/agent-workflow/architecture.md`
- Existing contract sources: `AGENTS.md`, `agents/orchestrator.md`, `templates/progress.md`, `tests/test_workflow.py`, and `README.md`

## Tasks

### T1. Adding a canonical handoff checkpoint and routing contracts

- Outcome: The progress template can persist a complete current handoff; orchestrator instructions require pre-dispatch checkpointing and post-return reconciliation; tests check required role routing and handoff fields; documentation explains the limits.
- Inputs: Approved requirements and design; existing routing table, handoff contract, progress/resumption instructions, and tests.
- Files:
  - `templates/progress.md`
  - `AGENTS.md`
  - `agents/orchestrator.md`
  - `tests/test_workflow.py`
  - `README.md`
  - `docs/features/agent-workflow/architecture.md` (update only after final verification; leave prior uncommitted architecture work isolated from the T1 source commit)
- Dependencies: none
- Steps:
  1. Add a concise optional handoff checkpoint to the progress template. Define `none`, `pending`, `returned`, and `reconciled`, target role/delegation mode, bounded objective and allowed changes, context/artifact paths and relevant decisions, expected output, and returned evidence/limitations/blockers/pending decision.
  2. Require the orchestrator to write the checkpoint before dispatch, pass the matching context packet, and reconcile actual workspace state and results before marking the handoff reconciled or continuing. Preserve user gates and truthful same-agent fallback.
  3. Extend contract tests to verify the work-to-role mapping and all required handoff payload/checkpoint fields, retaining the current role/skill, gate, and resume assertions.
  4. Update README and, after final verification, feature architecture to clarify per-change Markdown persistence and lack of automatic thread memory or platform-enforced routing.
  5. Rerun the static suite and record a user-mediated fresh-conversation test as pending; do not claim it passed until the user supplies evidence from the project.
- Verification: Run `python3 tests/test_workflow.py` from `my-agent-workflow/` (all tests pass); run `git diff --check`; validate referenced files, record formatting, and progress/handoff state transitions. After the workflow is available in the user's project, user runs the fresh-conversation test and reports observed evidence.

## Risks and decisions

- A single current-handoff checkpoint does not represent a full history. Keep completed results in the corresponding stage record; extend to a linked history only if real use shows the concise block is insufficient.
- Static tests verify the contract's presence, not runtime obedience or actual platform routing. The user's fresh-conversation check is required for runtime evidence.
- The previous `brainstorm-topic-checkpoints` stage records and `architecture.md` are uncommitted. Preserve them and do not stage them accidentally; if an architecture update cannot be isolated at commit time, leave it uncommitted and report that boundary.
- No commit or push is authorized by this plan.

## Completion criteria

- [ ] Persistence is described as per-change Markdown state, not automatic per-thread memory (T1; README/architecture inspection).
- [ ] Handoff state and context are present in `progress.md` before dispatch and closed only after reconciled return (T1; template/instruction checks).
- [ ] Work-to-role mapping and handoff packet are covered by contract tests (T1; full workflow test suite).
- [ ] Existing approval, commit, fallback, and resumption rules remain intact (T1; regression tests and instruction review).
- [ ] User-mediated fresh-conversation result is recorded as passed/failed when supplied; otherwise remains explicitly pending/unverified (verification evidence).

## Resume checkpoint

- Pending question: "Czy zatwierdzasz atomowy plan T1 i przejście do implementacji, czy chcesz poprawki?"
- Next action: wait for planning-stage approval; do not implement before explicit approval.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Coverage/alignment review: mapped each requirement and design criterion to the single independently verifiable T1 outcome and its checks. The plan includes per-change persistence clarity, role-routing and handoff contract coverage, preservation of existing gates/fallback, and the user-mediated runtime test. No omitted requirement found. Limitation: this review evaluates the plan, not implemented behavior. | Feasibility/risk review: checked paths and existing validation command against the repository. The task is cohesive and atomic; handoff checkpoints are bounded to one canonical progress record, returned output is reconciled before continuing, and the pre-existing uncommitted records are explicitly excluded from accidental commit scope. Live runtime proof is correctly deferred to the user. No blocker found. | User approved T1 and transition to implementation; no commit authorized by the plan. |
