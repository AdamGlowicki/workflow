# Agent workflow

A reusable, human-approved workflow for feature design, atomic planning, implementation, review, and verification. The instructions are in English; agents should communicate in the user's language. This is a set of instructions, not an automated enforcement system.

## Install in a project

Copy this repository's files into `my-agent-workflow/` in your project, excluding its `.git` directory and local `workspace/`. For example, from the project root, after cloning this repository elsewhere:

```bash
mkdir -p my-agent-workflow
rsync -a --exclude='.git' --exclude='workspace' /path/to/workflow/ my-agent-workflow/
```

Replace `/path/to/workflow/` with your clone's path. Review the copied files before adding them to your project's version control. The local `workspace/` is optional and ignored by the workflow's `.gitignore`.

Add a reference to this workflow in the project's existing agent instructions, or create a root `AGENTS.md` if your agent supports it. Do not overwrite existing instructions. The workflow's `AGENTS.md` is the source of truth for mode selection and points to authoritative mode-specific procedures for routing, gates and resumption; do not duplicate those rules in the project's instructions:

```text
Before each new task, read my-agent-workflow/AGENTS.md and follow its
mode-selection and workflow instructions. On resumption, follow its
context-recovery instructions.
```

Agent products differ in how they discover instructions and skills. Confirm your agent can read the referenced files; a nested `AGENTS.md` or `skills/` directory alone may not be discovered automatically.
Install and update the `instructions/` directory together with `AGENTS.md`; full workflow requires those explicitly referenced files. If a required procedure is missing, report the problem rather than guessing its rules.

## Use

For each new task, the agent asks you to choose light mode, full workflow, test mode, or review mode. Light mode still applies the KISS, DRY, SRP and YAGNI principles from `AGENTS.md`, and skips workflow skills, per-change feature records, and stage gates, while preserving normal project and safety instructions. Its exception is the project feature catalog and initialization state: the agent reads and maintains them and may use their templates. If the chosen mode is no longer clear from the conversation, the agent asks again. A template or progress record is not proof of your choice; after full workflow is chosen, the progress record is used to recover the stage and status.

The project feature catalog is a short index of existing and new features and important technical capabilities. Each entry describes its behavior and links to detailed documentation when available; missing documentation and uncertainty are marked. The agent reuses a project's existing catalog or, when appropriate, uses `docs/features/README.md`. Before feature changes in light or full mode it searches relevant entries selectively, checks project evidence, and updates entries after verification. It broadens an uncertain search or asks rather than assuming a missing match means the feature does not exist. If a change cannot be verified, it keeps any last confirmed description and marks the affected entry as unverified in an existing catalog. Missing or incomplete coverage is not proof that a feature does not exist.

On the first light/full task without a recorded initialization decision, the agent proposes an initial scan of project documentation and code, including when a catalog already exists. The scan starts only with your permission. A refusal is saved separately without creating a catalog and is not automatically re-proposed; you can request the scan later. Approved interrupted scans save progress and remain visibly incomplete until the agreed scope has been examined. The default project state file is `docs/features/.feature-catalog-state.md`; existing project conventions take precedence. Test mode does not propose initialization or write initialization state and does not modify the catalog without a separate, specific user instruction. State files are instructions and records, not automatic memory; failed or unavailable writes must be reported.

In full workflow the agent identifies or creates the feature's documentation under `docs/features/` unless the project specifies another location. Each change has separate `requirements.md`, `grilling.md`, `design.md`, `plan.md`, `implementation.md`, `review.md`, and `verification.md` documents, created as their work begins, plus `progress.md` as the resume point. Even small changes have separate, concise documents. Choosing a mode does not approve a pending stage gate.

The entry agent acts as orchestrator. Role definitions in `agents/` describe responsibilities; skills describe how to perform the work. The orchestrator routes architecture, planning, implementation, review, verification, and QA work to the matching role and passes the relevant context and document paths. Specialist skills are loaded only when their documented conditions apply. Where separate agents are unavailable or not permitted, the entry agent performs the role itself and says so. These Markdown files are portable instructions, not automatically registered agents.

The routing table in `instructions/full-workflow.md` directs each work type to a portable role and the skill table selects skills for the current work and gates; it does not need to load all skills upfront. Roles are instructions, not automatically registered platform agents. Before a handoff, the orchestrator records the recipient, execution mode, scope, context, decisions, and expected output in the current change's `progress.md`; on return it reconciles actual files and evidence before continuing. A progress file is durable Markdown state **per change**, not an automatic memory of a conversation thread. Before brainstorming questions, the agent records the original user input, its initial understanding, and initial assumptions/open points in `requirements.md`. During brainstorming it announces the start and closure of each topic, records each topic checkpoint in `requirements.md`, and keeps `progress.md` aligned with the active or most recently closed topic. A paused topic is explicitly checkpointed as unresolved; on resumption, only saved notes are treated as reliable. The agent also checkpoints decisions, rationale, open questions, and next steps throughout the work, including before asking a question. `progress.md` points to the relevant document and pending question. After **each implementation task** the implementer runs two self-reviews, records its work, remaining tasks, evidence, and review results in `implementation.md`, and waits for your yes/no decision on that report. A refusal keeps the task open and permits no edit; a correction needs its own decision. After acceptance, the agent presents the next task's draft without editing it, or proceeds to the separate implementation-stage gate after the last task. It does not prompt for Git; staging, commit, and push happen only on your explicit request for the exact operation and scope. The same stage gate applies after each other stage. When resuming, the orchestrator checks the progress record, pending task or stage gate, relevant documents, and project state; it never infers approval. Information not yet recorded in the latest checkpoint can still be lost, so the agent checks available conversation and asks when uncertain.

After brainstorming and before design, every full-workflow change goes through grilling. The architect states what is being examined and works through the eight categories in `skills/grilling/SKILL.md`, recording scenarios, assumptions, decisions and open issues in `grilling.md`. Applicable categories need a concrete question or scenario, a counterexample or edge case, and its result; non-applicable categories need a reason. The agent checkpoints before each question, after each answer, on category changes and before pauses. It performs two self-reviews and waits for your separate yes/no grilling decision; any correction is decided separately, and the later architecture gate still applies.

In test mode the agent uses `skills/qa-testing/SKILL.md`, asks for the task if needed and always asks for the base branch. It assesses branch changes against requirements, proposes a QA plan, and waits for approval before running tests. Approved safe local checks can then run; risky or uncertain operations require separate permission. The report is delivered in the conversation unless you request a file. QA does not modify project code without a separate, specific instruction.

## Update

Update the separate clone with `git pull`, inspect its changes, then copy the desired updated files into each project and review the resulting project diff. Preserve any project-specific customizations and feature documentation. Before resuming a record created with the earlier Polish workflow, map its stage values: `architektura` → `architecture`, `planowanie` → `planning`, `implementacja` → `implementation`, `przegląd` → `review`, `weryfikacja` → `verification`, `zakończono` → `completed`. Map status values: `w toku` → `in progress`, `oczekuje na decyzję` → `awaiting decision`, `zablokowane` → `blocked`, `ukończone` → `completed`. Reconcile tasks, review evidence, and actual project state with the new instructions; preserve decision history and never infer approval from an old record.

Older changes may have a short design, plan, task evidence, or gate history in `progress.md` rather than separate documents. Before resuming, preserve the original record and decisions, create missing documents for work already started from the current templates, and move or reference existing information without inventing evidence or approvals. Link the documents from progress and record any missing or uncertain context. Create later-stage documents when those stages begin. If the current activity or a pending decision cannot be established, ask the user.

Cloning this repository directly inside another repository creates a nested Git repository: the outer repository does not automatically track its contents as ordinary files. Copying without `.git`, as above, makes the workflow files ordinary project files. A Git submodule is a separate alternative and requires explicit submodule management.

## Check the workflow

Run `python3 tests/test_workflow.py` from this directory. The checks cover repository structure and key cross-file workflow contracts; they do not prove an agent will obey the instructions.

Run `python3 -m unittest discover -s tests` to include per-scenario contract checks against the independent Section 22 reference in `tests/fixtures/scenario-matrix-v5.md`. Those checks detect missing or duplicate rows, missing expected outcomes, explicit known contradictory-action probes, and missing required comparison clauses. They validate the written contract only, not observed agent behavior.

The local suite proves consistency of this working tree, not approval: whoever can edit a document can also edit its validator and reference. To compare the workflow with a version you approved, name it from outside the change:

```sh
python3 -B tests/provenance_check.py --base-rev <full approved commit id>
python3 -B tests/provenance_check.py --base <directory with an approved copy outside this tree>
```

Exit status 0 is PASS, 1 is FAIL and 2 is REVIEW. Both FAIL and REVIEW block acceptance. Changed validators and tests are always REVIEW. Run the checker from a copy you trust if the change may have altered it. The wording rules recognize a limited set of shapes and can miss or wrongly reject paraphrases.

`tests/effects/` adds decision checks on authored event logs and integration trials in disposable repositories. `cd tests && python3 -B -m effects.coverage` lists the evidence level of every scenario. None of it observes an agent; see [`tests/effects/AGENT_SESSIONS.md`](tests/effects/AGENT_SESSIONS.md) for the unverified session probes.

## Global Copilot instructions for WebStorm

To guide Copilot across workspaces without adding workflow instructions to every project, see [`new-project-config/global-copilot-instructions.md`](new-project-config/global-copilot-instructions.md). The PowerShell installer places a short starter in the configured global instructions directory and points it to this repository's `AGENTS.md`.
