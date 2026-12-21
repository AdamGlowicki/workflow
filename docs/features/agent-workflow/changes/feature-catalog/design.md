# Architecture / design: agent workflow / feature catalog

Document state: proposed change design; revalidated against the clarified test-mode and revised verification requirements.

## Context and requirements

The workflow keeps feature documentation under project-specific locations, normally `docs/features/<feature>/architecture.md`. The requirements and grilling are in `requirements.md` and `grilling.md`; the revised grilling gate was approved after round 4.

## Acceptance criteria and assumptions

- [ ] Discover relevant existing entries and compare accessible code and documentation; ask if the mapping is unclear. Statically check instructions for both matching-entry and missing/incomplete-catalog cases; actual behavior remains unverified until later testing.
- [ ] Reuse an existing catalog when present. At the first light/full task, offer initial analysis when there is no prior initialization decision, whether or not a catalog already exists. Respect approval, durable refusal, interruption recovery and test-mode exclusion.
- [ ] Maintain current entries only from verified behavior, flag unverified changes, and remove confirmed deleted features without deleting historical records.
- [ ] Verify instruction contracts statically and record actual evidence and limitations. The user plans to test actual agent behavior later in a production project, not as a completion prerequisite.
- Current light mode skips feature records; an explicit index/state exception is required. Test mode remains unchanged.

## Options considered

- **Project feature index plus separate initialization state:** lightweight Markdown, discoverable and maintainable with project files; instructions remain dependent on agent compliance.
- **Only per-feature architecture documents:** avoids another document but requires searching and reading many documents before recognizing existing capabilities, so it does not meet the overview goal.
- **Automatically generated index:** could reduce manual maintenance but would require project-specific tooling and cannot reliably infer feature boundaries or semantics across arbitrary projects.

## Chosen solution

Propose a concise project-level index, defaulting to `docs/features/README.md` only where the project does not already have a feature catalog and that path is available. Entries contain a name, brief purpose and a link to detailed documentation when it exists; unavailable documentation and uncertain details are explicitly marked. Reuse an existing project catalog and its conventions rather than creating a parallel index. If the default path has unrelated content or the catalog location is ambiguous, ask rather than overwrite or create a competing copy.

The workflow checks the available index before a feature change, looks at relevant documentation and code, and asks when feature mapping is unclear. After a verified change, it updates the affected entry; verified removals leave the active index while existing history is preserved. Unverified changes are not presented as confirmed and are reported.

At the first light/full task, identify any existing catalog and the saved initialization decision, then offer a project-wide initial analysis if no prior decision exists. An existing catalog is reused, not replaced. Do not start analysis without approval. Use project-established state conventions if available; otherwise propose `docs/features/.feature-catalog-state.md` as project-scoped state, separate from the catalog. If this path contains unrelated data, preserve it and ask for an appropriate location.

The state records the initialization decision (`declined`, `in progress`, or `complete`), catalog location if known, examined and unexamined areas, uncertainties and next action as applicable. On refusal, save only the decision without creating an index; do not re-propose automatically, but allow a later user request. On approval, mark the catalog and state incomplete before partial work can be mistaken for a full inventory; checkpoint coverage and next action as the scan progresses and resume from saved evidence. Mark complete only once the agreed scope was examined; explain access gaps and do not claim perfect discovery. If an existing catalog's format cannot show partial status without violating project conventions, ask before changing it.

This behavior changes light mode deliberately: reading and maintaining the feature index and saving initialization state are exceptions to its current prohibition on feature records. Full-workflow gates and per-change artifacts remain distinct from the index. Test mode neither proposes initialization nor writes catalog state; defer the offer to the first light/full task.

Likely integration points are `AGENTS.md` for mode and cross-stage rules, the orchestrator and relevant brainstorming/verification instructions for discovery and maintenance, templates for the index and its state, `README.md` and workflow documentation for usage, and `tests/test_workflow.py` for cross-file contracts. Final file choices belong to planning; these are not implemented changes.

## Contracts and error handling

- Never infer catalog completeness from a missing file or an interrupted analysis. Compare conflicting sources and report uncertainty; do not invent entries or turn unverified changes into confirmed facts.
- Respect project conventions, existing documentation and permissions. If an existing index cannot satisfy the agreed entry requirements without violating its conventions, ask rather than overwrite or create a competing copy.
- Avoid secrets in the index or checkpoints. Surface read/write failures and preserve any existing content; a failed write is not a successful checkpoint.
- If refusal state cannot be saved, report that persistence failed, honor the refusal during the current conversation and do not claim it will be remembered in a later one. If recovery state is unavailable or inconsistent, report uncertainty and ask instead of inventing progress.
- Project rules may restrict a state path or saving metadata; do not bypass them. If no approved writable location exists, report the limitation and do not claim durable recovery.

## Risks and verification

- No live agent-behavior test has been run. The user explicitly changed the earlier requirement to allow completion after static verification and plans to test behavior later in a production project.
- Static contract checks can test the instructions and templates, not actual compliance in another conversation.
- A persistent refusal and resumable analysis require an explicit, recoverable state location; a decision cannot be inferred merely from the absence of an index.
- Check mode behavior, initial approval/refusal, persistent refusal, interrupted scan, existing catalog reuse, matched/missing entries and verified/unverified updates with focused static contracts. These do not replace live scenarios; record live behavior as unverified, not passed.

## Deployment and open decisions

- Installation updates the reusable workflow instructions and templates; existing projects may already have their own index and must not be overwritten. No automatic migration or analysis without approval.
- Test-mode initialization is deferred by explicit user decision; no QA write permission is added. A prior "first workflow use" requirement was clarified accordingly and retained in requirements history.
- No migration of existing catalogs is automatic. Rollback removes the new workflow instructions while preserving project catalogs and saved state for explicit project-level decisions.

## Resume checkpoint

- Pending question: none.
- Next action: Revalidate planning against the revised acceptance criterion.

## Architecture review finding

- **A1 — inconsistent initialization trigger, medium; resolved in round 2:** the acceptance-criteria section formerly said to reuse an existing catalog **otherwise** offer initial analysis, while the chosen solution offered analysis whenever no prior decision exists. Both now require an offer in the absence of a prior initialization decision, whether or not a catalog exists, while reusing any existing catalog.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Same agent reviewed requirements and proposed design for coverage of catalog contents, consent, reuse, light/test modes, updates, interruption, recovery and fresh-conversation acceptance. Found A1: the proposed initialization trigger is internally inconsistent. Limitation: this is a design review, not runtime verification. | Same agent separately checked collision and write-failure handling, partial coverage, missing documentation, unverified changes, confidentiality and compatibility with the current static test contracts. No additional blocking finding identified; live test capability remains unverified. | User authorized fixing A1 and repeating both reviews. No independent reviewer was used. |
| 2 | Same agent rechecked the corrected initialization rule against requirements, approved grilling and the complete design: existing catalogs are reused and the initial analysis is offered absent a previous decision. No remaining blocking finding identified. Limitation: implementation and test evidence do not yet exist. | Same agent separately rechecked first test-mode use, first light/full use with and without a catalog, refusal persistence, partial scans, path conflicts, save failures and required live verification. No additional blocking finding identified; actual cross-conversation behavior and live-test availability remain unverified. | User approved design and transition to planning. No independent reviewer was used; the live test remains required. |
| 3 | Same agent reviewed the revised acceptance criterion against the user's explicit decision, updated requirements and approved grilling: static verification is required before completion; later live testing is not a completion prerequisite. No design behavior changes or additional finding identified. Limitation: no runtime behavior has been verified. | Same agent separately checked that the design does not present static contracts as proof of agent compliance, preserves the deferred production-test risk and keeps initial consent, refusal, recovery and mode boundaries unchanged. No additional finding identified. | User approved the revised architecture stage and transition to planning; both reviews were performed by the same agent. |
