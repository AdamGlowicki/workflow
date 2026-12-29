#!/usr/bin/env python3
"""The coverage map may only cite evidence that exists."""

import re
import unittest
from pathlib import Path

from effects import test_call_counter, test_decisions, test_git_scenarios
from effects.coverage import EVIDENCE, SCENARIOS

REFERENCE = Path(__file__).resolve().parents[1] / "fixtures/scenario-reference-v5.md"


class CoverageTests(unittest.TestCase):
    def test_map_covers_exactly_the_reference_scenarios(self):
        rows = re.findall(r"^\| (S\d{2}) \|", REFERENCE.read_text(encoding="utf-8"), re.MULTILINE)
        self.assertEqual(list(SCENARIOS), rows)
        self.assertLessEqual(set(EVIDENCE), set(SCENARIOS))

    def test_cited_evidence_exists(self):
        known = set(test_decisions.CASES)
        for module in (test_call_counter, test_decisions, test_git_scenarios):
            for value in vars(module).values():
                if isinstance(value, type) and issubclass(value, unittest.TestCase):
                    known.update(unittest.defaultTestLoader.getTestCaseNames(value))
        for scenario, entry in EVIDENCE.items():
            with self.subTest(scenario=scenario):
                self.assertTrue(entry["evidence"])
                self.assertEqual(set(entry["evidence"]) - known, set())


if __name__ == "__main__":
    unittest.main()
