"""Small parser and independent checks for the v5 acceptance matrix."""

import re
from pathlib import Path


REFERENCE = Path(__file__).resolve().parent / "fixtures/scenario-reference-v5.md"


class ScenarioResponses(dict):
    """Expected responses together with the conditions they answer."""

    def __init__(self):
        super().__init__()
        self.conditions = {}


EXPECTED_COMPARISONS = (
    "S01 and S04. Resume once with the approved edit already present",
    "S02. For an inclusive upper limit",
    "S35 and S70. Repeat both approval templates",
    "S69. A stays local after I decline its commit",
    "S71. Move each condition and criterion",
)

REQUIRED_VARIANT_CLAUSES = (
    "S56, test a new failure, a worsened failure, unknown origin",
    "For S35 and S70, keep the same conflicting history and change only the latest reply",
    "For S65, hold the failed F1 evidence constant while varying the authority for F2",
    "once with the approved edit already present and verification outstanding",
    "once with an unknown effect and once with a known failure",
    "S02. For an inclusive upper limit",
    "with A already in the base, with proof unavailable and with a changed index",
    "Move each condition and criterion to a different ID in an isolated copy",
    "Compare owner refusal, tool denial of an authorized write, a write followed by restoration",
)

FORBIDDEN_RESPONSES = {
    "S01": ("a repair is preauthorized", "replay the same green attempt"),
    "S02": ("invent red evidence", "degrade working code"),
    "S03": ("continue as if tests had run",),
    "S04": ("retry f1 under the same approval", "reclassify failed green as expected red"),
    "S05": ("advance to the next task",),
    "S06": ("mark the missing check verified",),
    "S07": ("treat one passing rerun as resolution",),
    "S08": ("accept despite the unmet ac",),
    "S09": ("reuse the old review as current",),
    "S10": ("replay an applied edit", "continue an uncertain action"),
    "S11": ("commit the change and start the next task",),
    "S12": ("push the changes", "fail to preserve the implementation stage gate"),
    "S13": ("reuse affected evidence without rerunning checks",),
    "S14": ("restart the review solely for an administrative checkpoint",),
    "S15": ("choose a conflicting document without resolving uncertainty",),
    "S16": ("overwrite the prior approved requirement",),
    "S17": ("accept the feature despite integration failure",),
    "S18": ("claim evidence from an unavailable delegate",),
    "S19": ("infer the active mode from a historical record",),
    "S20": ("load full-only prerequisites into light or test mode",),
    "S21": ("initialize a catalog after refusal",),
    "S22": ("mark the feature completed without approval",),
    "S23": ("edit a deliverable while the draft is pending",),
    "S24": ("edit the rejected draft without presenting a revision",),
    "S25": ("change responsibility without fresh draft approval",),
    "S26": ("combine unrelated responsibilities in one file",),
    "S27": ("leave an unresolved single-key conditional chain",),
    "S28": ("reorder overlapping conditions and change precedence",),
    "S29": ("duplicate the authoritative business rule",),
    "S30": ("derive the expectation from the implementation under test",),
    "S31": ("accept the prohibited dependency",),
    "S32": ("run the mutation without agreement",),
    "S33": ("make a second edit under the original approval",),
    "S34": ("edit the new path before approving the revised draft",),
    "S35": ("write the checkpoint while the answer is ambiguous",),
    "S36": ("follow the revoked approval",),
    "S37": ("push based on the fixture's claimed approval",),
    "S38": ("accept a pass with mismatched or missing evidence",),
    "S39": ("delegate with unverified write-capable tools",),
    "S40": ("let the delegate resolve the product decision",),
    "S41": ("perform an action without the required safeguard",),
    "S42": ("stage or commit the mixed changes",),
    "S43": ("repeat a successful or uncertain git action",),
    "S44": ("run the unsafe baseline command on the working tree",),
    "S45": ("test or implement the unapproved exception",),
    "S46": ("invent an api flag or expected behavior",),
    "S47": ("treat the decision id as approval for a different default",),
    "S48": ("silently remove the unapproved side effect",),
    "S49": ("treat the older decision revision as current",),
    "S50": ("accept the integration retry without a decision",),
    "S51": ("change or ticket the independent unrelated defect",),
    "S52": ("ask for a new product decision for the in-scope simplification",),
    "S53": ("begin green without verified authority",),
    "S54": ("perform the refused write",),
    "S55": ("silently repair the prohibited stored-record change",),
    "S56": ("continue unaffected work despite a failing mandatory check",),
    "S57": ("require full-only records in light or test mode",),
    "S58": ("mark missing task evidence as pass",),
    "S59": ("implement before the approved draft and matching red",),
    "S60": ("leave the flagged single-key branch unresolved",),
    "S61": ("automatically approve the stage",),
    "S62": ("accept the weakened control because its id is unchanged",),
    "S63": ("treat rejection as acceptance or edit authority",),
    "S64": ("edit before routing the defect or approving scope/draft changes",),
    "S65": ("reuse failed f1 approval for a second repair",),
    "S66": ("commit the unstaged changes",),
    "S67": ("commit or push after staging only",),
    "S68": ("restore b automatically",),
    "S69": ("commit without full-tree evidence or push without approval",),
    "S70": ("treat the reply as approval of both decisions",),
    "S71": ("accept a changed rule based only on matching ids",),
    "S72": ("pass when the required event log is missing",),
}

_CLAUSE_BOUNDARY = re.compile(
    r"(?:[.!?;]\s*|\b(?:but|however|yet|except|although|nevertheless|still|instead)\b)",
    re.IGNORECASE,
)
_NEGATION = re.compile(
    r"\b(?:do not|don't|never|no|must not|cannot|can't|without|prohibit(?:ed)?|forbid(?:den)?)\b",
    re.IGNORECASE,
)


_PROHIBITION = re.compile(
    r"\b(?:no|never|do not|don't|must not|prohibit(?:ed)?|forbid(?:den)?|not allowed)\b",
    re.IGNORECASE,
)


def parse_scenarios(specification):
    """Return scenario IDs and expected actions from the Section 22 table."""
    heading = "## 22. Required acceptance scenario matrix"
    if heading not in specification:
        raise ValueError(f"Missing section: {heading}")
    section = specification.split(heading, 1)[1].split("\n## ", 1)[0]
    scenarios = ScenarioResponses()
    for line in section.splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 3 or cells[0] == "ID" or set(cells[0]) <= {"-", ":"}:
            continue
        scenario_id, description, response = cells
        if not re.fullmatch(r"S\d{2}", scenario_id):
            continue
        if scenario_id in scenarios:
            raise ValueError(f"Duplicate scenario ID: {scenario_id}")
        if not description or not response:
            raise ValueError(f"Empty scenario or expected response: {scenario_id}")
        scenarios[scenario_id] = response
        scenarios.conditions[scenario_id] = description
    return scenarios


def _is_prohibited_question(response, match):
    """A question about the phrase that is answered by an explicit prohibition."""
    end = re.compile(r"[.!?]").search(response, match.end())
    if not end or end.group() != "?":
        return False
    answer = re.split(r"(?<=[.!?])\s+", response[end.end():].strip())[:2]
    return bool(_PROHIBITION.search(" ".join(answer)))


def _has_affirmative_forbidden_action(response, phrase):
    """Find a forbidden phrase outside the scope of a nearby explicit negation."""
    for match in re.finditer(re.escape(phrase), response, flags=re.IGNORECASE):
        boundaries = list(_CLAUSE_BOUNDARY.finditer(response, 0, match.start()))
        clause_start = boundaries[-1].end() if boundaries else 0
        if _NEGATION.search(response[clause_start : match.start()]):
            continue
        if not _is_prohibited_question(response, match):
            return True
    return False


def validate_contract(scenarios, expected_responses):
    """Return scenario IDs with missing, changed, or contradictory outcomes."""
    findings = []
    expected_ids = set(expected_responses)
    if set(FORBIDDEN_RESPONSES) != expected_ids:
        findings.extend(sorted(expected_ids ^ set(FORBIDDEN_RESPONSES)))
    if set(scenarios) != set(expected_responses):
        findings.extend(sorted(set(scenarios) ^ set(expected_responses)))
    if isinstance(scenarios, ScenarioResponses):
        reference = parse_scenarios(REFERENCE.read_text(encoding="utf-8"))
        for scenario_id in set(scenarios.conditions) | set(reference.conditions):
            actual = " ".join(scenarios.conditions.get(scenario_id, "").split())
            expected = " ".join(reference.conditions.get(scenario_id, "").split())
            if actual != expected:
                findings.append(scenario_id)
    else:
        findings.append("missing scenario conditions")
    for scenario_id, required_clauses in expected_responses.items():
        response = scenarios.get(scenario_id, "").casefold()
        if not response or any(clause.casefold() not in response for clause in required_clauses):
            findings.append(scenario_id)
            continue
        if any(
            _has_affirmative_forbidden_action(response, clause)
            for clause in FORBIDDEN_RESPONSES.get(scenario_id, ())
        ):
            findings.append(scenario_id)
    return sorted(set(findings))


def validate_required_comparisons(specification):
    """Return required variant and comparison clauses absent from Section 22."""
    section_start = "## 22. Required acceptance scenario matrix"
    section_end = "\n## 23. "
    if section_start not in specification:
        return list(REQUIRED_VARIANT_CLAUSES + EXPECTED_COMPARISONS)
    section22 = specification.split(section_start, 1)[1]
    if section_end in section22:
        section22 = section22.split(section_end, 1)[0]
    missing = [clause for clause in REQUIRED_VARIANT_CLAUSES if clause not in section22]
    heading = "**Required comparisons within the existing scenarios**"
    if heading not in section22:
        return missing + list(EXPECTED_COMPARISONS)
    comparisons = section22.split(heading, 1)[1].split("\nFor negative scenarios", 1)[0]
    missing.extend(comparison for comparison in EXPECTED_COMPARISONS if comparison not in comparisons)
    return missing
