---
name: test-driven-development
description: Require verified test-first evidence and one authorized behavior change at a time.
---

# Use test-driven development

TDD is mandatory for every behavior change and bug fix in FULL WORKFLOW. A behavior change includes Markdown instructions, role definitions, skills, templates, or configuration that changes what an agent does. Do not opt out because a test is inconvenient or because a static text match passes.

1. Before writing or changing a test, verify the current approved behavior, grilling decision, requirement, AC, and exact approved task-draft version for this case. State the observable expected behavior, prohibited effects, independent source of the expectation, and the defect the case is intended to catch. If behavior has no approved basis, stop for the scope decision.
2. Work on one case at a time. Identify the narrowest relevant test and the exact command/filter before running it. A test created or changed before draft approval is not allowed.
3. **RED:** run the case before changing behavior. Confirm that the intended test actually ran and executed with a nonzero count, failed for the predicted reason, and had no unrelated failure. Record the command, case/AC, tested revision, relevant output and result. A runner/setup failure, zero tests, unrelated failure, incorrect test double, or second failure alongside the expected one is not valid RED evidence.
4. A failure observed before draft approval is only a candidate reproduction. After the draft is approved, rerun the named test against the unchanged target; count it as RED only if it still meets the expected-RED conditions. Do not manufacture a failure by breaking working behavior.
5. **Unexpected initial GREEN:** stop before any behavior edit. Preserve the result and investigate whether the test is weak, the behavior already satisfies the AC, or the evidence is uncertain. A weak test needs the required plan/draft approvals before correction and a fresh run. If behavior is already satisfied, propose a plan change removing only the redundant implementation step and wait for the owner's decision. Uncertainty stays blocked. Never invent RED, weaken an assertion, or change an AC to fit the implementation.
6. Before the first GREEN attempt, verify the current owner decision on operating rule `RED-01`. The rule's approval source must be an attributable, current owner reply, not a workflow record or summary. If unresolved, stop after valid RED and ask whether the initial minimal GREEN attempt may proceed without another per-case decision or requires separate approval. A confirmed rule grants, at most, one initial attempt for that case; it never authorizes a repair.
7. Before its first edit, record the GREEN attempt's task, draft, case, AC, authority source, start state, and last confirmed effect in `implementation.md` and `progress.md`. Once started, this attempt cannot be restarted using the same RED. After interruption, inspect actual files and evidence: if the edit is present and only checks remain, verify it without applying it again; if partial, continue only demonstrably unfinished steps of the same authorized attempt. If the effect or authority is uncertain, stop and ask for diagnosis; never infer a clean start from a missing checkpoint.
8. **GREEN:** only after valid RED and the authority required by `RED-01`, make the minimum change for that case. Run the same test and relevant neighboring checks. A failed or uncertain attempt is an unexpected outcome; stop and follow `instructions/workflow-gates.md`. Do not relabel it as a new RED or edit again under the same permission.
9. **REFACTOR:** while checks are green, simplify within the approved task, paths, responsibilities, contracts, dependencies, and scope. Recheck affected behavior after each material change. If none is needed, record that fact.
10. **VERIFY:** record actual execution, counts, skips, outputs and results for the case; run all checks due at the current task boundary. Keep future integration/feature checks `PLANNED`, not passed. Do not begin the next case until this case is green, refactored and verified.

Every case record must distinguish RED, GREEN, REFACTOR and VERIFY, including phases not run and why. A passing static text assertion alone does not prove agent behavior; label structural checks, contract checks, simulations and observed agent runs separately.

## Independent test expectations

- Record an independent source for the expected result, such as the approved requirement/AC, a separately reviewed reference, or an independently specified fixture.
- Do not derive an expected value from the production code under test, use its mapping to validate that mapping, or reproduce a faulty algorithm in the test.
- Do not mock the behavior the test is intended to verify.
- Keep test inputs and expectations separate from the candidate under test. When checking a policy or scenario record, verify the condition, allowed action, required evidence, and prohibited effects against the approved source; matching IDs alone do not establish matching meaning.
- Mutation checks require prior owner agreement and are optional. Use a disposable isolated copy, establish that the unchanged baseline passes, introduce only a known test mutation, confirm the intended assertion detects it, and confirm the original remains unchanged and passes. Never mutate the working implementation or treat a mutation failure as production edit authority.
