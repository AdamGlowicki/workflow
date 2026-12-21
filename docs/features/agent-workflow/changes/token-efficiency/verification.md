# Verification: agent workflow / token efficiency

## Acceptance evidence

| Criterion | Check and expected result | Actual result and evidence | Status or limitation |
| --- | --- | --- | --- |
| Preserve workflow, gates, recovery, consent and history | Static contracts, original-to-new section comparison and scoped review | `python3 tests/test_workflow.py`: 24 passed; moved procedural sections preserved apart from trailing blank lines; no existing historical records changed. Refusal remains recorded and no catalog was created. | Statically verified; runtime enforcement is not guaranteed. |
| Selective catalog lookup and concise entries | Static contracts and available synthetic scenarios | New lookup contract passes; template retains name, description and documentation columns. Synthetic agent traces cover matching, missing and stale entries. | Instructions and synthetic reasoning checked; no real catalog search or large-index benchmark was performed. |
| Compare light, full and resumed workloads | Equivalent static byte bundles and any available real token telemetry | Defined scenario and multi-snapshot measurements below include required replacement instructions. Comparable real-task token telemetry was unavailable; `copilot` CLI was not present. | Byte comparisons completed; actual token savings unverified. |
| Agent scenarios and pending approvals | Run available safe synthetic agent scenarios | A separate read-only agent inspected instructions and produced four traces: matching entry, missing match with partial coverage, stale entry versus code/docs, and T1 pending approval after a generic “continue”. The traces matched the expected decisions: corroborate, broaden/ask, investigate discrepancy, and ask before proceeding, respectively. | Synthetic inputs and self-reported next actions only: no actual catalog search, code changes, full conversation interruption, or production client was exercised. The response described the pending gate as blocked in ordinary language; it did not write or test the exact persisted status. |

## Static before/after measurements

UTF-8 byte totals, not observed reads or tokens. The baseline is `f5813b9`; the after state includes both tasks. These named bundles isolate the same inputs on both sides, adding the new gate file to the after review-gate scenario. The review records are the same historical feature-catalog records used as size fixtures, not a claim that their completed state was actually resumed.

| Defined bundle | Before | After | Change |
| --- | ---: | ---: | ---: |
| Light entry only | 34,381 | 9,787 | -24,594 (-71.53%) |
| Full entry + orchestrator + brainstorming | 41,611 | 37,106 | -4,505 (-10.83%) |
| Full entry + orchestrator + grilling | 42,145 | 37,600 | -4,545 (-10.78%) |
| Review-resumption sample at gate: entry + orchestrator + review skill + same progress and review records, plus new gate instructions | 47,104 | 48,894 | +1,790 (+3.80%) |

Expanded illustrative bundles also include the appropriate role, and for requirements startup the two creation templates. Each includes the same current refusal-state file as a hypothetical shared fixture on both sides, not an assertion that it existed before this change. Source code, user prompts and resulting change records are outside these illustrative bundles.

| Expanded bundle | Before | After | Change |
| --- | ---: | ---: | ---: |
| Requirements startup | 46,299 | 41,814 | -4,485 (-9.69%) |
| Grilling | 43,439 | 38,914 | -4,525 (-10.42%) |
| Review resumption at gate | 48,361 | 50,172 | +1,811 (+3.74%) |
| Three snapshots, each distinct file counted once | 60,898 | 62,769 | +1,871 (+3.07%) |
| Three snapshots, every listed file reloaded per snapshot | 138,099 | 130,900 | -7,199 (-5.21%) |

The last two rows are alternative accounting models for those three selected snapshots, not the cost of the entire workflow. The first counts shared files once; the second counts each occurrence again without assuming caching. Neither establishes what any client actually loads, rereads or caches. Gate-time and unique-file totals increase even while the selected startup bundles decrease; actual token savings and long-workflow improvement are not demonstrated.

## Checks, risks, and blockers

- `python3 tests/test_workflow.py`, `git diff --check`, `git diff f5813b9..HEAD --check`, explicit new-file whitespace checks, and original-to-new procedural section checks passed.
- After the architecture snapshot update, an existing documentation contract initially failed because the phrase `user-run fresh-conversation test` was removed. The snapshot wording was corrected without relaxing the contract; the fresh run then passed all 24 tests and whitespace checks.
- `pwsh` is unavailable, so the PowerShell installer was not executed. The documented references and static installer contracts were checked instead.
- The project-wide feature catalog analysis was declined; no catalog was created or initialized. With no catalog, a warning cannot be recorded there; the limitation remains in the change record.
- Agent instructions are not automatic enforcement. Synthetic traces are limited evidence and do not replace a real-client fresh-conversation test.

## Resume checkpoint

- Pending question: none.
- Next action: Change completed after the user's approval; preserve the recorded limitations and do not commit or push the verification records without separate authorization.

## Stage gate reviews and decisions

| Round | Review 1: scope, findings, limitations | Review 2: scope, findings, limitations | User decision and unresolved risks |
| --- | --- | --- | --- |
| 1 | Same agent checked every acceptance criterion against static tests, section preservation, the catalog refusal, the synthetic scenario traces and the byte comparisons. The architecture snapshot describes the verified instruction state. No blocking finding identified; actual token savings and real-client behavior remain unverified. | Same agent separately checked measurement equivalence, shared-file versus repeated-read accounting, gate-size regression, the failed-then-corrected documentation contract, test availability and consent boundaries. No additional blocking finding identified. PowerShell execution, actual token telemetry, realistic large-index performance and a user-run fresh-conversation test remain unavailable or unperformed; these limitations are reported rather than treated as passes. | User approved finishing with these limitations. Both gate reviews were performed by the same agent; the synthetic scenario probe was performed by a separate read-only agent. |
