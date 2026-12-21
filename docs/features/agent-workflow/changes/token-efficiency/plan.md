# Change plan: agent workflow / token efficiency

## Goal and references

Reduce unnecessary context for light and full workflows using the approved design while preserving all gates, history, permissions and catalog decisions. References: `requirements.md`, `grilling.md`, `design.md`, and `docs/features/agent-workflow/architecture.md`.

## Tasks

### T1. Introduce progressive workflow routing

- Outcome: The stable entry point explicitly routes to only the mode and stage procedures needed, with the original workflow rules preserved in discoverable instructions.
- Inputs: Approved design and current `AGENTS.md`, roles, skills, installation guidance and static contracts.
- Files: `AGENTS.md`, new explicitly referenced procedure files as needed, `agents/orchestrator.md`, affected skills, `README.md`, relevant `new-project-config/` guidance, `tests/test_workflow.py`, and current change records. Do not update the verified architecture snapshot before final verification.
- Dependencies: None.
- Steps:
  1. Inventory existing instructions and their invariants, paths and dependents; define mode, stage and recovery routing and test the required references and gate boundaries.
  2. First add focused static contracts for explicit progressive loading, missing files, stage and mode routing, approvals and recovery. Confirm a meaningful initial failure where feasible.
  3. Refactor the entry point, stage procedures and orchestrator together. Preserve all substantive rules, distinguish same-agent from delegated work, and require source inspection and a question when a next step or approval cannot be established.
  4. Update affected skills, tests and installation/update guidance to refer to the actual authoritative rules. Check all referenced files and preserve installed-project and user-specific data.
- Verification: Run `python3 tests/test_workflow.py`, `git diff --check` and explicit checks for untracked/new files; inspect instruction reference resolution and the old-to-new invariant map. All applicable checks must pass. Static checks do not prove live agent compliance.

### T2. Make catalog lookup efficient and safe

- Outcome: Catalog instructions retain concise entries and support targeted lookup in large indexes with expansion or user clarification when uncertain, without creating or migrating catalogs automatically.
- Inputs: Approved design, existing catalog instructions/templates and T1's routing.
- Files: The authoritative catalog instructions and their references, relevant catalog template, skills, README, `tests/test_workflow.py`, and current change records.
- Dependencies: T1, because the authoritative instruction locations and routing must be established first.
- Steps:
  1. Add focused static contracts for selective lookup, uncertainty and incomplete coverage, existing catalogs, refusal and mode boundaries; demonstrate a meaningful failure where feasible.
  2. Update the catalog instructions and any applicable templates and integrations. Keep names, concise capability descriptions and documentation links; preserve verification, uncertainty, missing-documentation and history rules.
  3. Do not perform project-wide analysis or create this project's catalog after the user's refusal; preserve its saved decision.
- Verification: Run `python3 tests/test_workflow.py`, `git diff --check` and explicit checks for new files. Review matching, missing, stale and large-catalog cases against instructions. Static checks do not prove behavior.

## Verification and measurement

- Before implementation, baseline proxy bundles are recorded in `requirements.md`: 34,381-byte light entry; 41,611-byte full entry/orchestrator/brainstorming; 42,145-byte full entry/orchestrator/grilling; and 47,104-byte representative review-resumption bundle, including the named historical documents. They are static file sizes, not observed reads or tokens.
- After T1 and T2, compare equivalent defined scenarios and count all required replacement instructions and the same project records. For the long workflow, also document how shared context or repeated reads are counted; do not assume caching behavior.
- If comparable actual-task token stats and a permitted agent runner are available, record the before/after setups, observed input/output and cached token metrics when provided. Otherwise report them unavailable; byte or word counts are proxies and do not prove actual token savings. Do not send project data to external systems.
- Exercise available safe agent scenarios for a relevant entry, absent/incomplete or stale catalog, uncertain routing, pending approval and mode separation; if an agent runner is unavailable, record that explicitly. Never claim these scenarios passed without execution.
- Final verification reruns relevant tests, maps requirements to evidence, checks relevant installed-file references and updates the feature architecture only to describe the statically verified state and actual live-test limitations.

## Risks and decisions

- Progressive loading depends on clients following explicit references; missing or partial installations must be reported, not silently bypassed.
- Moving prose without reducing all required scenario reads is not an improvement. No fixed numerical threshold was requested; preserve equivalent rule coverage over shrinking size.
- The task, implementation, review and verification gates retain their two reviews and user decisions. Each completed task has a separate commit decision; no commit or push is implied.
- Existing project catalogs and historical records remain unchanged; this project's initial catalog analysis was declined.

## Completion criteria

- [ ] T1 preserves mode selection, routing, full gates, permissions, recovery and project installation behavior; check static contracts and available agent scenarios.
- [ ] T2 preserves catalog consent, reuse, lookup, maintenance and uncertainty rules and supports a growing catalog; check static contracts and available agent scenarios.
- [ ] Both tasks preserve history and checkpoint recovery; inspect actual changes and recovery scenarios.
- [ ] Final verification reports equivalent before/after light, full and review-resumption measurements, actual token statistics if available, and every limitation.

## Resume checkpoint

- Pending question: none.
- Next action: Start T1; plan approval does not approve any task gate, stage gate or commit.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Same agent checked both tasks, dependency and completion criteria against the approved design and requirements. They cover progressive loading, catalog scaling, retained process and history, installation, and comparable before/after evidence. No blocking planning finding identified. Limitation: actual implementation and measurements are not yet available. | Same agent separately checked missing references, partial installations, mode and gate boundaries, refusal, stale catalog entries, recovery, security, independent approvals and unavailable telemetry or agent scenarios. No additional blocking finding identified; live compliance and token savings remain unverified. | User approved the plan and T1; both reviews were performed by the same agent. |
