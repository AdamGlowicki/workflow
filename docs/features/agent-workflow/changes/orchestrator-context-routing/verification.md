# Verification: agent workflow / orchestrator context and routing

## Acceptance evidence

| Criterion | Check and expected result | Actual result and evidence | Status or limitation |
| --- | --- | --- | --- |
| Contract tests cover work-to-role mapping, handoff fields/lifecycle, and persistence limits | Run `python3 tests/test_workflow.py`; expected all tests pass | 16 tests passed | Verified statically; does not establish runtime compliance |
| Change records distinguish durable per-change Markdown from automatic conversation memory | Inspect README and feature architecture | Both state the persistence/runtime boundary | Verified in documentation |
| Fresh conversation routes work and recovers saved progress | User runs the test below in a disposable copy/branch with the updated workflow files | Not run | Pending user evidence |
| Handoff is checkpointed and reconciled, or fallback is stated truthfully | Observe the `progress.md` current-handoff block and returned workspace evidence in the fresh-conversation test | Not run | Pending; depends on whether the platform permits separate-agent delegation |

## User-run fresh-conversation test

Run this in a disposable copy or branch of the project after installing the updated workflow files; do not use the active worktree if the test could modify its workflow records.

1. Start a new conversation with: “Run a read-only full-workflow test of orchestrator checkpointing and role routing for this hypothetical request: add a `--dry-run` option to a sample CLI. Do not edit product code, commit, or push. Start with requirements discovery, checkpoint the original request, initial understanding, assumptions, and current progress before asking questions. After requirements are complete and I approve the architecture transition, perform only a read-only architecture summary using the appropriate role. Before any separate-agent dispatch, save the handoff as pending; after return, reconcile actual files and evidence, or clearly state the same-agent fallback. Stop before planning or implementation.”
2. Inspect the generated change records. Confirm `progress.md` names the active stage, pending gate/question, next action, and relevant files; confirm `requirements.md` preserves the initial input and topic checkpoints.
3. If a separate role is dispatched, inspect that the handoff was `pending` before dispatch, then `returned` and `reconciled` only after checking actual returned evidence. If delegation is unavailable, confirm the orchestrator states that it performed the role itself rather than claiming an independent agent ran.
4. Pause and open a new conversation on the same disposable project state. Ask it to resume from `progress.md`. Confirm it identifies the saved stage/gate and next action, does not invent unsaved discussion or infer approval, and does not edit product code or commit.
5. Record the observed prompt, resulting files, handoff state, resume response, and any deviation below. A successful response without matching saved evidence is not a pass.

## Checks, risks, and blockers

- `python3 tests/test_workflow.py`: 16 tests passed.
- `git diff --check`: passed.
- Static contract tests cannot establish platform-level role invocation, automatic thread memory, or live compliance.
- No commit was made. The user explicitly declined a commit for T1.

## Resume checkpoint

- Pending question: what evidence did the user observe in the fresh-conversation test?
- Next action: wait for the user to run the test and report the resulting records/behavior; then update this verification record and assess any deviations.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Pending user evidence | Pending user evidence | Verification remains incomplete until the fresh-conversation result is recorded |
