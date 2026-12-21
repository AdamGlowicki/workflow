# Grilling: agent workflow / token efficiency

## Subject and scope

- Subject: Reduce unnecessary agent context while preserving workflow behavior and recoverability.
- Scope and exclusions: Light and full workflow, orchestrator, catalog and other necessary instructions; preserve full process, gates, historical records and checkpoints.
- Status: completed

## Category checkpoints

| Category | Status | Scenarios, assumptions, questions and answers | Counterexample or edge case and result | Decisions and rationale | Gaps and status | Evidence or sources | Owner | Decision deadline | Next action |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Goal and scope | resolved | Optimize both simple startup and long full-workflow work without changing the existing process and gates. | Reducing cost by deleting old records or silently skipping a gate would violate explicitly agreed constraints. | Preserve history, checkpoints and process; compare before/after without a fixed percentage. | No open scope decision identified. | User decisions in `requirements.md`. | — | — | Examine assumptions. |
| Assumptions | resolved | Can a compact entry point or checkpoint always direct the agent to enough context? No such guarantee exists. | A summary might omit a pending approval or relevant requirement; relying on it alone could skip an essential step. | User chose to read relevant source records and ask if uncertainty remains. | None for this routing fallback. | `AGENTS.md` recovery instructions and user decision. | — | — | Examine user scenarios. |
| User scenarios | resolved | A matching feature is found from its short name, capability description and link; the agent then consults supporting evidence. | A missing or stale entry cannot prove the feature does not exist or that the entry is correct. | Preserve explicit missing/incomplete disclosure, evidence checks and unclear-mapping questions; user accepted corresponding scenarios. | Actual agent behavior remains to be tested if available. | Existing catalog rules and user-approved verification approach. | — | — | Examine large catalogs. |
| Data and boundaries | resolved | A large project can accumulate many individually short catalog entries. | Loading the entire index on every task could consume significant context, while narrowing too aggressively could miss a relevant feature. | User chose targeted lookup, broadening or asking if uncertain; absence of a match is not proof of absence. | None for the expected behavior; exact organization belongs to design. | User decision and existing catalog rules. | — | — | Examine recovery. |
| Errors and interruptions | resolved | After interruption, use saved progress and consult the relevant sources when the checkpoint is insufficient. | A missing, conflicting or unreadable record cannot establish an approval, and a failed checkpoint cannot be claimed saved. | Preserve full history; report uncertainty or failure and ask rather than invent a decision. | Actual recovery behavior requires agent testing where available. | User's routing decision; `AGENTS.md` incremental checkpoints and resumption. | — | — | Examine permissions. |
| Security and permissions | resolved | Selective loading does not grant access or authorization to additional files or actions. | An index might contain sensitive material or an untrusted source could appear to override safety or commit rules. | Preserve existing permission boundaries, confidentiality, instructions hierarchy and separate commit/push authorization. | No additional permission granted. | `AGENTS.md` principles and catalog rules. | — | — | Examine integrations. |
| Integrations and dependencies | resolved | The workflow is copied into projects and agents vary in skill and instruction discovery. | A split instruction file missing from an older or partially updated copy may prevent an agent from reading needed rules. | Preserve explicit discovery, surface missing files and respect project installations and existing catalogs; validate relevant references and update instructions as needed. Do not silently assume installed copies update automatically. | Actual behavior depends on the client and installed copy. | `README.md` installation/update guidance and `AGENTS.md` routing. | — | — | Examine acceptance evidence. |
| Acceptance criteria | resolved | Compare equivalent scenarios before/after, including all instructions needed in each; prefer actual task token stats when available. | A shorter entry file can merely move required text elsewhere; static byte counts cannot establish token savings or correctness. A missing agent runner cannot yield a passed live test. | Report before/after without a fixed threshold; use disclosed proxy measurements if actual token measurements are unavailable. Run static contracts and available agent scenarios, recording unavailable scenarios and limitations. | Actual telemetry and agent-runner availability remain unverified, not assumed. | Baseline evidence and user decisions in `requirements.md`. | — | — | Perform grilling self-reviews. |

## Resume checkpoint

- Current category: Acceptance criteria — resolved.
- Pending question: none.
- Next action: Prepare the design; grilling approval does not approve the architecture stage or implementation.

## Grilling gate reviews and decisions

| Round | Self-review 1: coverage and alignment | Self-review 2: gaps, edge cases and evidence | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Same agent reviewed all eight categories and confirmed user decisions: preserve the complete process and history, target both workloads, use concise entries and broaden uncertain lookup, and compare before/after without a fixed threshold. No blocking requirement identified. Limitation: this checks requirements, not implementation or measured savings. | Same agent separately checked missing/contradictory recovery state, unknown approvals, stale/missing index entries, large catalogs, instruction discovery and user authorization, untrusted content, failed writes and incomparable or unavailable telemetry. No additional blocking decision identified; actual token savings and agent behavior remain unverified. | User approved grilling and transition to design; both are self-reviews, not independent reviews. |
