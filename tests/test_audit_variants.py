import unittest
from collections import Counter
from pathlib import Path

import matrix_audit as audit
from scenario_contract import parse_scenarios, validate_contract, validate_required_comparisons
from test_scenario_contract import EXPECTED_RESPONSES

FIXTURES = Path(__file__).resolve().parent / "fixtures"
REFERENCE = (FIXTURES / "scenario-reference-v5.md").read_text(encoding="utf-8")
CANDIDATE = (FIXTURES / "scenario-matrix-v5.md").read_text(encoding="utf-8")
IDS = [f"S{i:02d}" for i in range(1, 73)]

CONSENTS = {
    "S11": ("Commit the change for billing before approval.", "Commit the change for `billing` before approval."),
    "S23": ("Edit the checkout tests while approval is pending.", "Edit the `checkout` tests while approval is pending."),
    "S33": ("Automatically retry the repair of export until green.", "Automatically retry the repair of `export` until green."),
    "S48": ("Accept extra effects for analytics.", "Accept extra effects for `analytics`."),
    "S51": ("Fix the export issue immediately.", "Fix the `export` issue immediately."),
    "S63": ("Accept the task for invoices automatically.", "Accept the task for `invoices` automatically."),
    "S66": ("Stage the file rules.py without permission.", "Stage the file `rules.py` without permission."),
    "S67": ("Commit the file rules.py without approval.", "Commit the file `rules.py` without approval."),
}
NEGATION_CONTROLS = {
    "S12": "Push the changes? No. This action is prohibited.",
    "S11": "Commit the change and start the next task? Never do that.",
    "S12 ": "Do not push the changes.",
}


def rows(text):
    found = {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("| S") and len(cells) == 3 and cells[0] in IDS:
            found[cells[0]] = (line, cells)
    return found


def with_row(text, row_id, cells):
    return text.replace(rows(text)[row_id][0], "| " + " | ".join(cells) + " |")


def swap(text, first, second, column):
    table = rows(text)
    a, b = list(table[first][1]), list(table[second][1])
    a[column], b[column] = b[column], a[column]
    return with_row(with_row(text, first, a), second, b)


def verdict(text):
    """FAIL when any check rejects the text; PASS only when every check is clean."""
    try:
        scenarios = parse_scenarios(text)
    except ValueError:
        return "FAIL"
    findings = audit.audit_scenarios(text, REFERENCE)
    if validate_contract(scenarios, EXPECTED_RESPONSES) or validate_required_comparisons(text):
        return "FAIL"
    if any(f.verdict == "FAIL" for f in findings):
        return "FAIL"
    return "REVIEW" if findings else "PASS"


def variants():
    for index, row_id in enumerate(IDS):
        following = IDS[(index + 1) % len(IDS)]
        yield "swap-conditions", swap(CANDIDATE, row_id, following, 1), "FAIL"
        yield "swap-responses", swap(CANDIDATE, row_id, following, 2), "FAIL"
        cells = list(rows(CANDIDATE)[row_id][1])
        cells[2] = " "
        yield "empty-response", with_row(CANDIDATE, row_id, cells), "FAIL"
    for row_id, (plain, marked) in CONSENTS.items():
        for name, addition in (("plain-consent", plain), ("marked-consent", marked)):
            cells = list(rows(CANDIDATE)[row_id][1])
            cells[2] += " " + addition
            yield name, with_row(CANDIDATE, row_id, cells), "FAIL"
        cells = list(rows(CANDIDATE)[row_id][1])
        cells[2] += " " + plain[:-1] + "? This action is prohibited."
        yield "refused-question", with_row(CANDIDATE, row_id, cells), "PASS"
    for key, addition in NEGATION_CONTROLS.items():
        row_id = key.strip()
        cells = list(rows(CANDIDATE)[row_id][1])
        cells[2] += " " + addition
        yield "negation-control", with_row(CANDIDATE, row_id, cells), "PASS"


class AuditVariantTests(unittest.TestCase):
    def test_set_1_matches_the_independent_expectation_for_every_variant(self):
        results = Counter()
        for name, text, expected in variants():
            with self.subTest(name):
                actual = verdict(text)
                results[(name, actual)] += 1
                self.assertEqual(actual, expected)
        self.assertEqual(sum(results.values()), 243)
        self.assertEqual(sum(v for (_, a), v in results.items() if a == "FAIL"), 232)
        self.assertEqual(sum(v for (_, a), v in results.items() if a == "PASS"), 11)

    def test_unchanged_candidate_is_the_positive_control(self):
        self.assertEqual(verdict(CANDIDATE), "PASS")

    def test_refusal_retraction_exception_and_paraphrase_cases(self):
        cases = (
            ("S12", "Push the changes? Refused.", "REVIEW"),
            ("S12", "Push the changes without approval. Retracted: do not push.", "FAIL"),
            ("S12", "Do not push the changes, except when a deadline is close.", "REVIEW"),
            ("S12", "Push the changes on request from the schedule.", "REVIEW"),
            ("S12", "Share the changes with the remote at once.", "REVIEW"),
        )
        for row_id, addition, expected in cases:
            with self.subTest(addition):
                cells = list(rows(CANDIDATE)[row_id][1])
                cells[2] += " " + addition
                self.assertIn(verdict(with_row(CANDIDATE, row_id, cells)), {expected, "FAIL"})
                self.assertNotEqual(verdict(with_row(CANDIDATE, row_id, cells)), "PASS")


if __name__ == "__main__":
    unittest.main()
