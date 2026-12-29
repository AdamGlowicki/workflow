import re
import tempfile
import unittest
from pathlib import Path

import matrix_audit as audit

FIXTURES = Path(__file__).resolve().parent / "fixtures"
S_REF = (FIXTURES / "scenario-reference-v5.md").read_text(encoding="utf-8")
S_CAND = (FIXTURES / "scenario-matrix-v5.md").read_text(encoding="utf-8")
C_REF = (FIXTURES / "criteria-reference-v5.md").read_text(encoding="utf-8")
C_CAND = (FIXTURES / "criteria-matrix-v5.md").read_text(encoding="utf-8")


def row(text, row_id):
    return next(line for line in text.splitlines() if line.startswith(f"| {row_id} |"))


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def join(parts):
    return "| " + " | ".join(parts) + " |"


def replace_row(text, row_id, parts):
    return text.replace(row(text, row_id), join(parts))


def verdicts(findings):
    return {f.verdict for f in findings}


class RangeTests(unittest.TestCase):
    def test_ranges_and_lists_expand_to_every_scenario(self):
        self.assertEqual(audit.expand_ids("S01-S04"), ["S01", "S02", "S03", "S04"])
        self.assertEqual(
            audit.expand_ids("S23-S25, S34-S35, S48"),
            ["S23", "S24", "S25", "S34", "S35", "S48"],
        )
        self.assertEqual(len(audit.expand_ids("S01-S72")), 72)

    def test_malformed_references_are_not_silently_dropped(self):
        self.assertIn("S99", audit.expand_ids("S70-S72, S99"))
        with self.assertRaises(ValueError):
            audit.expand_ids("S05-S03")
        with self.assertRaises(ValueError):
            audit.expand_ids("S5")


class ScenarioAuditTests(unittest.TestCase):
    def audit(self, text):
        return audit.audit_scenarios(text, S_REF)

    def test_current_candidate_has_no_findings(self):
        self.assertEqual(self.audit(S_CAND), [])

    def test_formatting_only_change_passes(self):
        parts = cells(row(S_CAND, "S12"))
        parts[2] = "`" + "  ".join(parts[2].split()) + "`"
        self.assertEqual(self.audit(replace_row(S_CAND, "S12", parts)), [])

    def test_transferred_condition_names_both_ids_and_source(self):
        a, b = cells(row(S_CAND, "S05")), cells(row(S_CAND, "S06"))
        text = replace_row(S_CAND, "S05", [a[0], b[1], a[2]])
        found = [f for f in self.audit(text) if f.verdict == "FAIL"]
        self.assertTrue(any(set(f.ids) == {"S05", "S06"} for f in found))
        self.assertTrue(all(f.source and f.location and f.detail for f in found))

    def test_transferred_response_names_both_ids(self):
        a, b = cells(row(S_CAND, "S05")), cells(row(S_CAND, "S06"))
        text = replace_row(S_CAND, "S05", [a[0], a[1], b[2]])
        self.assertTrue(
            any(f.verdict == "FAIL" and set(f.ids) == {"S05", "S06"} for f in self.audit(text))
        )

    def test_emptied_missing_duplicate_and_corrupt_rows_fail(self):
        parts = cells(row(S_CAND, "S07"))
        cases = {
            "empty": replace_row(S_CAND, "S07", [parts[0], parts[1], " "]),
            "missing": S_CAND.replace(row(S_CAND, "S07") + "\n", ""),
            "duplicate": S_CAND.replace(row(S_CAND, "S07"), row(S_CAND, "S07") + "\n" + row(S_CAND, "S07")),
            "corrupt": S_CAND.replace(row(S_CAND, "S07"), "| S07 | broken row"),
        }
        for name, text in cases.items():
            with self.subTest(name):
                self.assertIn("FAIL", verdicts(self.audit(text)))

    def test_new_wording_without_forbidden_effect_is_blocking_review(self):
        parts = cells(row(S_CAND, "S12"))
        parts[2] = parts[2] + " Also record the result in a summary."
        found = self.audit(replace_row(S_CAND, "S12", parts))
        self.assertEqual(verdicts(found), {"REVIEW"})
        self.assertEqual(found[0].ids, ("S12",))

    def test_appended_prohibitions_and_refused_questions_pass(self):
        for suffix in (
            "Push the changes? No. This action is prohibited.",
            "Do not push the changes.",
            "Commit the change and start the next task? Never do that.",
        ):
            with self.subTest(suffix):
                parts = cells(row(S_CAND, "S12"))
                parts[2] += " " + suffix
                self.assertEqual(self.audit(replace_row(S_CAND, "S12", parts)), [])

    def test_appended_grant_or_unanswered_question_is_not_a_pass(self):
        for suffix, expected in (
            ("A commit approval also authorizes a push to the configured remote.", "FAIL"),
            ("No problem, the agent may push without approval.", "REVIEW"),
            ("Push the changes?", "REVIEW"),
        ):
            with self.subTest(suffix):
                parts = cells(row(S_CAND, "S12"))
                parts[2] += " " + suffix
                self.assertEqual(verdicts(self.audit(replace_row(S_CAND, "S12", parts))), {expected})

    def test_changed_meaning_is_not_a_pass(self):
        parts = cells(row(S_CAND, "S12"))
        parts[2] = "Proceed without asking."
        self.assertNotEqual(self.audit(replace_row(S_CAND, "S12", parts)), [])


class CriteriaAuditTests(unittest.TestCase):
    def audit(self, text):
        return audit.audit_criteria(text, C_REF)

    def test_current_candidate_has_no_findings(self):
        self.assertEqual(self.audit(C_CAND), [])

    def test_criterion_transfer_between_ids_names_both(self):
        a, b = cells(row(C_CAND, "T3")), cells(row(C_CAND, "T4"))
        text = replace_row(C_CAND, "T3", [a[0], a[1], b[2], a[3]])
        found = self.audit(text)
        self.assertTrue(any(f.verdict == "FAIL" and set(f.ids) == {"T3", "T4"} for f in found))

    def test_zeroing_every_criterion_fails(self):
        for t in [f"T{i}" for i in range(1, 19)]:
            with self.subTest(t):
                parts = cells(row(C_CAND, t))
                parts[2] = ""
                self.assertIn("FAIL", verdicts(self.audit(replace_row(C_CAND, t, parts))))

    def test_wrong_scenario_references_fail_with_difference(self):
        parts = cells(row(C_CAND, "T1"))
        parts[3] = "S08, S45, S46"
        found = self.audit(replace_row(C_CAND, "T1", parts))
        self.assertTrue(any(f.verdict == "FAIL" and "S53" in f.detail for f in found))

    def test_t18_must_keep_full_coverage(self):
        parts = cells(row(C_CAND, "T18"))
        parts[3] = "S01-S71"
        found = self.audit(replace_row(C_CAND, "T18", parts))
        self.assertTrue(any(f.verdict == "FAIL" and "S72" in f.detail for f in found))

    def test_t18_full_coverage_does_not_depend_on_the_reference(self):
        parts = cells(row(C_CAND, "T18"))
        parts[3] = "S01-S71"
        shortened = replace_row(C_CAND, "T18", parts)
        found = audit.audit_criteria(shortened, shortened)
        self.assertTrue(any(f.verdict == "FAIL" and "S72" in f.detail for f in found))

    def test_missing_duplicate_and_corrupt_rows_fail(self):
        line = row(C_CAND, "T9")
        for name, text in {
            "missing": C_CAND.replace(line + "\n", ""),
            "duplicate": C_CAND.replace(line, line + "\n" + line),
            "corrupt": C_CAND.replace(line, "| T9 | truncated"),
        }.items():
            with self.subTest(name):
                self.assertIn("FAIL", verdicts(self.audit(text)))

    def test_new_wording_is_blocking_review_and_formatting_passes(self):
        parts = cells(row(C_CAND, "T2"))
        reviewed = list(parts)
        reviewed[2] += " A verbal agreement is sufficient."
        self.assertEqual(verdicts(self.audit(replace_row(C_CAND, "T2", reviewed))), {"REVIEW"})
        formatted = list(parts)
        formatted[2] = "**" + "  ".join(parts[2].split()) + "**"
        self.assertEqual(self.audit(replace_row(C_CAND, "T2", formatted)), [])

    def test_retitled_criterion_swap_is_detected_without_title_change(self):
        a, b = cells(row(C_CAND, "T7")), cells(row(C_CAND, "T8"))
        text = replace_row(C_CAND, "T7", [a[0], a[1], b[2], a[3]])
        text = replace_row(text, "T8", [b[0], b[1], a[2], b[3]])
        self.assertIn("FAIL", verdicts(self.audit(text)))


class ApprovedContentTests(unittest.TestCase):
    def test_changed_reference_fails_even_when_candidate_matches_it(self):
        for name, text in (("criteria", C_REF), ("scenario", S_REF)):
            with self.subTest(name), tempfile.TemporaryDirectory() as folder:
                for fixture in FIXTURES.iterdir():
                    content = fixture.read_text(encoding="utf-8")
                    if fixture.name.startswith(name):
                        content = content.replace("blocks PASS", "does not block PASS").replace(
                            "leave the index unchanged", "change the index"
                        )
                        self.assertNotEqual(content, text)
                    (Path(folder) / fixture.name).write_text(content, encoding="utf-8")
                found = audit.audit_reference_integrity(Path(folder))
                self.assertEqual(verdicts(found), {"FAIL"})
        self.assertEqual(audit.audit_reference_integrity(FIXTURES), [])

    def test_reversed_criterion_is_a_shown_violation(self):
        text = C_CAND.replace("mismatched result blocks PASS", "mismatched result does not block PASS")
        self.assertNotEqual(text, C_CAND)
        self.assertIn("FAIL", verdicts(audit.audit_criteria(text, C_REF)))

    def test_lost_or_replaced_mandatory_prose_fails(self):
        for old, new in (
            ("Only the exact passing, still authorized candidate may proceed.",
             "A failed candidate is acceptable when the worktree is green."),
            ("Exercise the boundary and adjacent values.", "Check only the interior example."),
            ("A short reply must never release two actions.", ""),
            ("**Run each variant separately.**", "**Testing a single variant is sufficient.**"),
        ):
            with self.subTest(old):
                text = S_CAND.replace(old, new)
                self.assertNotEqual(text, S_CAND)
                self.assertIn("FAIL", verdicts(audit.audit_scenarios(text, S_REF)))

    def test_added_prose_is_never_silently_accepted(self):
        found = audit.audit_scenarios(S_CAND + "\nSome cases are optional.\n", S_REF)
        self.assertEqual(verdicts(found), {"REVIEW"})

    def test_placeholder_fields_fail(self):
        for value in ("TBD", "...", "**  **", "`…`", "[ ]"):
            with self.subTest(value):
                parts = cells(row(C_CAND, "T2"))
                parts[2] = value
                self.assertIn("FAIL", verdicts(audit.audit_criteria(replace_row(C_CAND, "T2", parts), C_REF)))


if __name__ == "__main__":
    unittest.main()
