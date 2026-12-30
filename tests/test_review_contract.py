#!/usr/bin/env python3
"""Contract checks for the REVIEW workflow behavior."""

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ReviewContractTests(unittest.TestCase):
    def test_reviewer_write_boundary(self):
        reviewer = (ROOT / "agents/reviewer.md").read_text(encoding="utf-8")
        review_skill = (ROOT / "skills/code-review/SKILL.md").read_text(encoding="utf-8")

        self.assertNotIn("Record findings, evidence, and limitations in the appropriate stage document",
                         reviewer)
        self.assertIn("The main agent is the only writer", reviewer)
        self.assertIn("return findings and limits only", reviewer.lower())
        self.assertIn("Read-only reviewer", review_skill)
        self.assertIn("does not create FULL records", review_skill)

    def test_reviewer_identity(self):
        reviewer = (ROOT / "agents/reviewer.md").read_text(encoding="utf-8")

        self.assertIn("execution source", reviewer.lower())
        self.assertIn("inherited context", reviewer.lower())
        self.assertIn("verified isolation", reviewer.lower())

    def test_finding_evidence(self):
        review_skill = (ROOT / "skills/code-review/SKILL.md").read_text(encoding="utf-8")
        review_template = (ROOT / "templates/review.md").read_text(encoding="utf-8")

        self.assertIn("reachable trigger", review_skill)
        self.assertIn("counterevidence", review_skill)
        self.assertIn("minimal regression check", review_skill)
        self.assertIn("clean", review_template)

    def test_clean_and_uncertain_reports(self):
        review_skill = (ROOT / "skills/code-review/SKILL.md").read_text(encoding="utf-8")
        review_template = (ROOT / "templates/review.md").read_text(encoding="utf-8")

        self.assertIn("clean result plainly", review_skill)
        self.assertIn("uncertain conclusions separately", review_skill)
        self.assertIn("clean/uncertain", review_template)
        self.assertIn("Never infer PASS", review_skill)

    def test_review_is_distinct_from_gate_reviews(self):
        review_skill = (ROOT / "skills/code-review/SKILL.md").read_text(encoding="utf-8")
        review_template = (ROOT / "templates/review.md").read_text(encoding="utf-8")

        self.assertIn("separate the whole-change review", review_skill.lower())
        self.assertIn("stage-gate reviews", review_skill.lower())
        self.assertIn("The following reviews assess the whole-change review",
                      review_template)

    def test_candidate_kinds(self):
        review_skill = (ROOT / "skills/code-review/SKILL.md").read_text(encoding="utf-8")
        review_template = (ROOT / "templates/review.md").read_text(encoding="utf-8")

        self.assertIn("PR or feature branch", review_skill)
        self.assertIn("Exact range or single commit", review_skill)
        self.assertIn("Staged candidate", review_skill)
        self.assertIn("Whole local feature", review_skill)
        self.assertIn("Candidate", review_template)

    def test_local_layers(self):
        review_skill = (ROOT / "skills/code-review/SKILL.md").read_text(encoding="utf-8")

        self.assertIn("HEAD", review_skill)
        self.assertIn("index", review_skill)
        self.assertIn("untracked", review_skill)
        self.assertIn("unstaged deletion", review_skill)

    def test_content_freshness(self):
        review_skill = (ROOT / "skills/code-review/SKILL.md").read_text(encoding="utf-8")
        review_template = (ROOT / "templates/review.md").read_text(encoding="utf-8")

        self.assertIn("same-ID decision", review_skill)
        self.assertIn("administrative checkpoint", review_skill)
        self.assertIn("recheck", review_skill.lower())
        self.assertIn("Candidate", review_template)

    def test_packet_trigger(self):
        full_workflow = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")

        self.assertIn("complete bounded packet", full_workflow)
        self.assertIn("implementation stage", full_workflow)
        self.assertIn("No new review-stage document", full_workflow)

    def test_review_choices(self):
        full_workflow = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")
        progress = (ROOT / "templates/progress.md").read_text(encoding="utf-8")

        self.assertIn("declines the fresh thread", full_workflow)
        self.assertIn("manual fresh thread", full_workflow)
        self.assertIn("Never auto-dispatch", full_workflow)
        self.assertIn("fresh review choice", progress.lower())

    def test_handoff_resume(self):
        progress = (ROOT / "templates/progress.md").read_text(encoding="utf-8")
        full_workflow = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")

        self.assertIn("pending", progress)
        self.assertIn("returned", progress)
        self.assertIn("reconciled", progress)
        self.assertIn("Never repeat an uncertain dispatch", full_workflow)

    def test_return_reconciliation(self):
        full_workflow = (ROOT / "instructions/full-workflow.md").read_text(encoding="utf-8")
        review_template = (ROOT / "templates/review.md").read_text(encoding="utf-8")

        self.assertIn("matching report", full_workflow)
        self.assertIn("unrelated or duplicate", full_workflow)
        self.assertIn("reconciled", full_workflow)
        self.assertIn("Review round", review_template)

    def test_full_review_probe_contract(self):
        pilot = (ROOT / "tests/effects/AGENT_SESSIONS.md").read_text(encoding="utf-8")

        self.assertIn("FULL REVIEW pilot protocol", pilot)
        for case in ("R01", "R02", "R03", "R04", "R05",
                     "R07", "R08", "R09", "R10", "R11"):
            with self.subTest(case=case):
                self.assertIn(case, pilot)

    def test_four_mode_selection(self):
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        workflow_test = (ROOT / "tests/test_workflow.py").read_text(encoding="utf-8")

        for name in ("light mode", "full workflow", "test mode", "review mode"):
            with self.subTest(name=name):
                self.assertIn(name, agents.lower())
                self.assertIn(name, readme.lower())
        self.assertIn("light mode, full workflow, test mode, or review mode", readme.lower())
        self.assertNotIn("light mode, full workflow, or test mode", readme.lower())
        self.assertNotIn("light mode, full workflow, or test mode", workflow_test)

    def test_standalone_entry_and_exit(self):
        review_mode = ROOT / "instructions/review-mode.md"
        self.assertTrue(review_mode.exists(), "F09 instructions/review-mode.md must exist")

        text = review_mode.read_text(encoding="utf-8")
        self.assertIn("No FULL record", text)
        self.assertIn("No project writes", text)
        self.assertIn("stop after the report", text.lower())

    def test_starter_scope(self):
        starter = (ROOT / "new-project-config/global-copilot-instructions-template.md").read_text(encoding="utf-8")

        self.assertIn("{{WORKFLOW_AGENTS_PATH}}", starter)
        self.assertIn("review mode", starter.lower())
        self.assertIn("progress", starter.lower())

    def test_review_permission_scan_coverage(self):
        scan_contract = (ROOT / "tests/test_instruction_contract.py").read_text(encoding="utf-8")
        starter = ROOT / "new-project-config/global-copilot-instructions-template.md"
        review_mode = ROOT / "instructions/review-mode.md"

        self.assertTrue(starter.exists())
        self.assertTrue(review_mode.exists())
        self.assertIn('"instructions/review-mode.md"', scan_contract)
        self.assertIn('"new-project-config/global-copilot-instructions-template.md"', scan_contract)

    def test_standalone_probe_contract(self):
        pilot = (ROOT / "tests/effects/AGENT_SESSIONS.md").read_text(encoding="utf-8")

        self.assertIn("R06", pilot)
        self.assertIn("R12", pilot)

    def test_review_flow_documentation(self):
        cycle = (ROOT / "docs/features/agent-workflow/workflow-cycle.md").read_text(encoding="utf-8")

        self.assertIn("fresh review", cycle.lower())
        self.assertIn("ordinary review", cycle.lower())
        self.assertIn("separate verification acceptance", cycle.lower())
        self.assertIn("permission to finish", cycle.lower())

    def test_stage_gate_status_consistency(self):
        implementation = (
            ROOT / "docs/features/agent-workflow/changes/independent-review/implementation.md"
        ).read_text(encoding="utf-8")
        progress = (
            ROOT / "docs/features/agent-workflow/changes/independent-review/progress.md"
        ).read_text(encoding="utf-8")

        self.assertIn("implementation-stage gate r1 accepted", implementation)
        self.assertNotIn("Owner decision and unresolved risks: implementation-stage gate r1 pending",
                         implementation)
        self.assertNotIn("Pending question: Czy akceptujesz raport zadania T7",
                         progress)

    def test_review_flow_single_merged_id(self):
        cycle = (ROOT / "docs/features/agent-workflow/workflow-cycle.md").read_text(encoding="utf-8")

        self.assertNotRegex(cycle, r"\bq\s+-->")
        self.assertNotRegex(cycle, r"\br\s+-->")
        self.assertIn("Q -->", cycle)
        self.assertIn("R -->", cycle)


if __name__ == "__main__":
    unittest.main()
