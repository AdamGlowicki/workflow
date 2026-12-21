# Verification: agent workflow / feature catalog

## Acceptance evidence

| Criterion | Check and expected result | Actual result and evidence | Status or limitation |
| --- | --- | --- | --- |
| Concise overview, links, missing documentation and uncertainty; user-facing features and significant technical capabilities | Inspect catalog instructions and template; static catalog contract passes | `AGENTS.md`, `templates/feature-catalog.md`, and `test_feature_catalog_discovery_maintenance_and_templates`; suite passed | Instruction contract checked; actual catalog population unverified |
| Consult relevant entries and accessible evidence before feature changes; ask on ambiguous mapping; disclose absent or incomplete coverage | Inspect instructions and brainstorming integration; static catalog contract passes; exercise matching and missing/incomplete scenarios in fresh conversation | Instructions and static contract present; live scenarios not yet run | Unverified live behavior |
| Cover existing and new features; examine documentation and code with uncertainty marked | Inspect initialization and maintenance instructions and catalog template; live initialization and update scenarios | Instructions and template present; live scenarios not yet run | Unverified live behavior |
| First light/full offer and approval; no proposal or state write in test mode | Inspect mode and initialization instructions; run static mode contract and live mode scenarios | Static contract passed after V1 fix; test-mode catalog modification now requires a separate specific user instruction. Live scenarios not yet run | Static instruction contract checked; live behavior unverified |
| Refusal: continue, disclose missing catalog, persist decision, no automatic re-offer or partial catalog without separate approval | Inspect refusal and persistence instructions and state template; run static contract and live cross-conversation refusal scenario | Static contract passed; live scenario not yet run | Unverified live behavior |
| Interrupted approved analysis: save and resume progress, mark catalog incomplete; reuse existing catalog | Inspect initialization and recovery instructions and templates; run static contract and live interruption/reuse scenarios | Static contract passed; live scenarios not yet run | Unverified live behavior |
| On conflicting sources inspect evidence and correct only established behavior | Inspect discovery and conflict instructions; run static contract and live scenario | Static contract passed; live scenario not yet run | Unverified live behavior |
| Maintain verified changes; mark and report unverified changes; remove confirmed deletions and preserve history | Inspect instructions, skills, template and static contracts; exercise verified/unverified updates live | Static contracts passed, including R2's persistent warning; live scenarios not yet run | Unverified live behavior |
| Static checks before completion; later user-run production behavior test | Run suite and whitespace checks; document the deferred live test without claiming it passed | Static suite and whitespace checks passed; live test not run | Static criterion checked; live behavior unverified and explicitly accepted by the user |

## Checks, risks, and blockers

- `python3 tests/test_workflow.py`: 22 tests passed, exit 0.
- `git diff --check`: exit 0; explicit checks found no trailing whitespace or missing final newlines in new templates and current change records.
- Static tests check instruction text and templates, not real agent compliance.
- The focused mode, initialization and unverified-change contracts also passed (`python3 tests/test_workflow.py WorkflowContractTests.test_test_mode_contract WorkflowContractTests.test_feature_catalog_mode_and_initialization_contract WorkflowContractTests.test_feature_catalog_unverified_change_is_persistently_marked`, exit 0). They check for phrases, not the combined mode-dependent behavior.
- After the V1 fix and renewed review, reran `python3 tests/test_workflow.py`: 22 tests passed, exit 0. `git diff --check` and explicit new-file whitespace/final-newline checks also passed. Reviewed initialization, refusal, partial recovery, discovery, maintenance, deletion and mode contracts statically; no further static finding identified.
- After acceptance-criterion revalidation and the architecture snapshot update, reran `python3 tests/test_workflow.py`: 22 tests passed, exit 0; `git diff --check` and the explicit new-file whitespace/final-newline checks passed.
- No project feature catalog was found under `docs/`; no catalog was created as part of this verification. This absence is not evidence that no features exist.
- The fresh-conversation test has not run. The user asked to skip it for now, focus on static analysis and verify behavior later in a production project. No live behavior or production validation is claimed. This defers the previously required live evidence; it does not establish that the agent complies.
- User subsequently explicitly changed the completion criterion: complete this change after static verification and defer the agent-behavior test to the user's later production-project use. This accepts the lack of live evidence; it is not a passed test.
- A synthetic, ignored test project was prepared but not run; its temporary files were removed after the user deferred live testing.
- Updated `docs/features/agent-workflow/architecture.md` to describe the statically verified instruction contract and explicitly disclose the unperformed live test; it does not claim agent compliance.

## Static analysis finding

- **V1 — medium: catalog maintenance is not scoped out of test mode.** `AGENTS.md:29` directs agents to update existing catalog documentation after verification or mark unverified changes, without restricting that instruction to light/full mode. `skills/qa-testing/SKILL.md:8` separately prohibits changing documentation in test mode without a specific user instruction. When QA examines a changed feature, these instructions can conflict; the agent may be unsure whether to modify the catalog. `tests/test_workflow.py:398-417` checks only that test mode does not propose initialization or write state, so it passes despite the ambiguity. No actual unauthorized write has been observed. Scope catalog maintenance to light/full mode and explicitly preserve QA's separate permission rule, with a matching static contract.
- Decision: User authorized fixing V1 and rechecking it. The live test remains deferred.
- Follow-up: T1 now scopes automatic catalog maintenance to light/full and states the test-mode permission boundary; focused static assertions were added. V1 is resolved at the instruction-contract level; the renewed task, implementation and review gates were approved.

## Resume checkpoint

- Pending question: none.
- Next action: None for this change; the user plans to test actual agent behavior later in a production project.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Same agent checked static evidence against the approved requirements, plan, templates and mode instructions. Found V1: catalog updates are not explicitly scoped to light/full and conflict with QA's read-only rule. Static checks do not prove execution. | Same agent separately checked initialization, refusal, interruption, existing indexes, unverified entries, deletion and test coverage. No additional finding identified; live testing was deferred by the user and cannot be claimed as performed. | User authorized fixing V1 and repeating affected checks. Both reviews were performed by the same agent; no independent reviewer was used. |
| 2 | Same agent checked the final static evidence against the revised, approved requirements, design and plan, including V1's fix and the architecture snapshot. All 22 static tests and whitespace checks passed; no further finding identified. Limitation: this checks instruction contracts, not actual agent behavior. | Same agent separately checked consent and refusal, partial recovery, existing-catalog reuse, test-mode restrictions, unverified entries, deleted-feature history, missing catalog reporting and the deferred live test. No additional finding identified; the user explicitly accepted completion without live-test evidence and plans later production testing. | User approved completion after static verification with live behavior still unverified; both reviews were performed by the same agent, not independent reviewers. |
