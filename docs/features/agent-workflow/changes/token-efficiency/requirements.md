# Requirements: agent workflow / token efficiency

## Initial input and baseline understanding

- Original user input: "czy obecny uklad jes toptymalny pod wzglemdem wydajnoci do zuzywania tokenow?" followed by "zoptymalizujmy".
- Initial understanding: Reduce token consumption when agents use the workflow while preserving the agreed process and gates.
- Initial assumptions and open points: Which workloads to optimize, how to measure improvement, and which behaviors must remain unchanged are not yet agreed. File size alone does not measure token use.

## Goal and context

Reduce the token cost of using the workflow without compromising agreed behavior. Current feature context is in `docs/features/agent-workflow/architecture.md` and the workflow instructions in `AGENTS.md`.

## Scope

- In scope: Token efficiency of the existing agent workflow, including orchestrator routing, the feature catalog and other instructions such as `AGENTS.md` where analysis justifies changes.
- Out of scope: Not yet agreed.

## Requirements and acceptance criteria

- [ ] Preserve the full process and its gates, as selected by the user; precise invariants and verification remain to be agreed.
- [ ] Improve token efficiency for both simple-task startup and long full-workflow tasks. Prefer before/after actual-task token measurements when available; if reliable measurements are unavailable, use intermediate measurements and explicitly state that token savings are unproven.
- [ ] Report before/after measurements without a fixed percentage threshold, including all instructions required by each equivalent measured scenario.
- [ ] Preserve existing change history and checkpoints in full; reduce unnecessary context loading instead of deleting or shortening historical records.
- [ ] Check relevant static contracts and agent scenarios for feature recognition, absent or stale catalog information, and resumption with pending approvals; if agent scenarios cannot be executed, explicitly report the limitation.
- [ ] Keep a feature-catalog entry concise: feature name, a short description of its capabilities and a link to details; it should support initial recognition rather than replace inspection of relevant evidence.
- [ ] If compact context cannot establish the next step or pending approval, inspect relevant source records; if uncertainty remains, ask the user instead of guessing.
- [ ] For a large catalog, find relevant portions without always loading the entire index; broaden the search or ask when the result is uncertain, and do not infer nonexistence from a missing match.

## Constraints and dependencies

- The user selected full workflow and asked to preserve its process and gates.
- Respect existing project instructions and preserve unrelated work.

## Assumptions and open questions

- No project feature catalog or saved initialization decision was found at the default locations. No conclusion about feature coverage follows from its absence.
- Initial project-wide catalog analysis was declined; feature coverage remains unknown.

## Confirmed decisions

- User selected full workflow with the full process and gates preserved.
- User declined initial project-wide catalog analysis. Continue without creating a catalog or automatically proposing analysis again; the decision is saved separately.
- User selected both simple-task startup and long full-workflow tasks as optimization priorities.
- User prefers comparing actual tasks before and after the optimization when token measurement is available.
- If reliable measurements for comparable tasks are unavailable, user permits completion based on intermediate measurements with the absence of demonstrated token savings clearly disclosed.
- User wants a baseline measured before a realistic quantitative improvement target is proposed; no target has yet been agreed.
- User suggests using the orchestrator to avoid loading unnecessary documentation and keeping the feature catalog small and efficient. Whether documentation loading is the main measured cost remains an unverified hypothesis.
- User requires preserving change history and checkpoints in full while optimizing the context the agent loads.
- User permits changes to `AGENTS.md` and other workflow instructions where analysis justifies them, without changing the agreed process.
- User asks whether the feature index should describe enough of each feature for initial recognition and whether tests should assess that. The desired detail and test approach require clarification; catalog entries must not be treated as proof of current behavior without supporting evidence.
- User accepted static contracts and agent scenarios covering feature recognition, missing or stale catalog information, and resumption/approval gates, with unavailable agent scenarios disclosed explicitly rather than blocking completion.
- User selected feature name, short description of capabilities and link to details as the entry contents.
- User declined a fixed percentage target and asked for before/after comparison instead.
- User chose source-record inspection when compact context is insufficient; if uncertainty remains, the agent must ask rather than infer a next step or approval.
- For a large feature catalog, user chose targeted lookup with broader searching or a question when uncertain.

## Baseline evidence

- Measured UTF-8 bytes from the current workflow files before optimization: light entry `AGENTS.md` 34,381 bytes; full entry plus orchestrator plus brainstorming skill 41,611 bytes; full entry plus orchestrator plus grilling skill 42,145 bytes.
- A representative full review-resumption bundle totals 47,104 bytes: `AGENTS.md` 34,381, orchestrator 3,398, review skill 2,107, the completed feature-catalog change's `progress.md` 2,090 and its `review.md` 5,128 bytes. These particular saved records are an example, not a requirement to reread all history.
- These are defined static file bundles, not observed agent reads, token counts, whole-conversation costs or a measurement of every full-workflow stage. A populated feature catalog was not available; its size cannot be inferred from its 679-byte template.
- Any before/after comparison must account for all replacement instructions actually required by the equivalent scenario, not merely a shortened entry file.

## Topic checkpoints

| Topic | Status: `active` / `resolved` / `unresolved` | Outcome and confirmed facts/decisions | Assumptions, options, open questions | Next action |
| --- | --- | --- | --- | --- |
| Initial project catalog analysis | resolved | User declined the initial analysis; no catalog was created. The existing `agent-workflow` architecture and instructions relate directly to this change. Refusal is recorded in `docs/features/.feature-catalog-state.md`. | Project-wide feature coverage remains unknown. | Continue the original task without catalog analysis. |
| Optimization priority | resolved | User prioritized both simple-task startup and long full-workflow tasks. | Measurement remains to be decided. | Define how to evaluate improvement. |
| Measurement and acceptance | resolved | User prefers actual-task comparison, permits disclosed intermediate measurements if unavailable, and wants the baseline measured before proposing a numerical target. | Measurement availability and the numerical target remain open for the design and validation work. | Establish how to verify workflow behavior is preserved. |
| Behavioral preservation | resolved | User accepted static contracts and agent scenarios for recognition, missing/stale information, and recovery/gates; unavailable scenarios must be reported. | Specific test fixtures and execution depend on available tooling. | Clarify expected feature-catalog entry contents. |
| Documentation and catalog focus | resolved | User suggests orchestrator routing and a small, efficient feature catalog; history and checkpoints stay intact. Changes may also cover `AGENTS.md` and other instructions where justified, without changing the process. | The main source of token consumption is not yet measured. | Return to behavioral verification. |
| Catalog entry detail | resolved | User selected feature name, a short description of capabilities and a link to details; the entry supports initial recognition. | The agent must still examine relevant evidence before making changes; missing documentation and uncertainty remain explicit under existing rules. | Measure a baseline before proposing a numerical target. |
| Baseline and target | resolved | Measured defined static bundles; user requested before/after comparison without a fixed threshold. Include all instructions required by equivalent scenarios. | Real-task token statistics and actual reads are unmeasured; the initial bundles do not cover the entire long workflow. | Evaluate the wider workload during grilling, design and verification. |

## Resume checkpoint

- Pending question: none.
- Next action: Begin grilling of the confirmed requirements, challenging routing, recovery and measurement assumptions.
