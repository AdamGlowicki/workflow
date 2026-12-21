# Requirements: agent workflow / feature catalog

## Initial input and baseline understanding

- Original user input: "chcialbym jeszcze jedna wazna funkcje, mamy nasz doc i w nim fearures ale nie mamy jakisegos psisu co dane features robi, warot bylo by dodac jakis krotki spis tresci, to pozwolilo by rozwiajc istenijace albo dodwac nowe"
- Initial understanding: The user wants a concise overview explaining what each feature does so existing features can be extended and new ones identified.
- Initial assumptions and open points: The overview may be intended for projects using this workflow, this repository, or both; its scope, contents and maintenance behavior are not yet confirmed.

## Goal and context

Make existing features easier to discover and understand when deciding whether to extend one or introduce a new one.

## Scope

- In scope: A short overview of user-facing features and significant technical capabilities in each project using the workflow.
- Out of scope: Cataloging every individual class or file.

## Requirements and acceptance criteria

- [ ] Provide a concise overview with each feature's name, short description of what it does, and link to detailed documentation when available; flag missing documentation for later completion.
- [ ] Before deciding whether a feature change extends an existing feature or needs a new one, consult the available catalog, identify any relevant entries and compare them with accessible documentation and code; if the mapping is unclear, ask the user instead of assuming.
- [ ] Statically check instructions for catalog use when a relevant entry exists and when a catalog is absent or incomplete. Actual agent behavior in these scenarios remains unverified until the user tests it later in a production project.
- [ ] Make the overview available in projects using the workflow and cover existing features as well as future new features.
- [ ] Populate existing-project coverage by examining documentation and code; mark uncertain information for clarification.
- [ ] During each feature change, update an existing catalog after verifying the actual behavior; do not create a missing catalog without separate permission after initial analysis was declined.
- [ ] Propose initial project-wide analysis at the first light- or full-workflow task and start it only after the user agrees; do not propose it or create catalog state in test mode.
- [ ] Consult the catalog before each feature change, including in light mode, to help distinguish existing features from new ones.
- [ ] If initial analysis is declined and the catalog does not exist, continue the task, disclose the missing catalog and do not claim feature coverage is complete.
- [ ] Include user-facing features and significant technical capabilities without cataloging individual classes or files.
- [ ] When the catalog conflicts with code or detailed documentation, inspect available evidence, report the discrepancy and correct the entry only after establishing actual behavior.
- [ ] Remove a verified deleted feature from the current catalog; preserve existing change documentation and its history.
- [ ] If approved initial analysis is interrupted, save progress, mark the catalog incomplete and support resumption.
- [ ] Reuse a project's existing feature catalog and follow its conventions rather than creating a duplicate.
- [ ] Before completing this workflow change, pass static tests and record their evidence and limitations. The user will test actual agent behavior later in a production project; do not claim that test has passed.
- [ ] If a changed feature cannot be verified, do not present its changed behavior as confirmed; flag the lack of verification and notify the user.
- [ ] After refusal of initial analysis, do not automatically propose it again; allow the user to request it later.
- [ ] Persist a short refusal decision in the project without creating the catalog, so later conversations can recover it.

## Constraints and dependencies

- Full workflow selected by the user; follow its requirements discovery, grilling, design and approval gates.
- Feature documentation currently resides under `docs/features/`; project-specific documentation locations may differ.
- Respect existing access permissions and do not record secrets or confidential data in catalog checkpoints.

## Assumptions and open questions

- Actual agent behavior has not been tested in a fresh conversation; the user plans to test it later in a production project. No execution date was specified.

## Confirmed decisions

- The user selected full workflow for this change.
- The overview should apply in every project using the workflow; selected in response to the scope question.
- The overview should cover existing features as well as new features added later.
- For initial population, analyze existing documentation and code and mark uncertain information for clarification.
- Each entry should contain the feature name, a short description of its behavior, and a link to detailed documentation.
- Update the catalog as part of every change after verifying actual behavior; this includes reconciling this requirement with the existing light-mode rules. Clarification: if initial analysis was declined and the catalog is missing, do not create even a partial catalog without separate permission.
- If an existing feature lacks detailed documentation, include it and mark the documentation as missing for later completion.
- Initially requested: propose initial analysis at first workflow use and begin only with user approval. Clarified during design: preserve read-only test mode, defer the proposal until the first light- or full-workflow task.
- Consult the catalog before each feature change, including in light mode; this intentionally changes current light-mode behavior.
- If initial analysis is declined and the catalog is missing, continue the task, disclose the missing catalog and do not claim complete feature coverage.
- Include user-facing features and significant technical capabilities, but not individual classes or files.
- On conflict, inspect evidence and report the discrepancy; correct the catalog only after establishing the actual state.
- After a declined initial analysis, continue the task without creating a partial catalog unless separately authorized.
- Remove a deleted feature from the current-feature catalog; its history remains in change documentation when available.
- On interruption of approved initial analysis, save progress, flag the catalog as incomplete and enable resumption.
- Reuse an existing project feature catalog in its established location and format without creating a duplicate.
- Initially this workflow change required static tests and a live agent-behavior test in a fresh conversation before completion. The user later explicitly replaced the live-test completion requirement: complete after static verification and defer testing actual agent behavior to later use in a production project. The live test is unperformed, not passed.
- If a feature change cannot be verified, flag the lack of verification and notify the user without describing its changed behavior as confirmed.
- After declining initial analysis, do not re-propose automatically; allow analysis later at the user's request.
- Persist a short refusal decision in the project without creating a catalog, so a later conversation can recover it.

## Topic checkpoints

| Topic | Status: `active` / `resolved` / `unresolved` | Outcome and confirmed facts/decisions | Assumptions, options, open questions | Next action |
| --- | --- | --- | --- | --- |
| Catalog scope | resolved | The overview applies in every project using the workflow and should help distinguish extending an existing feature from adding one. | None for project scope. | Determine which features it should cover. |
| Feature coverage | resolved | The overview covers existing features as well as new features added later. | The process for initially identifying existing features remains open. | Determine how to populate an existing project's catalog. |
| Initial population | resolved | Analyze existing documentation and code; mark uncertain information for clarification. | Handling an incomplete analysis remains open. | Determine entry contents. |
| Entry contents | resolved | Each entry has a name, short description of behavior, and link to detailed documentation. | Handling absent detailed documentation remains open. | Determine when the agent maintains the catalog. |
| Catalog maintenance | resolved | Update the catalog during every change after verifying actual behavior. | Reconcile with existing light-mode rules during design. | Decide how to handle missing feature documentation. |
| Missing documentation | resolved | Include the feature and flag missing detailed documentation for later completion. | None for the missing-documentation outcome. | Decide when to start initial analysis. |
| Initial analysis trigger | resolved | Initially agreed to propose at first workflow use; user later clarified that test mode is excluded and the proposal occurs at the first light- or full-workflow task. Start only after approval. | Declined and interrupted analyses are addressed in subsequent decisions. | Preserve test-mode behavior in the design. |
| Catalog use | resolved | Consult the catalog before every feature change, including in light mode. | Availability after a declined initial analysis remains open. | Determine behavior if the catalog is unavailable. |
| Declined initial analysis | resolved | Continue the task, disclose the missing catalog and do not claim the feature list is complete. | Handling partially populated catalogs remains to be examined. | Challenge the requirements in grilling. |

## Resume checkpoint

- Pending question: none.
- Next action: Complete the two grilling self-reviews and request the separate grilling gate decision.
