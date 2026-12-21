# Architecture / design: agent workflow / token efficiency

Document state: proposed change design, not implemented.

## Context and requirements

The current entry file `AGENTS.md` is read for every new task and contains both general rules and detailed full-workflow procedures. Existing roles and skills already provide some stage-specific loading, but the entry file and orchestrator repeat several detailed rules. The feature catalog supports discovery but currently assumes an accessible index without an explicit scalable lookup procedure.

The confirmed requirements and grilling are in `requirements.md` and `grilling.md`; the user approved the grilling gate. Preserve every existing full-workflow stage, task and stage gate, grilling, checkpoint and permission rule; preserve existing records and history in full.

## Acceptance criteria and assumptions

- [ ] Measure before/after for defined equivalent light and full-workflow scenarios, including every instruction file actually required by those scenarios; report scope and limitations, without a fixed improvement threshold.
- [ ] Prefer comparable actual-task token measurements when available; otherwise disclose that static proxies do not prove token savings.
- [ ] Retain compact catalog entries with name, capability description and details link; support targeted lookup in a large catalog, broadening or asking if uncertain.
- [ ] Preserve process, gates, recovery, mode and authorization boundaries, existing catalogs, historical records and checkpoint history.
- [ ] Check static contracts and available agent scenarios, including matching/missing/stale entries and pending approvals. Report unavailable live scenarios rather than claiming success.
- Assumption: a client can read referenced files on demand. Discovery differs between clients; this is not yet demonstrated and failures must be surfaced.

## Options considered

- **Compact entry point with explicit, selectively loaded procedures:** retain universally necessary routing and safety rules at entry, load mode/stage procedures and supporting evidence when needed. Improves opportunity for smaller context while preserving the original process; depends on reliable reference following.
- **Only shorten prose in the current entry file:** fewer files and lower discovery risk, but limited opportunity for conditional loading and potentially brittle compression of important rules.
- **Summarize or delete historical records:** may reduce stored documentation size but violates the user's requirement to retain history and checkpoints; rejected.

## Chosen solution

Keep `AGENTS.md` as the stable entry point. Retain the instruction precedence, mode-selection and resume routing, critical safety and authorization boundaries, and explicit paths to the rules needed for the chosen mode. Move detailed full-workflow stage, handoff, checkpoint and gate procedures into explicitly referenced workflow instructions, divided so an agent can load the relevant material without automatically loading every stage. Keep catalog initialization decisions and applicable light/full catalog rules accessible at the point they are needed. Do not rely on implicit skill discovery, an external service or a hidden platform-specific mechanism.

The orchestrator uses the saved `progress.md` to identify the current stage, its pending decision and required role/skill, then loads the relevant stage instructions and source records. A checkpoint is a pointer, not a substitute for source evidence: on missing, inconsistent or insufficient state, inspect relevant records and ask if uncertainty remains. Load full gate rules before exercising any gate; retain all task, stage and grilling reviews and explicit user decisions.

Use the existing project catalog and its conventions. Entries remain short: name, capability description and details link, with missing documentation and uncertainty flagged. For a large catalog, allow targeted search and selective reading of relevant portions or existing project partitions; if the search is ambiguous, incomplete or stale, expand it or ask. Do not infer that a feature is absent from a missing match. Do not create a duplicate catalog, migrate existing formats automatically, or create one after a refused initialization without separate permission.

Likely implementation surfaces: `AGENTS.md`, explicitly referenced workflow procedure files, `agents/orchestrator.md`, affected skills and catalog templates, `README.md` and installation/update guidance, and `tests/test_workflow.py`. Exact file names and task boundaries belong to planning. Existing task records and saved catalog decisions remain intact.

## Contracts and error handling

- A short entry file alone must not silently weaken rules: mode choice, initial catalog consent/refusal, security boundaries, approval gates, separate commit/push permission, resumption and state reconciliation remain mandatory.
- Referenced files must be discoverable via explicit paths; if a required file or source record is missing, inaccessible or inconsistent, report the issue and ask or stop instead of guessing or silently proceeding.
- Maintain project conventions and confidentiality, preserve unrelated files and surface failed writes. Old and partially updated installations may lack new files; do not claim compatibility without checking or suggest deleting historical records.
- Same-agent self-reviews must not be presented as independent reviews. Splitting instructions must not trigger unbounded delegation or automatically load all stages.

## Risks and verification

- More files could increase actual context if agents read everything or if a client preloads them. Compare equivalent observed reads and actual token statistics where available; otherwise measure explicit path bundles as a proxy and label the result.
- Before/after baselines currently include `AGENTS.md` (34,381 bytes), the entry/orchestrator/brainstorming bundle (41,611 bytes) and the entry/orchestrator/grilling bundle (42,145 bytes). The latter are stage snapshots, not the whole cost of a long workflow. Add a defined resume or multi-stage scenario and count its required context without double-counting assumptions.
- Expand contract tests to verify explicit references, mode routing, gate and recovery invariants, catalog permission and lookup boundaries and missing-file handling; existing tests may require updating when rules move. Do not weaken them merely to pass.
- Exercise agent scenarios where available: relevant entry discovery, missing/stale entries, incomplete context and pending approval, light/full/test mode boundaries. Record actual observed reads and behavior; if unavailable, disclose it. No actual token savings or live compliance is yet established.

## Deployment and open decisions

- Update copying and upgrade documentation as necessary so all referenced files are installed together, without overwriting project-specific instructions or catalogs. Existing copies change only through deliberate update.
- Rollback must preserve project feature catalogs, decisions and all existing change history; no automatic deletion.
- User refused this project's initial catalog analysis; maintain the refusal and do not create a catalog as a side effect of this change.

## Resume checkpoint

- Pending question: none.
- Next action: Prepare the implementation plan; architecture approval does not authorize implementation or a commit.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Same agent reviewed requirements and proposed design against the approved grilling: both workloads, existing full gates and history, catalog discovery and refusal, fallback to source records and the measurement approach are represented. No blocking design finding identified. Limitation: this is a proposed design, not evidence of agent behavior or actual savings. | Same agent separately checked missing instruction files, incompatible installed copies, stale catalog entries, pending approvals, write failures, unauthorized actions, moving instead of reducing loaded context and incomplete telemetry. No additional blocking finding identified; live testing and actual measurement availability remain uncertain. | User approved the design and transition to planning; both reviews were performed by the same agent. |
