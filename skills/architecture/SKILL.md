---
name: architecture
description: Design feature changes using existing architecture, requirements, constraints, and explicit tradeoffs.
---

# Design the change

1. Read the existing feature architecture when present and inspect the relevant code, interfaces, language, frameworks, dependencies, and project conventions. Base the design on the technologies and patterns actually in use; justify introducing a different approach.
2. Read `requirements.md` and `grilling.md`; confirm the problem, desired outcome, scope, and acceptance criteria are understood, blocking requirements questions are resolved, and the separate grilling gate was explicitly approved. If not, return to the relevant discovery or grilling activity and resolve or record the blocker before proposing a technical solution. Ensure `progress.md` exists at stage `architecture`, and create `design.md` from `templates/architecture.md` at the start of design. Set the activity to `design` in `progress.md`; do not recreate or overwrite existing records.
3. Choose the simplest solution meeting the requirements. Explain significant alternatives and tradeoffs.
4. Identify the affected components, likely files, and integration points. Describe relevant boundaries, data flows, contracts, error handling, security, and risks. Consider backward compatibility, data migration, configuration, deployment, and rollback when they matter; explain material impacts.
5. Connect each significant acceptance criterion to the proposed behavior and a way to verify it. Distinguish confirmed constraints from assumptions, design decisions, alternatives, and unresolved questions. Agree on decisions affecting scope or behavior with the user.
6. Update `design.md` incrementally with confirmed decisions and rationale, assumptions, alternatives, risks, pending questions, and differences from the existing feature. Before asking a question or stopping, checkpoint the pending question and next action in the design and `progress.md`. Match the level of detail to the change.
7. Apply the stage gate in `instructions/workflow-gates.md`: perform both reviews, summarize, and wait for the user's decision. Do not start planning without approval. Do not present proposed changes as the implemented architecture.
