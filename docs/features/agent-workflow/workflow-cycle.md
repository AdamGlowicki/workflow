# One full workflow cycle

```mermaid
flowchart TD
    A([New request]) --> B[Requirements discovery<br/>Brainstorm: goal, scope, assumptions, open questions]
    B --> BG[Grilling<br/>Challenge requirements and record progress]
    BG --> BR1[Grilling self-review 1<br/>Coverage and decisions]
    BR1 --> BR2[Grilling self-review 2<br/>Gaps, edge cases, evidence]
    BR2 --> BQ{Separate grilling gate:<br/>fixes or proceed?}
    BQ -- Fixes --> BG
    BQ -- Proceed --> C[Architecture and design]
    C --> C1[Stage review 1<br/>Alignment and completeness]
    C1 --> C2[Stage review 2<br/>Risks, edge cases, missing evidence]
    C2 --> C3{User gate:<br/>fixes or proceed?}
    C3 -- Fixes --> C
    C3 -- Proceed --> D[Planning<br/>Create an atomic task plan]
    D --> D1[Stage review 1]
    D1 --> D2[Stage review 2]
    D2 --> D3{User gate:<br/>fixes or proceed?}
    D3 -- Fixes --> D
    D3 -- Proceed --> E[Implementation<br/>Select next approved atomic task]

    E --> F[Implement one task and run checks]
    F --> G[Task self-review 1<br/>Against requirements and plan]
    G --> H[Task self-review 2<br/>Defects, regressions, edge cases]
    H --> I{User task gate:<br/>fixes or proceed?}
    I -- Fixes --> J[Apply agreed fixes<br/>rerun checks and both reviews]
    J --> I
    I -- Proceed --> K{Separate commit decision}
    K -- Commit --> L[Inspect scope and commit<br/>only authorized task changes]
    K -- No commit --> M{More approved tasks?}
    L --> M
    M -- Yes --> E
    M -- No --> N[Implementation stage review 1]
    N --> O[Implementation stage review 2]
    O --> P{User stage gate:<br/>fixes or proceed?}
    P -- Fixes --> E
    P -- Proceed --> Q[Whole-change review]

    Q --> R[Review stage gate review 1]
    R --> S[Review stage gate review 2]
    S --> T{User stage gate:<br/>fixes or proceed?}
    T -- Fixes --> Q
    T -- Proceed --> U[Final verification<br/>checks and evidence]
    U --> V[Verification stage review 1]
    V --> W[Verification stage review 2]
    W --> X{User gate:<br/>fixes or approve finish?}
    X -- Fixes --> U
    X -- Approve finish --> Y([Cycle complete])
```

## Gate rules

- Before a feature change, consult the project feature catalog and relevant evidence as directed by `AGENTS.md`; maintain the catalog after verification. Initial project analysis requires separate consent, and saved initialization state is project-scoped.
- Every stage stops for two reviews and an explicit user decision before advancing. Fixes return to the relevant work and require a new review round.
- Grilling is mandatory after brainstorming and before design, with its own two self-reviews and separate user decision. Record progress in `grilling.md`; `progress.md` identifies the next action.
- Implementation is split into atomic tasks. Each task stops after two self-reviews for the user's fixes/proceed decision; approval to proceed is followed by a separate commit decision.
- A task approval does not approve the implementation stage, and a commit decision does not approve any stage.
- If implementation-stage review finds changes needed, return to implementation; after changes, rerun affected checks and reviews before asking again.
- The diagram describes the **full workflow**. Light mode and test mode follow their own paths.
