---
name: code-review
description: Review stage outputs for requirement coverage, defects, risk, and missing verification.
---

# Review

## Read-only reviewer boundary

A Read-only reviewer may inspect authorized material and return findings and limits in conversation. A standalone evaluation does not create FULL records or execute project code.

Separate the whole-change review from the two stage-gate reviews. The gate reviews assess the review stage and never replace the whole-change assessment.

## Finding evidence

Confirm a finding only with a reachable trigger, the expected and actual behavior, concrete effect, counterevidence review and a minimal regression check. State a clean result plainly even with coverage limits; label uncertain conclusions separately. Never infer PASS from silence, an empty event list or visible green labels.

## Candidate kinds

- PR or feature branch: record the named base and head, merge base and merge-base-to-head delta.
- Exact range or single commit: record before and after revisions and the intended merge parent where relevant.
- Staged candidate: compare the complete index content and modes to the intended base, separately from the worktree.
- Whole local feature: account separately for committed, staged, unstaged and untracked relevant content.
- Supplied patch or snapshot: state the exact evidence and omissions.

## Local layer freshness

Record a safe manifest of relevant relative paths, modes and content identities for HEAD/disk and index layers. Include untracked tests and unstaged deletions separately. Do not certify staged content from unstaged-only results.

Recheck candidate and source identity at start, before reporting and before reuse. A same-ID decision or content meaning changed under review invalidates old evidence. An administrative checkpoint alone does not invalidate substantive review evidence.

1. Establish the scope and expected behavior. For the whole-change review stage, create `review.md` from `templates/review.md` at its start, or resume its existing record. Read changes together with relevant requirements, context, and tests.
2. Conduct and record the two grilling-gate, task-gate or stage-gate reviews separately: the first checks requirement coverage and alignment with prior decisions; the second re-examines the result for defects, risks, edge cases, and missing evidence. For grilling use `grilling.md`; for task gates, scope both reviews to the task and relevant context. Give each review its own scope, findings, and limitations; inspect the relevant context independently rather than repeating the first report.
3. Identify concrete defects, regressions, security issues, and gaps in verification. Recheck KISS, DRY, SRP, and YAGNI, including file responsibility boundaries, unnecessary abstractions/dependencies, duplicated rules, selection logic, dependency direction, and approved scope. Distinguish confirmed findings from hypotheses and explicitly report uncertainty and limitations. Do not present an unverified hypothesis as a confirmed defect.
4. For each significant finding provide its location, triggering conditions, impact, rationale, and severity; order findings by importance.
5. For documents check requirements, feasibility, consistency, and missing cases. For code also examine behavior, regressions, security, and tests. Do not fix review findings without the user's decision.
6. Record whole-change review findings incrementally in `review.md`; record task-gate reviews under the task ID in `implementation.md` and stage-gate reviews in the current stage document as directed by `instructions/workflow-gates.md`. Checkpoint pending questions and the next action before asking or stopping. State when no findings were identified and report meaningful limitations. After authorized fixes, check the changed result and perform two new reviews before requesting the next decision.
7. Perform the drift from grilling decisions check in `instructions/workflow-gates.md`.
8. Apply the task and stage decision gates defined in `instructions/workflow-gates.md`. The separate whole-change review stage follows the stage gate without recursive review stages.
