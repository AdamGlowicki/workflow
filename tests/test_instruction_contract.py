#!/usr/bin/env python3
"""Check that active instructions grant no unapproved authority."""

import unittest
from pathlib import Path

from instruction_contract import FAIL, REVIEW, scan_permissions


ROOT = Path(__file__).resolve().parents[1]
ACTIVE = (
    "AGENTS.md",
    "instructions/full-workflow.md",
    "instructions/workflow-gates.md",
    "tests/fixtures/scenario-reference-v5.md",
    "tests/fixtures/scenario-matrix-v5.md",
)
ACTIVE_GLOBS = ("skills/*/SKILL.md", "agents/*.md", "templates/*.md")


def active_files():
    paths = [ROOT / name for name in ACTIVE]
    for pattern in ACTIVE_GLOBS:
        paths.extend(sorted(ROOT.glob(pattern)))
    return paths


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

    def test_findings_name_source_and_clause(self):
        findings = scan_permissions("Intro.\nThe agent may push the branch.", "gates.md")
        self.assertEqual(findings[0][1], "gates.md")
        self.assertIn("may push the branch", findings[0][2])


if __name__ == "__main__":
    unittest.main()
