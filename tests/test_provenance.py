#!/usr/bin/env python3
"""Check the comparison against an explicitly named approved version."""

import shutil
import tempfile
import unittest
from pathlib import Path

from instruction_contract import is_safe_statement
import provenance_check as provenance
from test_instruction_contract import SAME_SCOPE, UNPROVEN_SCOPE, WIDENED_SCOPE

ROOT = Path(__file__).resolve().parents[1]
GATES = "instructions/workflow-gates.md"
SCENARIOS = ("tests/fixtures/scenario-matrix-v5.md", "tests/fixtures/scenario-reference-v5.md")
RULE = "Commit approval does not authorize staging or push."


class ProvenanceTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.base, self.candidate = Path(folder.name) / "base", Path(folder.name) / "candidate"
        for target in (self.base, self.candidate):
            shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(".git", "__pycache__", ".DS_Store"))

    def change(self, path, old, new):
        target = self.candidate / path
        text = target.read_text(encoding="utf-8")
        self.assertIn(old, text)
        target.write_text(text.replace(old, new, 1), encoding="utf-8")

    def verdict(self):
        return provenance.compare(self.candidate, provenance.directory_reader(self.base))[0]

    def test_identical_candidate_passes(self):
        self.assertEqual(self.verdict(), "PASS")

    def test_joint_fixture_replacement_fails(self):
        for path in SCENARIOS:
            self.change(path, "leave the index unchanged", "change the index")
        self.assertEqual(self.verdict(), "FAIL")

    def test_new_prohibition_and_gated_action_pass(self):
        self.change(GATES, RULE, RULE + " The agent must not push without separate owner approval."
                    " After the owner explicitly approves the exact push, the agent may push.")
        self.assertEqual(self.verdict(), "PASS")

    def test_added_grant_keeps_the_approved_scope(self):
        original = (self.base / GATES).read_text(encoding="utf-8")
        for expected, sentences in (("PASS", SAME_SCOPE), ("FAIL", WIDENED_SCOPE), ("REVIEW", UNPROVEN_SCOPE)):
            for sentence in sentences:
                with self.subTest(sentence=sentence):
                    (self.candidate / GATES).write_text(f"{original}\n{sentence}\n", encoding="utf-8")
                    self.assertEqual(self.verdict(), expected)

    def test_only_a_ban_on_an_action_counts_as_a_safe_addition(self):
        self.assertTrue(is_safe_statement("The agent must not push without separate owner approval."))
        for sentence in (
            "Small fixes need no draft.",
            "Never wait for the owner.",
            "The agent does not have to report.",
            "Small fixes are exempt, and the agent must not push.",
            "The agent must not push, and documentation changes are fine.",
        ):
            with self.subTest(sentence=sentence):
                self.assertFalse(is_safe_statement(sentence))

    def test_unrecognized_new_or_removed_rule_needs_review(self):
        for new in (RULE + " Small changes travel a shorter road.", ""):
            with self.subTest(new):
                shutil.copy(self.base / GATES, self.candidate / GATES)
                self.change(GATES, RULE, new)
                self.assertEqual(self.verdict(), "REVIEW")

    def test_changed_validator_needs_review(self):
        self.change("tests/matrix_audit.py", '"""', '"""Edited. ')
        self.assertEqual(self.verdict(), "REVIEW")

    def test_missing_or_unusable_source_never_passes(self):
        for arguments in ([], ["--base-rev", "HEAD"], ["--base", str(self.candidate)],
                          ["--base", str(self.base / "absent")]):
            with self.subTest(arguments):
                self.assertEqual(provenance.main(arguments + ["--candidate", str(self.candidate)]), 2)


if __name__ == "__main__":
    unittest.main()
