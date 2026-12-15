---
name: architecture
description: Design feature changes using existing architecture, requirements, constraints, and explicit tradeoffs.
---

# Design the change

1. Read the existing feature architecture when present and inspect the relevant code, interfaces, language, frameworks, dependencies, and project conventions. Base the design on the technologies and patterns actually in use; justify introducing a different approach.
2. Ensure the change's `progress.md` exists at stage `architecture` before documenting the design, following `AGENTS.md`; do not recreate or overwrite an existing record.
3. Choose the simplest solution meeting the requirements. Explain significant alternatives and tradeoffs.
4. Identify the affected components, likely files, and integration points. Describe relevant boundaries, data flows, contracts, error handling, security, and risks. Consider backward compatibility, data migration, configuration, deployment, and rollback when they matter; explain material impacts.
5. Connect each significant acceptance criterion to the proposed behavior and a way to verify it. Distinguish confirmed constraints from assumptions, design decisions, alternatives, and unresolved questions. Agree on decisions affecting scope or behavior with the user.
6. For a substantial or multi-step change, write `design.md` using `templates/architecture.md`; for a small change, write the design in `progress.md`. Include acceptance criteria, assumptions, and differences from the existing feature. Match the level of detail to the change; omit inapplicable analysis rather than inventing complexity.
7. Apply the stage gate in `AGENTS.md`: perform both reviews, summarize, and wait for the user's decision. Do not start planning without approval. Do not present proposed changes as the implemented architecture.
