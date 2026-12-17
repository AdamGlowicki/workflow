# Verification: agent workflow / brainstorm topic checkpoints

## Acceptance evidence

| Criterion | Check and expected result | Actual result and evidence | Status or limitation |
| --- | --- | --- | --- |
| Preserve original user input, initial understanding, and assumptions before the first question | Inspect `templates/requirements.md`, `skills/brainstorming/SKILL.md`, and `AGENTS.md`; confirm separate fields and required timing | The template has distinct input, understanding, and assumptions fields; skill and `AGENTS.md` require them before the first question. Contract test checks the fields. | Verified at instruction/template level; runtime use not observed. |
| Announce topic start and closure and persist a checkpoint before moving on | Inspect skill, orchestrator instructions, and templates; run contract tests | Topic start/closure announcements and persistence rules are explicit; `progress.md` and topic table contain the state fields. `python3 tests/test_workflow.py`: 15 tests passed. | Static contract verified; live communication behavior unverified. |
| Record active, resolved, and unresolved state and preserve the resume point | Inspect templates and resumption instructions; validate that unresolved topics remain unresolved | Requirements template defines the three states and same-row updates; skill and `AGENTS.md` require saved-notes-only resumption and unresolved handling. Record consistency check passed. | Verified at documentation level; no fresh-conversation resume test. |
| Add static contract coverage without changing existing workflow gates | Run the complete workflow suite and inspect related gate instructions | `python3 tests/test_workflow.py`: 15 tests passed. Existing stage/task/commit rules remain present; no gate changes were in scope. | Verified statically. |
| Document the runtime limitation | Inspect README and feature architecture | Both state that instructions/tests do not enforce behavior and that information newer than the last checkpoint may be lost. | Verified. |

## Checks, risks, and blockers

- `python3 tests/test_workflow.py` from `my-agent-workflow/`: passed, 15 tests.
- `git diff --check`: passed for tracked diffs. Change-record formatting and active-stage consistency checks passed separately, including the untracked review record.
- Commit `f2a2fa9` contains the approved T1 workflow and task records. The review and verification records are subsequent gate checkpoints and remain uncommitted.
- No fresh-conversation behavioral test was performed, by user decision. Static evidence does not establish that an agent will announce or save topic boundaries in a live conversation.
- No application code, external services, deployment, or push was involved.

## Resume checkpoint

- Pending question: none
- Next action: none; user approved completion with live behavior left unverified.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Acceptance alignment: mapped the recorded evidence to each criterion and the approved scope. Initial-input fields, topic announcement/checkpoint instructions, status/resumption fields, README limitation, and the 15-test result are supported by the referenced records. No omitted criterion at the instruction/template level. Limitation: live behavior remains unverified. | Defect/risk/evidence review: rechecked the static-vs-runtime distinction, final test result, record consistency, architecture snapshot, and uncommitted gate records. No unsupported claim or blocking issue found. The workflow remains instruction-driven, not enforced. | User approved completion, accepting that live behavior remains unverified. |
