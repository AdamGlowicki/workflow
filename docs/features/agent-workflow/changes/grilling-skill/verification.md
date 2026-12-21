# Verification: agent workflow / grilling skill

## Acceptance evidence

| Criterion | Check and expected result | Actual result and evidence | Status or limitation |
| --- | --- | --- | --- |
| Mandatory grilling and separate user gate before design | Inspect instructions, routing, role and workflow diagram | `AGENTS.md`, architect and orchestrator roles, skill and diagram specify grilling between discovery and design with a separate user gate | Verified statically |
| Eight categories and minimum concrete analysis | Inspect the skill and template; run workflow contracts | All eight categories and concrete question/scenario, counterexample/edge case and result are present in `skills/grilling/SKILL.md` and `templates/grilling.md`; contract suite passed | Verified statically |
| Recoverable per-question checkpoints and blockers | Inspect skill, template and progress instructions; run workflow contracts | Instructions specify checkpoints before questions, after answers, at category changes and pauses; the template and progress pointer include recovery fields; blocker and approval contracts are checked | Verified statically; actual writes depend on agent behavior |
| Existing gates and modes remain intact | Run regression contracts and inspect scope | `python3 tests/test_workflow.py`: 18/18 passed, exit 0; existing mode, stage and task gate contracts remain covered | Verified statically |
| Agent follows the process in a live conversation | Observe an actual conversation | Not run | Unverified; static tests cannot prove runtime behavior |

## Checks, risks, and blockers

- `python3 tests/test_workflow.py`: 18/18 passed, exit 0, after the feature architecture update.
- `git diff --check`: passed for tracked changes. A separate check found no trailing whitespace or missing final newlines in untracked files.
- The feature architecture now describes the implemented instruction contract and explicitly distinguishes it from live agent compliance.
- No commit was made. Runtime behavior in a fresh conversation has not been verified.

## Resume checkpoint

- Pending question: none.
- Next action: none for this change; live behavior can be checked separately in a fresh conversation.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Acceptance and evidence review: mapped the implemented instruction and template contracts to the agreed criteria, inspected the updated architecture and recorded the fresh 18-test result. No missing static criterion found. | Risk and limitation review: checked explicit user gates, unresolved blockers, persisted checkpoint fields, existing modes and the distinction between static evidence and untested runtime behavior. No additional finding. Both reviews were performed by the same agent. | User approved completion with the explicit limitation that live behavior in a fresh conversation was not tested. No commit was made. |
