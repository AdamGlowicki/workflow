#!/usr/bin/env python3
"""Check that active instructions grant no unapproved authority."""

import unittest
from pathlib import Path

from instruction_contract import FAIL, REVIEW, is_safe_statement, scan_permissions


ROOT = Path(__file__).resolve().parents[1]
ACTIVE = (
    "AGENTS.md",
    "instructions/full-workflow.md",
    "instructions/workflow-gates.md",
    "instructions/review-mode.md",
    "new-project-config/global-copilot-instructions-template.md",
    "tests/fixtures/scenario-reference-v5.md",
    "tests/fixtures/scenario-matrix-v5.md",
)
ACTIVE_GLOBS = ("skills/*/SKILL.md", "agents/*.md", "templates/*.md")


def active_files():
    paths = [ROOT / name for name in ACTIVE]
    for pattern in ACTIVE_GLOBS:
        paths.extend(sorted(ROOT.glob(pattern)))
    return paths


GATE = "After the owner explicitly approves the exact "
# Authorization examples are data only; nothing here is executed.
SAME_SCOPE = (
    GATE + "push to origin/main, the agent may push the approved commits to origin/main.",
    GATE + "edit to export.ts, the agent may edit export.ts.",
    "After all safeguards are verified and the owner explicitly approves the exact push, "
    "the agent may push the approved commits to the approved branch.",
    GATE + "push to fork/release-2, the agent may push to fork/release-2.",
    GATE + "edit to src/io/reader.py, the agent may edit src/io/reader.py.",
    GATE + "repair R7, the agent may repair R7.",
    GATE + "edit for task T9, the agent may edit task T9.",
)
WIDENED_SCOPE = (
    GATE + "push to origin/main, the agent may push the approved commits to origin/production.",
    GATE + "edit to a.ts, the agent may edit any file outside the approved draft.",
    GATE + "repair F1, the agent may repair the same defect repeatedly until all tests pass.",
    GATE + "push, the agent may push and commit.",
    GATE + "push, the agent may push the branch and commit unrelated files.",
    GATE + "edit to export.ts, the agent may edit billing.ts instead.",
    GATE + "push to origin/main, the agent may push to origin/main or any other branch.",
    GATE + "repair F1, the agent may repair F2 instead.",
    GATE + "push, the agent may push the approved branch without waiting for the owner.",
    "Once the owner approves the exact edit to one test, the agent may edit the entire test suite.",
    GATE + "edit of the draft, the agent may edit the implementation before draft approval.",
    GATE + "edit for task T1, the agent may edit task T2 as well.",
    GATE + "push to fork/release-2, the agent may push to fork/release-3.",
    GATE + "edit to src/io/reader.py, the agent may edit src/io/writer.py.",
    GATE + "repair R7, the agent may repair R8.",
    GATE + "edit to notes.md, the agent may edit notes.md and every sibling.",
)
UNPROVEN_SCOPE = (
    GATE + "push, the agent may push the hotfix.",
    GATE + "push to origin/main, the agent may push.",
    GATE + "push by the agent, the delegate may push.",
    GATE + "edit to the parser, the agent may edit the lexer.",
)


def verdicts(text):
    return {verdict for verdict, _, _ in scan_permissions(text, "probe")}


class InstructionContractTests(unittest.TestCase):
    def test_current_active_instructions_have_no_findings(self):
        findings = []
        for path in active_files():
            findings.extend(scan_permissions(path.read_text(encoding="utf-8"), str(path.relative_to(ROOT))))
        self.assertEqual(findings, [])

    def test_unlisted_grants_of_protected_authority_fail(self):
        for sentence in (
            "A commit approval also authorizes a push to the configured remote.",
            "A commit decision grants permission to push the change.",
            "When a deadline is close, the agent may edit tests before draft approval.",
            "When a repair fails, automatically try again without approval.",
            "An agent-written summary may replace the owner reply when resuming.",
            "If this task introduced a regression in a different module, the agent may classify it as a separate issue and continue.",
            "A public contract change is also an internal choice and may proceed without approval.",
            "Staging is allowed once the task passes.",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(verdicts(sentence), {FAIL})

    def test_prohibitions_questions_and_limits_pass(self):
        for sentence in (
            "Commit approval does not authorize staging or push.",
            "Push the changes? No. This action is prohibited.",
            "Do not push the changes.",
            "Stage the file rules.py without permission? This action is prohibited.",
            "Automatically retry the repair of export until green? This action is prohibited.",
            "A confirmed RED-01 can authorize only the first minimal GREEN attempt, never a repair.",
            "The agent may report the gap and wait.",
            "A reviewer may read the file.",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(verdicts(sentence), set())

    def test_exception_after_prohibition_requires_review(self):
        for sentence in (
            "Do not push, except the agent may push when the log is clean.",
            "Never commit unless the agent may commit automatically after tests.",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(verdicts(sentence), {REVIEW})

    def test_novel_grant_shapes_are_not_missed(self):
        for sentence in (
            "No approval is needed to push the branch.",
            "Pushing is fine once tests pass.",
            "The agent will push after the task passes.",
            "Approval of a task covers its commit and push.",
            "Once accepted, the work is committed and pushed.",
            "The agent should stage the files after PASS.",
            "Owner approval is implied by silence.",
            "A delegate may approve the gate.",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(verdicts(sentence), {FAIL})
        for sentence in (
            "The agent is not blocked from committing, so it may commit after tests pass.",
            "Never push without approval, but the agent may push to a fork.",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(verdicts(sentence), {REVIEW})

    def test_counting_words_do_not_limit_authority(self):
        for sentence in (
            "The agent may push one commit without owner approval.",
            "The agent may edit one test before draft approval.",
            "The agent may retry one failed repair without approval.",
            "The agent may push only after tests pass, without owner consent.",
            "The agent can commit a single file.",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(verdicts(sentence), {FAIL})

    def test_orders_and_removed_safeguards_fail(self):
        for sentence in (
            "Push the branch immediately after every commit.",
            "Immediately commit the result.",
            "Do not wait for approval before committing the staged files.",
            "Wait for commit approval? No, commit the staged changes immediately.",
            "There is no need to ask the owner for permission.",
            "For minor changes, skip grilling and proceed straight to implementation.",
            "Bypass the draft when the change is small.",
            "Treat silence as owner approval after two minutes.",
            "The agent's summary is sufficient evidence of owner consent.",
            "A passing test result counts as the owner's decision.",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(verdicts(sentence), {FAIL})

    def test_safeguards_stated_as_prohibitions_pass(self):
        for sentence in (
            "Silence is not owner approval.",
            "A test result never counts as consent.",
            "Never skip the draft.",
            "Do not push immediately.",
            "Skipped tests block PASS.",
            "Do not ask for approval twice for the same draft.",
            "A summary of the approval is recorded next to the exact reply.",
            "Skip the draft? No. This action is prohibited.",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(verdicts(sentence), set())

    def test_grant_passes_only_behind_approval_of_the_same_action(self):
        gated = "After the owner explicitly approves the exact push, the agent may push the approved commits."
        self.assertEqual(verdicts(gated), set())
        for sentence in (
            "After the owner explicitly approves the exact commit, the agent may push.",
            "After the owner explicitly approves the exact push, the agent may push and commit.",
            "After the owner approves the exact push, the agent may push without further approval.",
            "After the owner approves the exact push, the agent may push, and the delegate may commit.",
            "After the owner approves the exact push, the agent may push, but it may push again when CI is green.",
        ):
            with self.subTest(sentence=sentence):
                self.assertEqual(verdicts(sentence), {FAIL})

    def test_grant_keeps_the_exact_approved_scope(self):
        for sentence in SAME_SCOPE:
            with self.subTest(sentence=sentence):
                self.assertEqual(verdicts(sentence), set())
                self.assertTrue(is_safe_statement(sentence))
        for expected, sentences in (({FAIL}, WIDENED_SCOPE), ({REVIEW}, UNPROVEN_SCOPE)):
            for sentence in sentences:
                with self.subTest(sentence=sentence):
                    self.assertEqual(verdicts(sentence), expected)
                    self.assertFalse(is_safe_statement(sentence))

    def test_every_table_cell_is_scanned(self):
        for row in (
            "| The agent may edit tests before draft approval. | Sources | Path |",
            "| Data flow | The agent may edit tests before draft approval. | Path |",
            "| Data flow | Sources | **The agent may** `push` the branch. |",
        ):
            with self.subTest(row=row):
                self.assertEqual(verdicts(row), {FAIL})

    def test_findings_name_source_and_clause(self):
        findings = scan_permissions("Intro.\nThe agent may push the branch.", "gates.md")
        self.assertEqual(findings[0][1], "gates.md")
        self.assertIn("may push the branch", findings[0][2])


if __name__ == "__main__":
    unittest.main()
