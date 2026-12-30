# Standalone REVIEW mode

## Entry

Start REVIEW only after the owner explicitly selects review mode and supplies or identifies the authorized comparison target. No FULL record is required. A packet or existing FULL record is scope evidence only and does not select a mode or resume the main session.

Load `agents/reviewer.md` and only the applicable parts of `skills/code-review/SKILL.md`. Apply defensive security review only when relevant and within the same read-only limits.

## Scope and permissions

Support a PR or feature branch, exact commit/range, staged candidate, whole local feature or supplied snapshot. Ask one focused question if the target or base/head is ambiguous.

No FULL record. No project writes. No catalog initialization or catalog write. No test execution, builds, formatters, installers or repository-controlled diff helpers. No Git state change, network action, publication, repair, approval or secondary delegation.

Use authorized supplied evidence or a safe read-only view. If the candidate or required source is inaccessible, state the exact missing input and its impact.

## Report and exit

Return the shared review report in the conversation and stop after the report. A finding or clean report does not authorize implementation or switch to FULL or TEST.
