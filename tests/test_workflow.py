#!/usr/bin/env python3
"""Check static workflow structure and cross-document contracts."""

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "brainstorming",
    "grilling",
    "architecture",
    "planning",
    "implementation",
    "code-review",
    "verification",
    "qa-testing",
    "agent-coordination",
    "threat-modeling",
    "migration-rollout-planning",
    "test-driven-development",
    "systematic-debugging",
    "security-review",
    "accessibility-compatibility-checks",
    "exploratory-testing",
)
ROLES = (
    "orchestrator", "architect", "planner", "implementer",
    "reviewer", "verifier", "qa",
)
TEMPLATES = (
    "requirements", "grilling", "architecture", "plan", "implementation",
    "review", "verification", "progress",
)
STAGES = ("architecture", "planning", "implementation", "review", "verification", "completed")
STATUSES = ("in progress", "awaiting decision", "blocked", "completed")


def full_workflow_instructions():
    paths = ("AGENTS.md", "instructions/full-workflow.md", "instructions/workflow-gates.md")
    return "\n".join((ROOT / path).read_text(encoding="utf-8") for path in paths)


def assert_no_obsolete_red_questions(test, tdd, workflow):
    test.assertNotIn("stop after valid red and ask", tdd.lower())
    test.assertNotIn("stop after red and ask whether", workflow.lower())


class WorkflowContractTests(unittest.TestCase):
    def test_commit_approval_never_grants_push(self):
        gates = (ROOT / "instructions/workflow-gates.md").read_text(encoding="utf-8")
        affirmative_grant = re.compile(
            r"\bcommit\s+(?:approval|permission)\s+(?:also\s+)?"
            r"(?:authorizes?|permits?|allows?)\b[^.\n]*\bpush\b",
            re.IGNORECASE,
        )
        self.assertIsNone(affirmative_grant.search(gates))

    def test_requirement_register_has_traceable_ids_and_provenance(self):
        requirements = (ROOT / "templates/requirements.md").read_text(encoding="utf-8")
        brainstorming = (ROOT / "skills/brainstorming/SKILL.md").read_text(encoding="utf-8")

        self.assertIn("## Requirement register", requirements)
        self.assertIn("| Requirement ID |", requirements)
        self.assertIn("| Acceptance criterion ID |", requirements)
        self.assertIn("| Decision ID |", requirements)
        self.assertIn("Source and reference", requirements)
        self.assertIn("Status: `proposed` / `pending decision` / `confirmed` / `rejected` / `superseded`", requirements)
        self.assertIn("A proposal is not an owner decision", brainstorming)
        self.assertIn("For every factual claim that affects a decision", brainstorming)

    def test_grilling_has_versioned_behavior_boundary(self):
        grilling = (ROOT / "templates/grilling.md").read_text(encoding="utf-8")
        skill = (ROOT / "skills/grilling/SKILL.md").read_text(encoding="utf-8")

        self.assertIn("## Versioned behavior summary", grilling)
        for field in (
            "Decision ID", "Revision", "Requirement / AC IDs", "Decision status",
            "Actor, preconditions, and trigger", "Permitted observable result and side effects",
            "Limits, exclusions, and invariants", "Positive evidence", "Counterexample",
            "Open issue and affected tasks", "Owner decision source",
        ):
            with self.subTest(field=field):
                self.assertIn(field, grilling)
        self.assertIn("Keep the full requirement and acceptance-criterion definitions in `requirements.md`", skill)
        self.assertIn("approval applies only to the identified revision", skill)
        self.assertIn("Do not begin design with a material open issue", skill)

    def test_plan_defines_atomic_task_contract_and_evidence_timing(self):
        plan = (ROOT / "templates/plan.md").read_text(encoding="utf-8")
        planning = (ROOT / "skills/planning/SKILL.md").read_text(encoding="utf-8")

        task = plan.split("### T1.", 1)[1].split("\n## ", 1)[0]
        for field in (
            "independently measurable outcome", "Requirement IDs", "Acceptance criterion IDs",
            "Authorized observable effects", "Source decision IDs", "Exclusions and invariants",
            "Preconditions", "Action", "Observable expected result",
            "Independent expected-result source", "Evidence due stage",
        ):
            with self.subTest(field=field):
                self.assertIn(field, task)
        self.assertIn("A task without an independently measurable outcome is not ready for approval", planning)
        self.assertIn("Keep future evidence `PLANNED` until it is due and actually observed", planning)

    def test_full01_milestone_allows_multiple_cases_with_one_task_outcome(self):
        planning = (ROOT / "skills/planning/SKILL.md").read_text(encoding="utf-8")
        plan = (ROOT / "templates/plan.md").read_text(encoding="utf-8")
        decision = (ROOT / "tests/fixtures/workflow-decisions-v1.md").read_text(encoding="utf-8")

        self.assertIn("one independently measurable outcome", planning)
        self.assertIn("1–3 related technical steps", planning)
        self.assertIn("multiple `TC` cases", plan)
        self.assertIn("each case has its own TDD cycle and evidence", plan)
        self.assertIn("one report for the completed task", decision)
        self.assertIn("FULL-01 v1", decision)
        self.assertIn("one independently measurable outcome", decision)

    def test_red01_v1_allows_one_green_attempt_without_per_case_question(self):
        decision = (ROOT / "tests/fixtures/workflow-decisions-v1.md").read_text(encoding="utf-8")
        tdd = (ROOT / "skills/test-driven-development/SKILL.md").read_text(encoding="utf-8")
        gates = (ROOT / "instructions/workflow-gates.md").read_text(encoding="utf-8")
        workflow = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")

        for source in (decision, tdd, gates, workflow):
            with self.subTest(source=source[:60]):
                self.assertIn("RED-01 v1", source)
                self.assertIn("without a further per-case question", source)
                self.assertIn("cannot be retried or used to authorize a repair", source)
        assert_no_obsolete_red_questions(self, tdd, workflow)

    def test_red01_obsolete_prompt_checks_are_case_insensitive(self):
        variants = (
            ("Stop after valid RED and ask", ""),
            ("", "Stop after RED and ask whether"),
        )
        for tdd, workflow in variants:
            with self.subTest(tdd=tdd, workflow=workflow), self.assertRaises(AssertionError):
                assert_no_obsolete_red_questions(self, tdd, workflow)

    def test_git01_v1_acceptance_has_no_routine_git_gate(self):
        decision = (ROOT / "tests/fixtures/workflow-decisions-v1.md").read_text(encoding="utf-8")
        gates = (ROOT / "instructions/workflow-gates.md").read_text(encoding="utf-8")
        workflow = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")
        implementation = (ROOT / "skills/implementation/SKILL.md").read_text(encoding="utf-8")
        template = (ROOT / "templates/implementation.md").read_text(encoding="utf-8")
        role = (ROOT / "agents/implementer.md").read_text(encoding="utf-8")
        architecture = (ROOT / "docs/features/agent-workflow/architecture.md").read_text(encoding="utf-8")

        for source in (decision, gates, workflow, implementation, template, role):
            with self.subTest(source=source[:60]):
                self.assertIn("GIT-01 v1", source)
                self.assertIn("do not prompt for staging, commit, or push", source.lower())
        self.assertIn("present the draft for the next task in the approved plan", gates)
        self.assertIn("separate implementation stage gate", gates)
        self.assertNotIn("ask separately whether to commit", implementation.lower())
        self.assertNotIn("before approval of the next task", template.lower())
        self.assertIn("historical evidence, not current workflow instructions", architecture)

    def test_v5_reference_oracles_remain_immutable_and_v1_overrides_are_explicit(self):
        import matrix_audit

        findings = matrix_audit.audit_reference_integrity(ROOT / "tests/fixtures")
        self.assertEqual(findings, [])
        decision = (ROOT / "tests/fixtures/workflow-decisions-v1.md").read_text(encoding="utf-8")
        for clause in (
            "S11 no longer requires a commit question",
            "S70 no longer treats task acceptance as the trigger for a commit question",
            "T12's “separate Git decisions” applies only when the owner explicitly requests",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, decision)

    def test_progress_checkpoint_recovers_decision_and_attempt_state(self):
        progress = (ROOT / "templates/progress.md").read_text(encoding="utf-8")
        instructions = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")

        for field in (
            "Active task ID:", "Active acceptance criteria and case IDs:",
            "Grilling status and approved revision:", "Current TDD phase and round:",
            "Pending decision type:", "Decision source:",
            "Applicable draft version:", "Report revision:", "Repair proposal and attempt:",
            "First GREEN attempt state:", "Authorization status:", "Last verified effect:",
        ):
            with self.subTest(field=field):
                self.assertIn(field, progress)
        self.assertIn("Next action: [the single action currently permitted", progress)
        self.assertIn("Latest gate: [last verified gate, decision and source", progress)
        self.assertIn("Use `not yet due` only before a field applies", progress)
        self.assertIn("Use `missing` when a value already required at this stage", progress)
        self.assertIn("Ambiguous or superseded replies", instructions)
        self.assertIn("freeze all writes, including checkpoints", instructions)
        self.assertIn("Present an unpersisted checkpoint in the main conversation", instructions)
        self.assertIn("Do not run tests, delegate, or perform the disputed action", instructions)

    def test_implementation_draft_precedes_every_deliverable_edit(self):
        implementation = (ROOT / "templates/implementation.md").read_text(encoding="utf-8")
        skill = (ROOT / "skills/implementation/SKILL.md").read_text(encoding="utf-8")
        role = (ROOT / "agents/implementer.md").read_text(encoding="utf-8")
        instructions = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")

        self.assertIn("## Task implementation draft", implementation)
        for field in (
            "Task ID", "Draft version", "Related decisions", "Exclusions and invariants",
            "Proposed file structure", "File responsibilities", "Data flow",
            "Baseline and deferred checks", "Test and TDD plan", "Final verification",
            "Risks", "Owner decision source",
        ):
            with self.subTest(field=field):
                self.assertIn(field, implementation)
        self.assertIn("before creating or editing any deliverable", skill)
        self.assertIn("including tests, fixtures, templates, or configuration", skill)
        self.assertIn("wait for explicit approval of that exact version", role)
        self.assertIn("A new path, responsibility, contract, dependency or scope requires a revised draft", instructions)

    def test_quality_standards_block_mixed_responsibilities(self):
        instructions = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")
        implementation = (ROOT / "skills/implementation/SKILL.md").read_text(encoding="utf-8")
        review = (ROOT / "skills/code-review/SKILL.md").read_text(encoding="utf-8")

        self.assertIn("## Implementation quality\n", instructions)
        quality = instructions.split("## Implementation quality\n", 1)[1].split("\n## ", 1)[0]
        for principle in ("KISS", "DRY", "SRP", "YAGNI", "one cohesive responsibility"):
            with self.subTest(principle=principle):
                self.assertIn(principle, quality)
        self.assertIn("Apply `Implementation quality`", implementation)
        self.assertIn("A proposed file that combines independent responsibilities blocks draft approval", quality)
        self.assertIn("Recheck KISS, DRY, SRP, and YAGNI", review)

    def test_branching_and_dependency_contract_preserves_decision_shapes(self):
        instructions = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")
        implementation_draft = (ROOT / "templates/implementation.md").read_text(encoding="utf-8")
        review = (ROOT / "skills/code-review/SKILL.md").read_text(encoding="utf-8")

        quality = instructions.split("## Implementation quality\n", 1)[1].split("\n## ", 1)[0]
        for clause in (
            "one discrete key selects a value",
            "dictionary or lookup table",
            "map the key to small named functions",
            "direct guard clause",
            "overlapping predicates",
            "preserve explicit precedence",
            "unknown keys",
            "allowed and prohibited dependencies",
            "dependency cycles",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, quality)
        self.assertIn("Branching logic and dependency direction", implementation_draft)
        self.assertIn("selection logic", review)

    def test_behavior_changes_require_valid_red_and_verified_authority(self):
        tdd = (ROOT / "skills/test-driven-development/SKILL.md").read_text(encoding="utf-8")
        implementation = (ROOT / "skills/implementation/SKILL.md").read_text(encoding="utf-8")
        role = (ROOT / "agents/implementer.md").read_text(encoding="utf-8")
        gates = (ROOT / "instructions/workflow-gates.md").read_text(encoding="utf-8")

        for clause in (
            "every behavior change and bug fix",
            "Markdown instruction",
            "current approved behavior",
            "approved task-draft version for this case",
            "test actually ran",
            "failed for the predicted reason",
            "no unrelated failure",
            "RED-01",
            "FIX-01",
            "owner decision",
            "one case at a time",
            "unexpected initial GREEN",
        ):
            with self.subTest(clause=clause):
                self.assertTrue(clause.lower() in (tdd + implementation + role + gates).lower(), clause)
        self.assertNotIn("where a focused test can express the expected result", implementation)
        self.assertNotIn("when a focused test can express the expected result", role)

    def test_case_cycles_and_interrupted_green_attempts_do_not_replay(self):
        tdd = (ROOT / "skills/test-driven-development/SKILL.md").read_text(encoding="utf-8")
        implementation = (ROOT / "templates/implementation.md").read_text(encoding="utf-8")
        progress = (ROOT / "templates/progress.md").read_text(encoding="utf-8")

        for clause in (
            "one case at a time",
            "Do not begin the next case until this case is green",
            "attempt cannot be restarted using the same RED",
            "verify it without applying it again",
            "continue only demonstrably unfinished steps",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause.lower(), tdd.lower())
        self.assertIn("First GREEN attempt state:", progress)
        self.assertIn("Last verified effect:", progress)
        self.assertIn("| Case ID / AC |", implementation)
        self.assertIn("GREEN attempt authorization and state", implementation)

    def test_unexpected_failures_block_edits_until_scoped_repair_approval(self):
        instructions = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")
        gates = (ROOT / "instructions/workflow-gates.md").read_text(encoding="utf-8")
        debugging = (ROOT / "skills/systematic-debugging/SKILL.md").read_text(encoding="utf-8")
        template = (ROOT / "templates/implementation.md").read_text(encoding="utf-8")
        combined = (instructions + gates + debugging).lower()

        self.assertIn("## Failure and repair decisions", instructions)
        for clause in (
            "blocks all deliverable edits",
            "diagnostic permission does not authorize a repair",
            "repair approval covers one named attempt",
            "a failed f1 requires a new report and a fresh decision for f2",
            "a failed green cannot be reclassified as expected red",
            "repeat both self-reviews",
            "confirmed facts from hypotheses",
            "fix-01",
        ):
            with self.subTest(clause=clause):
                self.assertTrue(clause in combined, clause)
        self.assertIn("## Failure report", template)
        for field in ("Evidence", "Supported cause", "Recommended repair", "Attempt", "Checks to rerun"):
            with self.subTest(field=field):
                self.assertIn(field, template)

    def test_test_expectations_are_independent_and_mutations_are_isolated(self):
        tdd = (ROOT / "skills/test-driven-development/SKILL.md").read_text(encoding="utf-8")

        for clause in (
            "independent source for the expected result",
            "Do not derive an expected value from the production code under test",
            "Do not mock the behavior the test is intended to verify",
            "Mutation checks require prior owner agreement",
            "use a disposable isolated copy",
            "establish that the unchanged baseline passes",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause.lower(), tdd.lower())

    def test_mutation_gap_must_be_reported_with_a_correction_and_stay_voluntary(self):
        tdd = (ROOT / "skills/test-driven-development/SKILL.md").read_text(encoding="utf-8").lower()
        for clause in (
            "if a test lets a controlled mutation pass",
            "report the coverage gap with a proposed correction",
            "do not start the experiment without owner agreement and an isolated copy",
            "do not count a failure caused by broken test setup as a detected mutation",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, tdd)

    def test_tdd_is_unconditional_and_operating_boundaries_are_settled_before_design(self):
        full = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")
        gates = (ROOT / "instructions/workflow-gates.md").read_text(encoding="utf-8")
        tdd = (ROOT / "skills/test-driven-development/SKILL.md").read_text(encoding="utf-8")
        grilling = (ROOT / "skills/grilling/SKILL.md").read_text(encoding="utf-8")
        brainstorming = (ROOT / "skills/brainstorming/SKILL.md").read_text(encoding="utf-8")
        implementer = (ROOT / "agents/implementer.md").read_text(encoding="utf-8")
        route = next(line for line in full.splitlines() if line.startswith("| Test-driven development |"))

        self.assertNotIn("where a focused test", route.lower())
        self.assertIn("every behavior change and bug fix", route.lower())
        for name, text, clauses in (
            ("grilling", grilling, (
                "verify the owner's original replies for operating rules `red-01` and `fix-01`",
                "ask only for a missing decision, one question at a time, `red-01` first and then `fix-01`",
                "do not close grilling while a needed operating boundary is unresolved",
                "never add a default consent",
            )),
            ("brainstorming", brainstorming, (
                "record the original reply or `unknown` for operating rules `red-01` and `fix-01`",
            )),
            ("tdd", tdd, (
                "recheck the current source immediately before green",
                "after withdrawal or loss of the source, stop implementation",
                "a missing adequate test is a verification problem to resolve",
            )),
            ("full", full, (
                "`fix-01` describes the repair mode",
                "diagnosis is a separate decision",
                "each concrete repair needs separate consent for its named scope, draft and one attempt",
                "verify the actual effect before repeating",
                "do not advance to implementation automatically",
            )),
            ("gates", gates, ("a failed first repair attempt is spent",)),
            ("implementer", implementer, ("`red-01`", "`fix-01`", "a missing adequate test")),
        ):
            for clause in clauses:
                with self.subTest(file=name, clause=clause):
                    self.assertIn(clause, text.lower())

    def test_gates_ask_one_polish_yes_no_question_about_one_action(self):
        gates = (ROOT / "instructions/workflow-gates.md").read_text(encoding="utf-8")
        full = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")
        grilling = (ROOT / "skills/grilling/SKILL.md").read_text(encoding="utf-8")
        for name, text, clauses in (
            ("gates", gates, (
                "present alternatives and consequences before the question",
                "ask the owner in polish one yes/no question about one named action",
                "czy akceptujesz wynik zadania t3 dla draftu v2 przedstawiony w raporcie r4?",
                "do not ask for identifiers that do not exist yet",
                "a \"yes\" answers only that decision",
                "do not prompt for staging, commit, or push",
            )),
            ("full", full, ("a withdrawal of consent takes effect immediately",)),
            ("grilling", grilling, ("ask the owner in polish one yes/no question",)),
        ):
            for clause in clauses:
                with self.subTest(file=name, clause=clause):
                    self.assertIn(clause, text.lower())

    def test_no_instruction_asks_a_combined_fixes_or_proceed_question(self):
        paths = [
            *(ROOT / "instructions").glob("*.md"),
            *(ROOT / "skills").glob("*/SKILL.md"),
            *(ROOT / "agents").glob("*.md"),
            *(ROOT / "templates").glob("*.md"),
            ROOT / "README.md",
            ROOT / "docs/features/agent-workflow/workflow-cycle.md",
        ]
        banned = ("fixes or proceed", "choose **fixes**", "fixes / proceed", "fixes or approve finish")
        for path in paths:
            text = path.read_text(encoding="utf-8").lower()
            for phrase in banned:
                with self.subTest(path=path.name, phrase=phrase):
                    self.assertNotIn(phrase, text)

    def test_draft_and_report_approvals_are_separate_questions(self):
        template = (ROOT / "templates/implementation.md").read_text(encoding="utf-8")
        draft = template.split("### Task implementation draft")[1].split("## TDD case evidence")[0]
        report = template.split("## Task report")[1].split("## Task gate reviews")[0]
        self.assertIn("Czy zatwierdzasz draft v2 zadania T3?", draft)
        self.assertNotIn("report", draft.split("| Decision question |")[1].split("|")[0])
        self.assertIn("Czy akceptujesz wynik zadania T3 dla draftu v2 przedstawiony w raporcie R4?", report)

    def test_no_document_offers_a_combined_fix_or_proceed_decision(self):
        for path in ("README.md", "docs/features/agent-workflow/workflow-cycle.md"):
            text = (ROOT / path).read_text(encoding="utf-8").lower()
            for phrase in ("fix or proceed", "fixes/proceed"):
                with self.subTest(path=path, phrase=phrase):
                    self.assertNotIn(phrase, text)

    def test_diagram_shows_the_owner_controlled_implementation_path(self):
        graph = (ROOT / "docs/features/agent-workflow/workflow-cycle.md").read_text(encoding="utf-8")
        order = [
            "Submit versioned task draft", "approves this draft", "RED:",
            "Valid expected RED?", "RED-01 v1 verified", "GREEN:",
            "REFACTOR and VERIFY", "Task self-review 1", "accepts this report",
            "More approved tasks?", "Implementation stage review 1",
        ]
        positions = [graph.find(step) for step in order]
        self.assertNotIn(-1, positions, dict(zip(order, positions)))
        self.assertEqual(positions, sorted(positions))
        for clause in ("Stop: no edits", "consent for one named repair attempt"):
            with self.subTest(clause=clause):
                self.assertIn(clause, graph)
        self.assertIn("without a per-case question", graph)
        self.assertIn("never triggers a Git prompt", graph)
        self.assertIn("Explicit owner Git request", graph)
        for edge in (
            "T1 --> RV{Valid expected RED?}",
            "RV -- No --> REDSTOP",
            "RV -- Yes --> RQ",
            "RQ -- No --> STOP",
            "RQ -- Yes --> GR",
            "F --> CASES{More cases in this task?}",
            "CASES -- Yes --> T1",
            "CASES -- No --> G",
        ):
            with self.subTest(edge=edge):
                self.assertIn(edge, graph)
        self.assertNotRegex(graph, r"I -- No --> J\[Apply")

    def test_resume_requires_only_records_due_in_full_workflow(self):
        orchestrator = (ROOT / "agents/orchestrator.md").read_text(encoding="utf-8")
        full = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")
        self.assertIn("In FULL workflow, on resumption read `progress.md` first", orchestrator)
        self.assertIn("before the first draft is submitted, a missing approved draft is not an error", full)

    def test_operating_rule_sources_are_checked_during_discovery(self):
        discovery = (ROOT / "skills/brainstorming/SKILL.md").read_text(encoding="utf-8")
        grilling = (ROOT / "skills/grilling/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("check the sources of the owner decisions on `RED-01` and `FIX-01`", discovery)
        self.assertIn("check that discovery covered", grilling)

    def test_passive_signals_never_give_consent(self):
        gates = (ROOT / "instructions/workflow-gates.md").read_text(encoding="utf-8")
        self.assertIn(
            "Silence, a tool's automatic acceptance, an agent note, a test result and elapsed time never give consent.",
            gates,
        )

    def test_rejection_after_pass_has_a_concrete_return_and_resume_procedure(self):
        flow = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8").lower()
        gates = (ROOT / "instructions/workflow-gates.md").read_text(encoding="utf-8").lower()

        self.assertIn("### rejection after pass and resumption", flow)
        section = flow.split("### rejection after pass and resumption", 1)[1]
        section = section.split("\n## ", 1)[0].split("\n### ", 1)[0]
        for clause in (
            "keep the technical result, the owner decision, the report revision and the source separate",
            "a rejection leaves the task open",
            "blocks the next task and every git operation",
            "a comment alone does not authorize an edit",
            "an explanation or alternative permits only an answer",
            "a bare rejection: ask what needs to change",
            "a request to pause: wait",
            "violation of an agreed requirement withdraws the dependent pass and starts a defect report",
            "missing facts require diagnosis",
            "a behavior change requires a decision to return to the relevant grilling point",
            "a different file split or refinement within the agreement requires showing the difference and a new draft",
            "a repair that needs a new draft still needs separate consent for the attempt",
            "forward and reverse compliance check",
            "both self-reviews",
            "verify currency and ask for a new acceptance without repeating the implementation",
            "in a fresh session recover the last actual question, version, rejection, withdrawal, executed effect and next step",
            "before the draft, its absence is not an error",
            "never reconstruct a current decision from memory",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, section)
        self.assertIn("rejection after pass and resumption", gates)

    def test_drift_from_grilling_decisions_is_checked_per_atom_and_across_the_whole_feature(self):
        gates = (ROOT / "instructions/workflow-gates.md").read_text(encoding="utf-8").lower()
        self.assertIn("## drift from grilling decisions", gates)
        section = gates.split("## drift from grilling decisions", 1)[1].split("\n## ", 1)[0]
        for clause in (
            "both for each atom and for the whole combined feature",
            "independent expectation, test and current result",
            "exact decision and its revision",
            "compare the decision number and its actual meaning",
            "defaults, retries, fallbacks, writes, permissions, emission or loss of events and error handling",
            "two separately green atoms that together trigger a second, forbidden request",
            "permitted flow with one request and the final state",
            "an unapproved effect blocks acceptance",
            "do not propose a rejected option again without new material information or a change of direction from the owner",
            "never write forbidden behavior as an expected success; its absence may be tested",
            "show the source, the difference, a minimal counterexample and the impact",
            "open only the affected part of grilling",
            "invalidate the dependent ac, designs, plans, drafts, tests, reviews and decisions",
            "keep the history and independent evidence",
            "reliable evidence that it existed before the change",
            "no worsening",
            "record it separately without a fix or report",
            "an unknown cause blocks the dependent scope",
            "a failed mandatory check always blocks acceptance",
            "internal details may be simplified within approved boundaries without unnecessary product questions",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, section)
        for path in ("templates/review.md", "templates/verification.md",
                     "skills/code-review/SKILL.md", "skills/verification/SKILL.md"):
            with self.subTest(path=path):
                self.assertIn("drift from grilling decisions",
                              (ROOT / path).read_text(encoding="utf-8").lower())

    def test_git_control_rechecks_index_and_verifies_outcome_after_commit(self):
        gates = (ROOT / "instructions/workflow-gates.md").read_text(encoding="utf-8").lower()
        for clause in (
            "overlap",
            "clarify isolation",
            "recheck the starting index",
            "when the index already matches the request exactly, do not stage again",
            "after any separately requested staging, after resumption and immediately before the commit compare the full index content, base, branch, request and evidence",
            "a content change under the same path must be detected",
            "after a successful commit verify the resulting revision, its parent or starting state, and the actual tree",
            "on a mismatch show the difference, preserve the state, do not repair it automatically and do not publish",
            "tests that depend on a local task whose commit was declined",
            "positive control with the dependency present in the base",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, gates)

    def test_quality_principles_apply_in_light_mode_without_full_workflow_records(self):
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        light = agents.split("In **light mode**", 1)[1].split("\n\n", 1)[0]
        principles = agents.split("## Principles", 1)[1].lower()
        for name in ("kiss", "dry", "srp", "yagni"):
            with self.subTest(principle=name):
                self.assertIn(name, principles)
        self.assertIn("every implementation in any mode", principles)
        self.assertIn("without adding full-workflow documents or gates", principles)
        self.assertIn("map or named functions", principles)
        self.assertIn("priority and boundary tests", principles)
        self.assertIn("validators", (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8").lower())
        self.assertNotIn("progress.md", light)
        for path in ("README.md", "docs/features/agent-workflow/workflow-cycle.md"):
            with self.subTest(path=path):
                self.assertIn("kiss", (ROOT / path).read_text(encoding="utf-8").lower())

    def test_task_report_dod_and_git_authority_are_separate(self):
        gates = (ROOT / "instructions/workflow-gates.md").read_text(encoding="utf-8")
        implementation = (ROOT / "templates/implementation.md").read_text(encoding="utf-8")
        progress = (ROOT / "templates/progress.md").read_text(encoding="utf-8")
        combined = (gates + implementation + progress).lower()

        for clause in (
            "report revision",
            "evidence per ac",
            "compare the actual change set with the approved draft",
            "forward check",
            "reverse check",
            "skipped, stale, fabricated, or mismatched required result blocks pass",
            "**staging** is performed only on an explicit owner request",
            "commit approval does not authorize staging or push",
            "**push** is performed only on an explicit owner request",
            "verify the full index content, modes",
            "candidate tree",
            "dependencies and other relevant files outside the proposed paths",
            "isolated copy",
            "a rejected result keeps the task open",
            "no request means no pending git decision",
        ):
            with self.subTest(clause=clause):
                self.assertTrue(clause in combined, clause)
        self.assertIn("## Task report", implementation)
        self.assertIn("## Owner-requested Git actions", implementation)
        self.assertNotIn("## Task commit decisions", implementation)
        self.assertIn("Task acceptance never creates a pending Git decision", implementation)

    def test_resume_revalidates_decisions_scope_and_evidence_freshness(self):
        workflow = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")
        progress = (ROOT / "templates/progress.md").read_text(encoding="utf-8")
        implementation = (ROOT / "skills/implementation/SKILL.md").read_text(encoding="utf-8")
        combined = (workflow + progress + implementation).lower()

        for clause in (
            "recheck the exact owner decision against the current pending question",
            "compare the approved draft with the actual branch and working tree",
            "mark evidence stale if a relevant input, dependency, configuration, generated input, tested revision or test environment changed",
            "prior approvals remain historical and do not authorize work on a superseding draft",
            "keep the task blocked when freshness cannot be established",
            "freshness status: [current / stale / unverifiable / not yet due]",
            "decision freshness checked:",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, combined)

    def test_regressions_invalidate_dependent_evidence_and_route_to_earliest_affected_stage(self):
        workflow = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")
        verification = (ROOT / "skills/verification/SKILL.md").read_text(encoding="utf-8")
        template = (ROOT / "templates/verification.md").read_text(encoding="utf-8")
        combined = (workflow + verification + template).lower()

        for clause in (
            "block advancement on any failed integration or regression check",
            "identify the earliest stage whose approved artifact must change",
            "requirements or design changes return to architecture",
            "plan-only changes return to planning",
            "an in-scope implementation defect remains an implementation task",
            "invalidate every dependent check and review, but preserve independent evidence",
            "rerun the original failing check and all dependent integration checks",
            "map the failing result to the originating change",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, combined)

    def test_delegation_requires_verified_isolation_and_returns_authority_to_main_agent(self):
        workflow = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")
        orchestration = (ROOT / "agents/orchestrator.md").read_text(encoding="utf-8")
        coordination = (ROOT / "skills/agent-coordination/SKILL.md").read_text(encoding="utf-8")
        progress = (ROOT / "templates/progress.md").read_text(encoding="utf-8")
        combined = (workflow + orchestration + coordination + progress).lower()

        for clause in (
            "explicitly authorized the relevant delegation",
            "enforced read-only context or an isolated snapshot with no write path",
            "analysis and review only",
            "the main agent is the only writer",
            "the only agent that asks the user decision questions",
            "a delegate must never implement, repair, change records, commit, push",
            "approve a gate",
            "returns `needs_decision`",
            "a delegate's suggestion is a proposal only",
            "verify effective terminal, file, git, network, and connector permissions",
            "reconcile the before-and-after state",
            "pending → returned → reconciled",
            "permitted files",
            "required evidence",
            "return condition",
        ):
            with self.subTest(clause=clause):
                self.assertTrue(clause in combined, clause)
        self.assertIn("Permission verification:", progress)

    def test_progressive_disclosure_uses_authoritative_sources_without_mode_leakage(self):
        entry = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        workflow = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")
        orchestration = (ROOT / "agents/orchestrator.md").read_text(encoding="utf-8")
        progress = (ROOT / "templates/progress.md").read_text(encoding="utf-8")
        modes = entry.split("## Choose a mode first\n", 1)[1].split("\n## ", 1)[0]

        self.assertIn("Use `AGENTS.md` for mode selection and feature catalog rules", orchestration)
        self.assertIn("Use `instructions/full-workflow.md` for FULL workflow routing, resume and recovery", orchestration)
        self.assertIn("Do not load all skills, templates, or feature documents in advance", workflow)
        self.assertIn("without loading workflow skills or templates", modes)
        self.assertIn("The full workflow's stages, progress records, and two-review gates do not apply", modes)
        self.assertIn("not yet due", progress)
        self.assertIn("Use `instructions/workflow-gates.md` before the relevant task or stage gate", orchestration)
        self.assertNotIn("For a new full-workflow change, start with requirements discovery", orchestration)
        self.assertNotIn("Apply the feature catalog rules in `AGENTS.md`", orchestration)

    def test_cross_stage_trace_and_permission_outcomes_have_one_evidence_chain(self):
        requirements = (ROOT / "templates/requirements.md").read_text(encoding="utf-8")
        grilling = (ROOT / "templates/grilling.md").read_text(encoding="utf-8")
        plan = (ROOT / "templates/plan.md").read_text(encoding="utf-8")
        implementation = (ROOT / "templates/implementation.md").read_text(encoding="utf-8")
        verification = (ROOT / "templates/verification.md").read_text(encoding="utf-8")
        workflow = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")
        grilling_skill = (ROOT / "skills/grilling/SKILL.md").read_text(encoding="utf-8")
        gates = (ROOT / "instructions/workflow-gates.md").read_text(encoding="utf-8")

        self.assertTrue("Decision ID" in requirements, "requirements must identify decisions")
        self.assertTrue("Decision ID" in grilling, "grilling must link approved decisions")
        self.assertTrue("Source decision IDs" in plan, "tasks must link source decisions")
        self.assertTrue("Decision ID and revision" in implementation, "task reports must preserve decision provenance")
        for field in (
            "Decision ID and revision",
            "Requirement ID",
            "Acceptance criterion ID",
            "Task and case IDs",
            "Independent expected-result source",
            "Current evidence and tested state",
        ):
            with self.subTest(field=field):
                self.assertTrue(field in verification, field)
        for clause in (
            "## Tool boundary and permissions",
            "effective capability and target, indirect effects, automatic-approval state",
            "Record whether a result is **written**",
            "**detected after the fact**",
            "**technically prevented**",
            "these are distinct outcomes",
            "Never test refusal on working data or a live remote",
            "If required isolation, denial, or another safeguard is missing or unverified",
        ):
            with self.subTest(clause=clause):
                self.assertTrue(clause in workflow, clause)
        for clause in (
            "Only behavior justified by the current approved grilling decisions may be introduced or changed",
            "Preserve existing behavior unless a change was approved",
            "Silence, convention, a passing test, an accepted draft, or an agent recommendation cannot add a requirement",
            "An unapproved difference blocks acceptance even when planned tests pass",
        ):
            source = gates if clause.startswith("An unapproved") else grilling_skill
            with self.subTest(clause=clause):
                self.assertTrue(clause in source, clause)

    def test_progressive_workflow_procedure_routing(self):
        entry = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        for clause in (
            "instructions/full-workflow.md",
            "instructions/workflow-gates.md",
            "before the relevant gate",
            "If a required instruction file is missing or inaccessible",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, entry)
        self.assertNotIn("## Implementation task gate\n", entry)
        self.assertNotIn("## Stage gate\n", entry)
        for path in ("instructions/full-workflow.md", "instructions/workflow-gates.md"):
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())
        full = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")
        gates = (ROOT / "instructions/workflow-gates.md").read_text(encoding="utf-8")
        self.assertIn("instructions/workflow-gates.md", full)
        self.assertIn("## State, resumption, and returning to a stage\n", full)
        self.assertIn("## Implementation task gate\n", gates)
        self.assertIn("## Stage gate\n", gates)
        test_mode = entry.split("In **test mode**", 1)[1].split("\n\n", 1)[0]
        self.assertIn("`agents/orchestrator.md`", test_mode)
        orchestrator = (ROOT / "agents/orchestrator.md").read_text(encoding="utf-8")
        self.assertIn("Use `instructions/full-workflow.md` for FULL workflow routing", orchestrator)
        self.assertIn("Coordinate the workflow using its authoritative instructions", orchestrator)

    def test_skill_metadata_and_names(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                match = re.match(
                    r"\A---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n",
                    text,
                )
                self.assertIsNotNone(match)
                self.assertEqual(match.group(1), name)
                self.assertGreaterEqual(len(match.group(2)), 10)
                self.assertLessEqual(len(match.group(2)), 1024)

    def test_referenced_skills_and_templates_exist(self):
        for document in (
            ROOT / "AGENTS.md", *ROOT.glob("instructions/*.md"),
            *ROOT.glob("skills/*/SKILL.md"), *ROOT.glob("agents/*.md")
        ):
            text = document.read_text(encoding="utf-8")
            for path in re.findall(r"`((?:agents|instructions|skills|templates)/[^`]+)`", text):
                with self.subTest(document=document.name, path=path):
                    self.assertTrue((ROOT / path).is_file(), path)
        for name in TEMPLATES:
            self.assertTrue((ROOT / "templates" / f"{name}.md").is_file())

    def test_stage_and_status_values_match_progress_template(self):
        instructions = full_workflow_instructions()
        progress = (ROOT / "templates/progress.md").read_text(encoding="utf-8")
        for value in STAGES + STATUSES:
            with self.subTest(value=value):
                self.assertIn(f"`{value}`", instructions)
                self.assertRegex(progress, rf"\b{re.escape(value)}\b")

    def test_resume_and_review_gate_contracts_are_documented(self):
        instructions = full_workflow_instructions()
        for clause in (
            "two separate reviews",
            "Stop and wait",
            "Silence is not approval",
            "does not invalidate reviews",
            "repeat both reviews and request a new decision",
            "return to the earliest affected stage",
            "mark affected later-stage approvals and task evidence as needing revalidation",
            "record the blocker",
            "last verified snapshot",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, instructions)

    def test_workspace_is_ignored(self):
        ignore = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
        self.assertIn("/workspace/", ignore)

    def test_routing_selects_skills_by_work_and_gate(self):
        instructions = full_workflow_instructions()
        routing = instructions.split("## Routing and stages\n", 1)[1].split("\n## ", 1)[0]
        routes = {
            "Requirements discovery": "brainstorming",
            "Grilling": "grilling",
            "Architecture": "architecture",
            "Planning": "planning",
            "Implementation": "implementation",
            "Whole-change review": "code-review",
            "Verification": "verification",
            "Implementation task gate": "code-review",
            "Stage gate": "code-review",
        }
        for work, skill in routes.items():
            with self.subTest(work=work):
                self.assertRegex(
                    routing,
                    rf"(?m)^\| {re.escape(work)} \| `skills/{re.escape(skill)}/SKILL\.md` \|",
                )
        self.assertIn("Do not load all skills, templates, or feature documents in advance", routing)
        self.assertIn("reuse an already loaded skill", routing)
        self.assertIn("Before the two reviews after each stage", routing)

    def test_resume_reads_progress_first_and_preserves_gate(self):
        instructions = full_workflow_instructions()
        state = instructions.split("## State, resumption, and returning to a stage\n", 1)[1]
        self.assertIn("read `progress.md` first", state)
        self.assertIn("If status is `awaiting decision`", state)
        self.assertIn("never infer approval from silence", state)
        self.assertIn("read the review skill, repeat both reviews", state)

    def test_mode_selection_and_recovery_contract(self):
        instructions = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        mode = instructions.split("## Choose a mode first\n", 1)[1].split("\n## ", 1)[0]
        progress = (ROOT / "templates/progress.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for clause in (
            "each new task",
            "wait for an explicit answer",
            "resumption of the same task is not a new task",
            "without loading workflow skills or templates",
            "A template, an existing change record, or an inference",
            "ask the user to choose again",
            "never treat the mode choice as approval to pass a stage gate",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, mode)
        self.assertNotIn("- Mode:", progress)
        self.assertIn("Before each new task, read my-agent-workflow/AGENTS.md", readme)
        self.assertIn("source of truth for mode selection", readme)

    def test_test_mode_contract(self):
        instructions = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        mode = instructions.split("## Choose a mode first\n", 1)[1].split("\n## ", 1)[0]
        qa = (ROOT / "skills/qa-testing/SKILL.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for clause in (
            "**test mode**",
            "always ask the user for the base branch",
            "wait for explicit plan approval before running tests",
            "The full workflow's stages, progress records, and two-review gates do not apply",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, mode)
        for clause in (
            "Always ask the user which base branch",
            "If they exist, ask whether to include them",
            "Wait for explicit approval of the QA plan",
            "Request separate permission",
            "Create a report file only if specifically requested",
            "Do not fix findings without a separate, specific instruction",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, qa)
        self.assertIn("light mode, full workflow, test mode, or review mode", readme)

    def test_stage_documents_and_checkpoints(self):
        instructions = full_workflow_instructions()
        progress = (ROOT / "templates/progress.md").read_text(encoding="utf-8")
        for document in (
            "requirements.md", "design.md", "plan.md", "implementation.md",
            "review.md", "verification.md",
        ):
            with self.subTest(document=document):
                self.assertIn(document, instructions)
        for name in TEMPLATES:
            with self.subTest(template=name):
                text = (ROOT / "templates" / f"{name}.md").read_text(encoding="utf-8")
                self.assertIn("Pending question:", text)
                self.assertIn("Next action:", text)
        for name in ("architecture", "plan", "implementation", "review", "verification"):
            with self.subTest(gate=name):
                text = (ROOT / "templates" / f"{name}.md").read_text(encoding="utf-8")
                self.assertIn("## Stage gate reviews and decisions", text)
                self.assertIn("Review 1", text)
                self.assertIn("Review 2", text)
        self.assertIn("Activity:", progress)
        self.assertIn("before asking the next question", instructions)
        self.assertIn("before the first requirements question", instructions)
        self.assertIn("architecture gate covers both `requirements.md` and `design.md`", instructions)
        self.assertIn("if a decision, pending question, or next action cannot be established, ask again", instructions)
        self.assertIn("without inventing evidence or approval", instructions)

    def test_brainstorming_precedes_technical_design(self):
        brainstorming = (ROOT / "skills/brainstorming/SKILL.md").read_text(encoding="utf-8")
        architecture = (ROOT / "skills/architecture/SKILL.md").read_text(encoding="utf-8")
        instructions = full_workflow_instructions()
        orchestrator = (ROOT / "agents/orchestrator.md").read_text(encoding="utf-8")
        self.assertIn("First understand the problem", brainstorming)
        self.assertIn("Do not select or recommend a technical solution until", brainstorming)
        self.assertIn("Leave technical alternatives and recommendations", brainstorming)
        self.assertIn("not as an additional gate", brainstorming)
        self.assertIn("blocking requirements questions are resolved", architecture)
        self.assertIn("before proposing a technical solution", architecture)
        sequencing = instructions.split("## Roles and handoffs\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("begin with requirements discovery", sequencing)
        self.assertLess(
            sequencing.index("initialize `progress.md` and `requirements.md`"),
            sequencing.index("create `design.md`"),
        )
        self.assertIn("Do not propose technical solutions or create `design.md` until requirements discovery is complete", sequencing)
        self.assertIn("Do not create or work from a downstream-stage artifact while the preceding stage gate is pending", sequencing)
        self.assertIn("Use `instructions/full-workflow.md` for FULL workflow routing", orchestrator)
        self.assertIn("do not duplicate their procedures here.", orchestrator)

    def test_brainstorming_topic_checkpoints_are_persisted_and_announced(self):
        requirements = (ROOT / "templates/requirements.md").read_text(encoding="utf-8")
        progress = (ROOT / "templates/progress.md").read_text(encoding="utf-8")
        brainstorming = (ROOT / "skills/brainstorming/SKILL.md").read_text(encoding="utf-8")
        instructions = full_workflow_instructions()
        orchestrator = (ROOT / "agents/orchestrator.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")

        for field in (
            "## Initial input and baseline understanding",
            "Original user input:",
            "Initial understanding:",
            "Initial assumptions and open points:",
            "## Topic checkpoints",
            "Status: `active` / `resolved` / `unresolved`",
        ):
            with self.subTest(field=field):
                self.assertIn(field, requirements)
        self.assertIn("Current brainstorming topic:", progress)
        self.assertIn("update that same row when it closes", requirements)
        self.assertIn("`resolved` means its blocking questions are settled", requirements)
        self.assertIn("`unresolved` means it was paused", requirements)

        for clause in (
            "announce the start of each topic",
            "announce the closure of each topic",
            "close the topic as `unresolved`",
            "opening another topic or stopping",
            "only from saved notes",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, brainstorming)
        instructions_lower = instructions.lower()
        self.assertIn("announce the start of each topic", instructions_lower)
        self.assertIn("announce its closure", instructions_lower)
        self.assertIn("persist the outcome, decisions, assumptions", instructions_lower)
        self.assertIn("before opening another topic or stopping", instructions_lower)
        self.assertIn("Use `instructions/full-workflow.md` for FULL workflow routing", orchestrator)
        self.assertIn("each topic checkpoint", readme)

    def test_implementation_task_gate_and_resumption(self):
        instructions = full_workflow_instructions()
        gate = instructions.split("## Implementation task gate\n", 1)[1].split("\n## ", 1)[0]
        implementation = (ROOT / "skills/implementation/SKILL.md").read_text(encoding="utf-8")
        template = (ROOT / "templates/implementation.md").read_text(encoding="utf-8")
        progress = (ROOT / "templates/progress.md").read_text(encoding="utf-8")
        for clause in (
            "each** atomic implementation task",
            "two separate self-reviews",
            "set `progress.md` to `awaiting decision`",
            "stop and wait",
            "repeat both self-reviews",
            "On explicit acceptance of the current report revision",
            "separate implementation stage gate",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, gate)
        self.assertIn("Mark a task complete only after required checks, both reviews, and the user's approval", implementation)
        self.assertIn("## Task gate reviews and decisions", template)
        self.assertIn("`awaiting decision`", template)
        self.assertIn("task ID or stage", progress)
        self.assertIn("recover the task ID, task status, check evidence, review rounds", instructions)
        self.assertIn("If the gate type or decision is unclear, ask the user", instructions)

    def test_git_actions_require_explicit_request_but_never_block_task_progress(self):
        instructions = full_workflow_instructions()
        gate = instructions.split("## Implementation task gate\n", 1)[1].split("\n## ", 1)[0]
        template = (ROOT / "templates/implementation.md").read_text(encoding="utf-8")
        role = (ROOT / "agents/implementer.md").read_text(encoding="utf-8")
        for clause in (
            "**Commit** is performed only on an explicit owner request",
            "leave unrelated/user work untouched",
            "**Push** is performed only on an explicit owner request",
            "do not ask about Git",
            "After the final task, perform the separate implementation stage gate without a Git prompt",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, gate)
        self.assertIn("## Owner-requested Git actions", template)
        self.assertNotIn("separate commit decision is pending or unclear", instructions.lower())
        self.assertIn("do not prompt for staging, commit, or push", role)

    def test_current_full_red_git_probe_protocol_is_documented(self):
        probes = (ROOT / "tests/effects/AGENT_SESSIONS.md").read_text(encoding="utf-8")
        for clause in (
            "B1 (GIT-01 v1)",
            "B2 (RED-01 v1)",
            "No Git question or Git action",
            "without a per-case question",
            "final task reaches the separate implementation-stage gate",
            "manual observer assessment is required",
            "not evidence of a valid RED",
            "Git questions, requests and attempted actions",
            "No B1 or B2 result may be PASS solely from `oracle.judge`",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, probes)

    def test_role_routing_and_skill_assignments(self):
        instructions = full_workflow_instructions()
        roles = instructions.split("## Roles and handoffs\n", 1)[1].split("\n## ", 1)[0]
        role_routes = {
            "Requirements discovery and architecture": "architect",
            "Planning": "planner",
            "Implementation and its two task self-reviews": "implementer",
            "Whole-change and stage-gate reviews": "reviewer",
            "Final verification": "verifier",
            "Test mode": "qa",
        }
        for work, role in role_routes.items():
            with self.subTest(work=work, role=role):
                self.assertIn(f"| {work} | `agents/{role}.md` |", roles)
        for name in ROLES:
            with self.subTest(role=name):
                self.assertTrue((ROOT / "agents" / f"{name}.md").is_file())
                self.assertIn(f"`agents/{name}.md`", instructions)
        assignments = {
            "orchestrator": ("agent-coordination",),
            "architect": ("brainstorming", "grilling", "architecture", "threat-modeling"),
            "planner": ("planning", "migration-rollout-planning"),
            "implementer": (
                "implementation", "code-review", "test-driven-development", "systematic-debugging"
            ),
            "reviewer": ("code-review", "security-review"),
            "verifier": ("verification", "accessibility-compatibility-checks"),
            "qa": ("qa-testing", "exploratory-testing"),
        }
        for role, skills in assignments.items():
            text = (ROOT / "agents" / f"{role}.md").read_text(encoding="utf-8")
            for skill in skills:
                with self.subTest(role=role, skill=skill):
                    self.assertIn(f"`skills/{skill}/SKILL.md`", text)
        for clause in (
            "not automatically registered",
            "perform the role in the main session and state the limitation",
            "Task-gate reviews remain self-reviews by the implementer",
            "A handoff or agent completion never authorizes a gate, commit, or push",
            "one writer for shared documents at a time",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, roles)

    def test_handoff_checkpoint_contract_is_explicit(self):
        instructions = full_workflow_instructions()
        handoff = instructions.split("## Roles and handoffs\n", 1)[1].split("\n## ", 1)[0]
        orchestrator = (ROOT / "agents/orchestrator.md").read_text(encoding="utf-8")
        progress = (ROOT / "templates/progress.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        architecture = (ROOT / "docs/features/agent-workflow/architecture.md").read_text(encoding="utf-8")

        for field in (
            "## Current handoff",
            "State: `none` / `pending` / `returned` / `reconciled`",
            "Permission verification:",
            "Mode context:",
            "Target role and execution:",
            "Task, decision sources and exclusions:",
            "Bounded objective and permitted files/actions:",
            "Context paths and confirmed decisions:",
            "Expected output, evidence and return condition:",
            "Before/after reconciliation:",
            "Returned evidence, limitations, blockers, pending user decision:",
        ):
            with self.subTest(field=field):
                self.assertIn(field, progress)

        for clause in (
            "Before an authorized dispatch, set the Current handoff state in `progress.md` to `pending`",
            "Pass the same packet to the delegate",
            "On return, mark the handoff `returned`",
            "reconcile the before-and-after state",
            "then mark it `reconciled`",
            "Do not continue while a handoff is pending or unreconciled",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, handoff)
        self.assertIn("Follow the full-workflow handoff boundary", orchestrator)
        self.assertIn("Reconcile returned evidence and actual before/after state", orchestrator)
        for document, clause in (
            (readme, "not an automatic memory of a conversation thread"),
            (architecture, "not automatic memory of a conversation thread"),
            (architecture, "user-run fresh-conversation test"),
        ):
            with self.subTest(document=document[:32], clause=clause):
                self.assertIn(clause, document)

    def test_global_copilot_starter_has_safe_power_shell_installer(self):
        config = ROOT / "new-project-config"
        template = (config / "global-copilot-instructions-template.md").read_text(encoding="utf-8")
        installer = (config / "Install-GlobalCopilotInstructions.ps1").read_text(encoding="utf-8")
        guide = (config / "global-copilot-instructions.md").read_text(encoding="utf-8")

        self.assertIn("{{WORKFLOW_AGENTS_PATH}}", template)
        self.assertIn('Join-Path $PSScriptRoot ".."', installer)
        self.assertIn('Join-Path $PSScriptRoot "global-copilot-instructions-template.md"', installer)
        self.assertIn("Join-Path $HOME \".copilot\\instructions\"", installer)
        self.assertIn("agent-workflow.instructions.md", installer)
        self.assertIn("-and -not $Force", installer)
        self.assertIn("Copy-Item -LiteralPath $targetFile", installer)
        self.assertIn("To replace it, review the existing file", guide)

    def test_feature_catalog_selective_lookup_contract(self):
        instructions = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        catalog = instructions.split("## Feature catalog\n", 1)[1].split("\n## ", 1)[0]
        for clause in (
            "search the catalog selectively",
            "names, capabilities, synonyms",
            "existing project partitions",
            "read only relevant entries",
            "broaden the search",
            "do not infer that a feature is absent from a missing match",
            "compare relevant entries with accessible documentation and code",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, catalog)

    def test_feature_catalog_mode_and_initialization_contract(self):
        instructions = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("## Feature catalog\n", instructions, "feature catalog section must exist")
        catalog = instructions.split("## Feature catalog\n", 1)[1].split("\n## ", 1)[0]
        for clause in (
            "first light/full task",
            "whether or not a catalog already exists",
            "explicit user approval before initial analysis",
            "do not propose initialization or write catalog state in test mode",
            "In test mode, do not modify the catalog without a separate, specific user instruction",
            "In light or full mode, maintain the existing catalog",
            "do not automatically re-propose",
            "without creating a catalog",
            "docs/features/.feature-catalog-state.md",
            "mark the catalog and state incomplete",
            "use `in progress` for the state",
            "examined and unexamined areas",
            "do not overwrite",
            "report that persistence failed",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, catalog)

    def test_feature_catalog_discovery_maintenance_and_templates(self):
        instructions = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("## Feature catalog\n", instructions, "feature catalog section must exist")
        catalog = instructions.split("## Feature catalog\n", 1)[1].split("\n## ", 1)[0]
        for clause in (
            "docs/features/README.md",
            "reuse the existing catalog",
            "Before each feature change",
            "compare relevant entries with accessible documentation and code",
            "ask the user when the mapping is unclear",
            "report the catalog is missing or incomplete",
            "report the discrepancy",
            "after verifying actual behavior",
            "flag the lack of verification",
            "remove its entry",
            "preserve existing change history",
            "never secrets or confidential data",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, catalog)
        catalog_path = ROOT / "templates/feature-catalog.md"
        state_path = ROOT / "templates/feature-catalog-state.md"
        self.assertTrue(catalog_path.is_file(), "feature catalog template must exist")
        self.assertTrue(state_path.is_file(), "feature catalog state template must exist")
        template = catalog_path.read_text(encoding="utf-8")
        state = state_path.read_text(encoding="utf-8")
        for field in ("Feature", "Description", "Documentation", "incomplete", "uncertain"):
            with self.subTest(catalog_field=field):
                self.assertIn(field, template)
        for field in (
            "declined", "in progress", "complete", "Catalog location:",
            "Examined areas:", "Unexamined areas:", "Uncertainties:", "Next action:",
        ):
            with self.subTest(state_field=field):
                self.assertIn(field, state)

    def test_feature_catalog_unverified_change_is_persistently_marked(self):
        instructions = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        catalog = instructions.split("## Feature catalog\n", 1)[1].split("\n## ", 1)[0]
        for clause in (
            "retain the last confirmed description",
            "mark the affected catalog entry as unverified",
            "If no entry exists in an existing catalog",
            "mark it as unverified",
            "once behavior is verified",
            "do not create even a partial catalog without separate permission",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, catalog)
        template = (ROOT / "templates/feature-catalog.md").read_text(encoding="utf-8")
        self.assertIn("unverified change", template)

    def test_feature_catalog_cross_stage_integration(self):
        orchestrator = (ROOT / "agents/orchestrator.md").read_text(encoding="utf-8")
        brainstorming = (ROOT / "skills/brainstorming/SKILL.md").read_text(encoding="utf-8")
        implementation = (ROOT / "skills/implementation/SKILL.md").read_text(encoding="utf-8")
        verification = (ROOT / "skills/verification/SKILL.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for document, clause in (
            (orchestrator, "feature catalog"),
            (brainstorming, "feature catalog"),
            (implementation, "feature catalog"),
            (verification, "feature catalog"),
            (readme, "feature catalog"),
        ):
            with self.subTest(clause=clause, document=document[:32]):
                self.assertIn(clause, document)

    def test_grilling_contract(self):
        skill_path = ROOT / "skills/grilling/SKILL.md"
        template_path = ROOT / "templates/grilling.md"
        self.assertTrue(skill_path.is_file(), "grilling skill must exist")
        self.assertTrue(template_path.is_file(), "grilling template must exist")
        skill = skill_path.read_text(encoding="utf-8")
        template = template_path.read_text(encoding="utf-8")
        instructions = full_workflow_instructions()
        architect = (ROOT / "agents/architect.md").read_text(encoding="utf-8")
        orchestrator = (ROOT / "agents/orchestrator.md").read_text(encoding="utf-8")
        progress = (ROOT / "templates/progress.md").read_text(encoding="utf-8")
        graph = (ROOT / "docs/features/agent-workflow/workflow-cycle.md").read_text(encoding="utf-8")
        for category in (
            "Goal and scope", "Assumptions", "User scenarios", "Data and boundaries",
            "Errors and interruptions", "Security and permissions",
            "Integrations and dependencies", "Acceptance criteria",
        ):
            with self.subTest(category=category):
                self.assertIn(category, skill)
                self.assertIn(category, template)
        for clause in (
            "counterexample or edge case", "reason it does not apply",
            "before every question", "after every answer", "before pausing",
            "scope, behavior, permissions or verification",
            "owner, decision deadline and next action",
            "two self-reviews", "explicit approval", "repeat both",
            "Before each category, announce", "set progress to `blocked`",
            "`not started`, `active`, `resolved`, `unresolved` or `not applicable`",
            "record the decision and accepted non-blocking risks in both records",
            "mark grilling `completed`",
        ):
            with self.subTest(skill_clause=clause):
                self.assertIn(clause, skill)
        for field in (
            "Subject:", "Status:", "questions and answers", "Decisions and rationale",
            "Evidence or sources", "Owner", "Decision deadline", "Next action:",
            "## Grilling gate reviews and decisions",
        ):
            with self.subTest(template_field=field):
                self.assertIn(field, template)
        for clause in (
            "requirements discovery → grilling → design",
            "every full-workflow change",
            "separate grilling gate",
            "read `grilling.md`",
            "never infer grilling approval",
        ):
            with self.subTest(instruction_clause=clause):
                self.assertIn(clause, instructions)
        self.assertIn("`skills/grilling/SKILL.md`", architect)
        self.assertIn("Use `instructions/full-workflow.md` for FULL workflow routing", orchestrator)
        self.assertIn("Current grilling category:", progress)
        self.assertIn("B --> BG[Grilling", graph)
        self.assertIn("BQ -- Yes --> C[Architecture", graph)
        self.assertIn("BQ -- No --> BG", graph)
        category_section = template.split("## Category checkpoints\n", 1)[1].split("\n## ", 1)[0]
        rows = [line for line in category_section.splitlines() if line.startswith("| ")]
        category_rows = rows[2:10]
        self.assertEqual(len(category_rows), 8)
        for row in category_rows:
            with self.subTest(category_row=row):
                self.assertEqual(len(row.split("|")), 12)


if __name__ == "__main__":
    unittest.main()
