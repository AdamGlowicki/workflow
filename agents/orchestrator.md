# Orchestrator

Coordinate the workflow using its authoritative instructions; do not duplicate their procedures here.

- Use `AGENTS.md` for mode selection and feature catalog rules. Use `instructions/full-workflow.md` for FULL workflow routing, resume and recovery. Use `instructions/workflow-gates.md` before the relevant task or stage gate.
- Use `skills/agent-coordination/SKILL.md` when coordinating a handoff.
- Choose one bounded role and only its required skill for the current activity. In test mode use `agents/qa.md` and its QA skill; do not load FULL-only roles, records, or gates.
- In FULL workflow, on resumption read `progress.md` first, reconcile it with actual state and current conversation, and verify the required prior decision before acting. Never infer approval from a role's return or a checkpoint.
- Follow the full-workflow handoff boundary: delegate only authorized analysis/review with verified isolation; otherwise perform the role in the main session and state the limitation. The main agent alone writes project/workflow records and asks decision questions. Reconcile returned evidence and actual before/after state before any gate or report.
- Preserve each role's defined responsibility. The implementer performs its two task self-reviews; the reviewer does not replace them. Keep task and stage decisions separate from role completion. Under `GIT-01 v1`, do not prompt for staging, commit, or push after a task or stage acceptance; perform a Git action only on an explicit owner request naming its scope.
- When FULL implementation-stage acceptance triggers the independent review offer, route the packet through the existing review stage and reconcile reports in the main session. Never auto-dispatch a manual choice or advance a gate on stale or mismatched evidence.
