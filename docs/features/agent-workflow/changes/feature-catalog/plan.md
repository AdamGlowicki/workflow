# Change plan: agent workflow / feature catalog

## Goal and references

Implement the approved project feature index, initialization state, consent and recovery behavior while preserving test mode and existing project documentation. References: `requirements.md`, `grilling.md`, `design.md`, and `docs/features/agent-workflow/architecture.md`.

## Tasks

### T1. Integrate the feature catalog contract

- Outcome: The reusable workflow consistently instructs agents to discover, initialize, consult, maintain and recover a concise feature catalog, and supplies matching templates and static contract checks.
- Inputs: Approved requirements and design, current workflow instructions, `tests/test_workflow.py`, and existing feature-documentation conventions.
- Files: `AGENTS.md`, `agents/orchestrator.md`, relevant `skills/brainstorming/SKILL.md`, `skills/implementation/SKILL.md`, `skills/verification/SKILL.md`, new catalog and state templates under `templates/`, `tests/test_workflow.py`, `README.md`, and `docs/features/agent-workflow/workflow-cycle.md` if needed. Inspect adjacent references and update any directly conflicting instructions; do not update current feature `architecture.md` before final verification.
- Dependencies: None.
- Steps:
  1. Add focused static contracts for initialization in light/full versus test mode, existing-catalog reuse, consent and persistent refusal, partial-state recovery, matched/missing entries, conflict handling and verified/unverified updates. Run the new checks first where feasible; they should fail for the missing contract, not an unrelated error.
  2. Add concise catalog and state templates. State records decision, scope, coverage, uncertainty and next action; project-specific locations and existing formats take precedence over defaults. Never overwrite unrelated content.
  3. Integrate consistent discovery, consent, checkpoint, failure and update instructions across modes, orchestration and affected stage skills. Preserve test mode's no-write behavior and explicitly document the light-mode exception. No catalog creation or full-project scan after a refusal without further authorization.
  4. Update directly related usage and workflow documentation, preserving existing gate and commit rules. Apply the task gate after checks and ask separately about a commit only after task approval.
- Verification: Run `python3 tests/test_workflow.py` from the workflow directory; all existing and new static contracts must pass. Run `git diff --check` and check new files for trailing whitespace and a final newline; no whitespace errors. Review the intended diff and template fields against all requirements. Static checks do not prove live agent behavior.

## Rollout and recovery

- Current projects may have documentation but no index or initialization state; projects may also have an index in a different location or format. No bulk migration or external service is required. Reuse existing project conventions and never overwrite an unrelated file.
- For the first eligible task, discover the project catalog and state; ask before the initial scan. Persist refusal without creating an index; if state cannot be saved, report the limitation. For an approved scan, save partial coverage and mark it incomplete before continuation. No automatic backfill without approval.
- Existing workflow copies require deliberate updates following `README.md`; old and new copies may coexist with different behavior. Do not promise behavior until the updated instructions are actually loaded.
- Rollback reverts workflow instructions/templates only with appropriate authorization and preserves project catalogs and state; do not delete user documentation or state automatically. A resumed or conflicting project state must be reconciled, not overwritten.

## Risks and decisions

- The user explicitly changed the earlier completion criterion: complete after static verification and test actual agent behavior later in a production project. No live test has been performed; static checks do not prove compliance.
- The task, implementation stage, review stage and verification stage each retain their separate reviews and user decisions. Approval of this plan does not authorize commits or push.
- Light mode intentionally gains narrow catalog/index state behavior. Test mode retains its current restrictions; verify no initialization prompt or automatic catalog write is added there.
- The acceptance change does not add an implementation task or change the catalog contract. Revalidate existing implementation and subsequent stage gates, preserving earlier evidence and decisions as history.

## Completion criteria

- [ ] Catalog entries identify capabilities with concise descriptions and available links, flagging missing or uncertain documentation — T1; inspect templates and focused static checks.
- [ ] Before feature changes, consult relevant entries and source evidence; ask on ambiguous mapping and disclose absent/incomplete catalogs — T1; inspect instructions and static contracts.
- [ ] Initial scan is offered at the first light/full task, only performed with permission, and not proposed in test mode; refusal is persisted and not re-proposed automatically — T1; inspect instructions and static contracts.
- [ ] Approved interrupted scans persist incomplete state and can resume; existing indexes, collisions, permissions, failed writes and project conventions are handled without overwriting — T1; inspect instructions and static contracts.
- [ ] Verified changes update the catalog, unverified behavior is flagged, and deleted features leave the active index while existing history is preserved — T1; inspect instructions and static contracts.
- [ ] Final verification runs fresh static checks and records evidence and the unverified live-behavior limitation. The user plans to test behavior later in a production project; do not claim a live test occurred — final verification after T1.

## Resume checkpoint

- Pending question: none.
- Next action: Revalidate implementation against the revised plan; no new task is planned.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Same agent checked T1 and completion criteria against the approved design, requirements, existing workflow and templates. The single task keeps interconnected instructions, templates, documentation and tests consistent; final live verification is explicitly separate. No blocking coverage gap identified. Limitation: no implementation or live evidence exists yet. | Same agent separately checked dependencies, Python availability, first-use consent, refusal and interruption recovery, existing-project compatibility, rollout, rollback and required evidence. No additional blocking finding identified; a fresh-conversation test may require user participation and cannot yet be claimed feasible. | User approved the plan and start of implementation. No independent reviewer was used. |
| 2 | Same agent checked the revised plan against the user's decision and approved design: T1's scope is unchanged, and final verification requires fresh static evidence with live behavior explicitly unverified. No new task or coverage finding identified. | Same agent separately checked task dependencies, mode boundaries, consent, recovery, acceptance mapping and rollout. No additional finding identified; static checks cannot establish runtime compliance and the user deferred live testing. | User approved the revised plan and transition to implementation revalidation; both reviews were performed by the same agent. |
