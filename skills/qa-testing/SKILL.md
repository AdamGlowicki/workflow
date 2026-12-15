---
name: qa-testing
description: Analyze branch changes against requirements, prepare an approved QA plan, and report test results.
---

# Test mode

Test mode is separate from the full workflow. Do not use its architecture, planning, implementation, or stage-gate process. Do not modify project code, tests, configuration, or documentation unless the user gives a separate, specific instruction. Do not create a report file unless explicitly requested.

## Context and scope

1. Ask for the task description, acceptance criteria, or a link if they have not been provided. Read available requirements and project instructions; ask about missing information that would change the assessment. Do not invent criteria.
2. Always ask the user which base branch to compare against, even if a pull request or default branch suggests one. Wait for the answer. Identify the current branch and working-tree status using read-only Git commands; preserve existing changes. Verify the base reference exists locally and identify the merge base. If the branch or base cannot be resolved, explain the blocker and ask; do not silently substitute another base or fetch without authorization.
3. Inspect the committed branch changes from the merge base to the current branch, together with relevant code, tests, and documentation. Identify staged, unstaged, and untracked changes separately. If they exist, ask whether to include them in the QA scope before assessing them; do not silently attribute them to the branch. State the actual scope and any uninspected changes.

## Static assessment and plan

4. Map each requirement to relevant implementation and tests. Identify missing or partial implementation, defects, regressions, edge cases, and missing tests. Cite evidence and locations, distinguish confirmed findings from hypotheses, and mark requirements that cannot be verified statically as unverified. Static analysis alone does not establish runtime correctness.
5. Present a QA plan covering requirement-to-test mapping, relevant existing automated tests and static checks, proposed manual scenarios with expected outcomes, prerequisites, risks, and limitations. Identify which checks are safe local operations and which require separate authorization. Do not create or change tests as part of the plan.
6. Wait for explicit approval of the QA plan before executing any tests or static-analysis commands proposed in the plan. If the user requests changes, revise the plan and ask again. If the approved scope or approval is lost, ask again before executing.

## Execute and report

7. After approval, run the approved safe local checks. Inspect commands and their configuration first: tests and analyzers can write files, alter databases, call external services, or trigger deployment. Request separate permission before operations that may cause persistent data changes, affect external environments, or have uncertain side effects. If safety cannot be established, ask rather than run. Do not install dependencies, modify project files, or run unapproved checks as a workaround; report blockers. Ordinary temporary test artifacts may be created by an approved safe check, but do not delete or overwrite user data.
8. Report in the conversation: base and comparison scope; each requirement's status with evidence; confirmed findings with location, conditions, and impact; hypotheses; automated checks and actual results; manual scenarios and expected outcomes; untested areas, blocked checks, and risks. Do not claim manual scenarios were executed unless they actually were. Distinguish not implemented from not verifiable. Never claim all requirements are implemented or passing without sufficient evidence.
9. Create a report file only if specifically requested. Do not fix findings without a separate, specific instruction. If asked to fix, clarify the requested scope and follow the user's applicable mode and safety instructions without treating QA plan approval as permission to edit.
