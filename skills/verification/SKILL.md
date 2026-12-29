---
name: verification
description: Verify acceptance criteria and project state with fresh evidence before requesting completion approval.
---

# Verify the change

1. At the start of verification create `verification.md` from `templates/verification.md`, or resume its existing record. Map each acceptance criterion to a concrete check and record the evidence for its result. Mark any criterion that cannot be confirmed as unverified, with the reason.
2. After the last relevant change, run tests, validators, or manual checks appropriate to the change's scope and risk. Inspect and record commands or checks, results, exit codes where applicable, and limitations; prior results alone are not fresh evidence.
3. Check regression risk, edge cases, integration boundaries, and change scope. Map each failed integration/regression result to its origin and dependent checks/reviews; preserve independent evidence and mark dependent evidence stale. Record unavailable or failed checks, their reasons, and blockers. A failed or unavailable required check prevents marking the change complete; follow `instructions/full-workflow.md` for diagnosis, affected-stage routing, and authorized repair.
4. Compare the result to requirements and plan. Record checks, acceptance-criterion evidence, remaining work, decisions, and blockers incrementally in `verification.md`. After an authorized change, rerun the original failure and every dependent integration check before relying on the result. Before asking or stopping, checkpoint the pending question and next action there and in `progress.md`.
   Check the project feature catalog against verified behavior as directed by `AGENTS.md`; mark unverified changes in an existing catalog and report any inability to update it without claiming a successful update.
5. After confirming the implemented state, update the feature's `architecture.md` to reflect reality, without claiming unfinished work is complete. Apply the stage gate: perform both reviews, summarize, and wait for the user's decision. Set stage and status to `completed` only after criteria are met and the user approves finishing.

Apply the drift from grilling decisions check in `instructions/workflow-gates.md` to each atom and to the combined feature before the gate.

Do not claim a test, build, or requirement passed without evidence for that claim.
