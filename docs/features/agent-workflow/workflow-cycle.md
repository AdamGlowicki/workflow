# One full workflow cycle

```mermaid
flowchart TD
    A([New request]) --> B[Requirements discovery<br/>Brainstorm: goal, scope, assumptions, open questions]
    B --> BG[Grilling<br/>Challenge requirements and record progress]
    BG --> BR1[Grilling self-review 1<br/>Coverage and decisions]
    BR1 --> BR2[Grilling self-review 2<br/>Gaps, edge cases, evidence]
    BR2 --> BQ{Separate grilling gate:<br/>owner accepts?<br/>one yes/no question}
    BQ -- No --> BG
    BQ -- Yes --> C[Architecture and design]
    C --> C1[Stage review 1<br/>Alignment and completeness]
    C1 --> C2[Stage review 2<br/>Risks, edge cases, missing evidence]
    C2 --> C3{User gate:<br/>owner accepts?<br/>one yes/no question}
    C3 -- No --> STOP
    C3 -- Yes --> D[Planning<br/>Create an atomic task plan]
    D --> D1[Stage review 1]
    D1 --> D2[Stage review 2]
    D2 --> D3{User gate:<br/>owner accepts?<br/>one yes/no question}
    D3 -- No --> STOP
    D3 -- Yes --> E[Implementation<br/>Select next approved atomic task]

    E --> DR[Submit versioned task draft<br/>one outcome, 1-3 steps, multiple cases allowed]
    DR --> DQ{Owner approves this draft?}
    DQ -- No --> STOP[Stop: no edits<br/>record the decision and wait]
    DQ -- Yes --> T1[RED: write one test and<br/>observe the predicted failure]
    T1 --> RV{Valid expected RED?}
    RV -- No --> REDSTOP[Stop: preserve evidence<br/>resolve under TDD rules]
    RV -- Yes --> RQ{Current RED-01 v1 verified<br/>immediately before GREEN?}
    RQ -- No --> STOP
    RQ -- Yes --> GR[GREEN: one minimal attempt<br/>without a per-case question]
    GR --> OK{Expected result?}
    OK -- No --> FR[Failure report<br/>Stop: no edits]
    FR --> RPF{Owner gives consent for one named repair attempt<br/>on the current draft?}
    RPF -- No --> STOP
    RPF -- Yes --> REP[One repair attempt]
    REP --> OK
    OK -- Yes --> F[REFACTOR and VERIFY]
    F --> CASES{More cases in this task?}
    CASES -- Yes --> T1
    CASES -- No --> G[Task self-review 1<br/>Against requirements and plan]
    G --> H[Task self-review 2<br/>Defects, regressions, edge cases]
    H --> I{User task gate:<br/>owner accepts this report?<br/>one yes/no question}
    I -- No --> STOP
    I -- Yes --> M{More approved tasks?}
    M -- Yes --> DR
    M -- No --> N[Implementation stage review 1]
    N --> O[Implementation stage review 2]
    O --> P{User stage gate:<br/>owner accepts?<br/>one yes/no question}
    P -- No --> STOP
    P -- Yes --> Q[Whole-change review]
    Q --> FQ[Prepare bounded fresh review packet]
    FQ --> FC{Fresh review choice}
    FC -- Decline --> OR[Ordinary review]
    FC -- Manual or isolated delegate --> HR[Matching report reconcile]
    HR --> OR
    OR --> R[Review stage gate review 1]

    R --> S[Review stage gate review 2]
    S --> T{User stage gate:<br/>owner accepts?<br/>one yes/no question}
    T -- No --> STOP
    T -- Yes --> U[Final verification<br/>checks and evidence]
    U --> V[Verification stage review 1]
    V --> W[Verification stage review 2]
    W --> X{User gate:<br/>owner approves finish?<br/>one yes/no question}
    X -- No --> STOP
    X -- Yes --> Y([Cycle complete])

    GIT[Explicit owner Git request<br/>exact operation and scope]
    GIT --> GITV[Verify current authorization<br/>and actual outcome]
```

## Gate rules

- Before a feature change, consult the project feature catalog and relevant evidence as directed by `AGENTS.md`; maintain the catalog after verification. Initial project analysis requires separate consent, and saved initialization state is project-scoped.
- Every stage stops for two reviews and an explicit user decision before advancing. A refusal permits no edit. A correction needs its own decision, then returns to the affected step and requires new checks and a new review round.
- An unexpected result, including an unexpected initial GREEN, stops edits. Consent covers one named repair attempt; another attempt needs a new report and decision.
- Grilling is mandatory after brainstorming and before design, with its own two self-reviews and separate user decision. Record progress in `grilling.md`; `progress.md` identifies the next action.
- Each task has one independently measurable outcome, 1-3 related technical steps, and may contain multiple individually evidenced TDD cases. The task draft is approved before edits; all cases and both self-reviews are completed before one task-result decision.
- Task acceptance is followed by the next task draft, or the implementation-stage gate after the final task. It never triggers a Git prompt. Staging, commit and push are performed only after an explicit owner request for that exact operation and scope; one action does not authorize another.
- A task approval does not approve the implementation stage, and no Git request approves any stage.
- If implementation-stage review finds changes needed, return to implementation; after changes, rerun affected checks and reviews before asking again.
- After implementation-stage acceptance, prepare a bounded packet for a fresh review; declining the external thread preserves ordinary review. A manual or accepted isolated handoff reconciles before the two review stage gate assessments.
- Separate verification acceptance is the stage gate; permission to finish is a distinct later owner decision.
- The diagram describes the **full workflow**. Light mode and test mode follow their own paths; light mode still applies KISS, DRY, SRP and YAGNI without full-workflow records or gates.
