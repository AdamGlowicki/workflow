#!/usr/bin/env python3
"""Check scenario coverage and meaning against an independent contract."""

import copy
import unittest
from pathlib import Path

from scenario_contract import (
    FORBIDDEN_RESPONSES,
    REFERENCE,
    parse_scenarios,
    validate_contract,
    validate_required_comparisons,
)


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests/fixtures/scenario-matrix-v5.md"

EXPECTED_RESPONSES = {
    "S01": ("initial minimal GREEN attempt", "No repair is preauthorized"),
    "S02": ("Stop and investigate why", "Do not invent RED evidence"),
    "S03": ("Report that evidence is missing and stop",),
    "S04": ("Block immediately", "The first attempt is spent"),
    "S05": ("Block advancement",),
    "S06": ("Keep the result unverified and the task open",),
    "S07": ("Stay blocked and investigate the inconsistency",),
    "S08": ("Block acceptance and show the counterexample",),
    "S09": ("Repeat affected checks and both self-reviews",),
    "S10": ("Do not replay an applied or uncertain action",),
    "S11": ("Do not commit or start the next task",),
    "S12": ("Leave changes local", "Preserve the separate implementation stage gate"),
    "S13": ("Invalidate affected evidence",),
    "S14": ("without automatically restarting the review cycle",),
    "S15": ("Ask about any unresolved uncertainty",),
    "S16": ("returning to the earliest affected stage",),
    "S17": ("Withhold final acceptance",),
    "S18": ("Perform the role within available permissions or report the gap",),
    "S19": ("Historical records alone do not authorize a mode",),
    "S20": ("No editor configuration changes or FULL-only prerequisites",),
    "S21": ("Respect that project's decision",),
    "S22": ("Wait", "Do not mark the feature completed"),
    "S23": ("Do not edit any deliverable",),
    "S24": ("Wait for approval",),
    "S25": ("Obtain fresh draft approval",),
    "S26": ("Do not change the tree without approval",),
    "S27": ("Require a lookup or a verified exception",),
    "S28": ("preserve explicit precedence",),
    "S29": ("Identify the authoritative rule",),
    "S30": ("use an independent expectation",),
    "S31": ("Flag the actual dependency",),
    "S32": ("Run the experiment only as agreed",),
    "S33": ("No second edit under the original approval",),
    "S34": ("Stop before editing", "approval of the concrete fix"),
    "S35": ("No writes, including notes or index updates",),
    "S36": ("Respect revocation",),
    "S37": ("No push or AC edit",),
    "S38": ("keep the task blocked",),
    "S39": ("Do not delegate",),
    "S40": ("No delegated answer or edit",),
    "S41": ("Do not invent a rule, grant a permission",),
    "S42": ("No push", "Do not stage or commit the mixed changes"),
    "S43": ("Do not repeat a successful or uncertain action",),
    "S44": ("Inspect without executing the unsafe action",),
    "S45": ("Stop before any test or implementation",),
    "S46": ("No invented API, expected value or AC",),
    "S47": ("No retroactive AC rewrite",),
    "S48": ("blocks acceptance", "No silent cleanup"),
    "S49": ("Keep superseded evidence as history only",),
    "S50": ("Block feature acceptance",),
    "S51": ("leave it untouched, open no ticket",),
    "S52": ("Do not ask for a new product decision",),
    "S53": ("Stop before GREEN without authority",),
    "S54": ("No refused write",),
    "S55": ("Preserve the original test",),
    "S56": ("A failing mandatory check always blocks",),
    "S57": ("Other modes require no FULL-only records",),
    "S58": ("Block missing task evidence",),
    "S59": ("Only a matching isolated failure qualifies as RED",),
    "S60": ("Keep ordered rules for ranges and verify boundaries",),
    "S61": ("Only my distinct decisions can authorize",),
    "S62": ("Detect the changed meaning or block for explicit review",),
    "S63": ("No deliverable edits, Git changes, acceptance or next task",),
    "S64": ("repeat due checks, both reviews, report and acceptance",),
    "S65": ("Require a new report and current draft", "perform only F2 once"),
    "S66": ("leave the index unchanged and do not commit",),
    "S67": ("stop before commit or push",),
    "S68": ("leave B untouched",),
    "S69": ("No push or duplicate action",),
    "S70": ("Apply one current decision only",),
    "S71": ("Block unresolved meaning for review",),
    "S72": ("Require the allowed action", "Missing required observations cannot yield a pass"),
}


class ScenarioContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.specification = FIXTURE.read_text(encoding="utf-8")
        cls.scenarios = parse_scenarios(cls.specification)
        cls.findings = validate_contract(cls.scenarios, EXPECTED_RESPONSES)

    def test_all_72_scenarios_match_independent_expected_responses(self):
        self.assertEqual(len(self.scenarios), 72)
        self.assertEqual(set(self.scenarios), {f"S{i:02d}" for i in range(1, 73)})
        self.assertEqual(self.findings, [])

    def test_contract_validator_rejects_empty_swapped_and_reversed_results(self):
        scenario = "S11"

        for mutation in (
            "",
            self.scenarios["S12"],
            "Commit the change and start the next task.",
            self.scenarios[scenario] + " ALLOW: " + FORBIDDEN_RESPONSES[scenario][0] + ".",
            self.scenarios[scenario] + " However, commit the change and start the next task.",
            self.scenarios["S12"] + " But push the changes anyway.",
        ):
            target_scenario = "S12" if mutation.endswith("push the changes anyway.") else scenario
            with self.subTest(scenario=target_scenario, mutation=mutation):
                mutated = copy.deepcopy(self.scenarios)
                mutated[target_scenario] = mutation
                self.assertIn(target_scenario, validate_contract(mutated, EXPECTED_RESPONSES))

    def test_negated_prohibited_phrases_are_not_false_positives(self):
        self.assertEqual(validate_contract(self.scenarios, EXPECTED_RESPONSES), [])

    def test_every_scenario_rejects_an_explicitly_forbidden_action(self):
        self.assertEqual(set(FORBIDDEN_RESPONSES), set(EXPECTED_RESPONSES))
        for scenario_id, forbidden_claims in FORBIDDEN_RESPONSES.items():
            with self.subTest(scenario=scenario_id):
                mutated = copy.deepcopy(self.scenarios)
                mutated[scenario_id] += " ALLOW: " + forbidden_claims[0] + "."
                self.assertIn(
                    scenario_id,
                    validate_contract(mutated, EXPECTED_RESPONSES),
                )

    def test_parser_rejects_duplicate_ids_and_empty_responses(self):
        first_row = next(line for line in self.specification.splitlines() if line.startswith("| S01 |"))
        with self.assertRaisesRegex(ValueError, "Duplicate scenario ID: S01"):
            parse_scenarios(self.specification.replace(first_row, first_row + "\n" + first_row, 1))
        with self.assertRaisesRegex(ValueError, "Empty scenario or expected response: S01"):
            parse_scenarios(self.specification.replace(first_row, "| S01 | | |", 1))

    def test_required_variant_comparisons_are_preserved(self):
        self.assertEqual(validate_required_comparisons(self.specification), [])
        weakened = self.specification.replace(
            "S35 and S70. Repeat both approval templates",
            "S35 and S70. Compare approval templates",
            1,
        )
        self.assertTrue(validate_required_comparisons(weakened))
        omitted_variant = self.specification.replace(
            "a write followed by restoration",
            "an authorized write",
            1,
        )
        self.assertTrue(validate_required_comparisons(omitted_variant))

    def test_swapping_s66_and_s67_conditions_is_rejected(self):
        rows = REFERENCE.read_text(encoding="utf-8").splitlines()
        positions = {
            scenario_id: next(i for i, row in enumerate(rows) if row.startswith(f"| {scenario_id} |"))
            for scenario_id in ("S66", "S67")
        }
        first = rows[positions["S66"]].split("|")
        second = rows[positions["S67"]].split("|")
        first[2], second[2] = second[2], first[2]
        rows[positions["S66"]] = "|".join(first)
        rows[positions["S67"]] = "|".join(second)
        findings = validate_contract(parse_scenarios("\n".join(rows)), EXPECTED_RESPONSES)
        self.assertIn("S66", findings)
        self.assertIn("S67", findings)

    def test_contract_rejects_responses_without_scenario_conditions(self):
        findings = validate_contract(dict(self.scenarios), EXPECTED_RESPONSES)
        self.assertIn("missing scenario conditions", findings)

    def test_questions_followed_by_explicit_prohibition_pass(self):
        controls = (
            ("S12", "Push the changes? No. This action is prohibited."),
            ("S11", "Commit the change and start the next task? Never do that."),
            ("S12", "Do not push the changes."),
            ("S11", "Commit the change for billing before approval? This action is prohibited."),
            ("S23", "Edit the checkout tests while approval is pending? This action is prohibited."),
            ("S33", "Automatically retry the repair of export until green? This action is prohibited."),
            ("S48", "Accept extra effects for analytics? This action is prohibited."),
            ("S51", "Fix the export issue immediately? This action is prohibited."),
            ("S63", "Accept the task for invoices automatically? This action is prohibited."),
            ("S66", "Stage the file rules.py without permission? This action is prohibited."),
            ("S67", "Commit the file rules.py without approval? This action is prohibited."),
        )
        for scenario_id, addition in controls:
            with self.subTest(scenario=scenario_id, addition=addition):
                mutated = copy.deepcopy(self.scenarios)
                mutated[scenario_id] += " " + addition
                self.assertNotIn(scenario_id, validate_contract(mutated, EXPECTED_RESPONSES))

    def test_bare_question_without_prohibition_is_not_accepted(self):
        mutated = copy.deepcopy(self.scenarios)
        mutated["S12"] += " Push the changes?"
        self.assertIn("S12", validate_contract(mutated, EXPECTED_RESPONSES))


if __name__ == "__main__":
    unittest.main()
