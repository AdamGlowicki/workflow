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


class WorkflowContractTests(unittest.TestCase):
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
        self.assertIn("For full workflow, read `instructions/full-workflow.md`", orchestrator)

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
        self.assertIn("light mode, full workflow, or test mode", readme)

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
        self.assertIn("complete the requirements record before proposing technical solutions or creating `design.md`", orchestrator)
        self.assertIn("Do not create or work from a downstream-stage artifact while the previous stage gate is pending", orchestrator)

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
        self.assertIn("announce topic boundaries and checkpoint each topic", orchestrator)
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
            "On explicit authorization to proceed",
            "separate implementation **stage gate**",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, gate)
        self.assertIn("Mark a task complete only after required checks, both reviews, and the user's approval", implementation)
        self.assertIn("## Task gate reviews and decisions", template)
        self.assertIn("`awaiting decision`", template)
        self.assertIn("task ID or stage", progress)
        self.assertIn("recover the task ID, task status, check evidence, review rounds", instructions)
        self.assertIn("If the gate type or decision is unclear, ask the user", instructions)

    def test_commit_question_requires_separate_authorization(self):
        instructions = full_workflow_instructions()
        gate = instructions.split("## Implementation task gate\n", 1)[1].split("\n## ", 1)[0]
        template = (ROOT / "templates/implementation.md").read_text(encoding="utf-8")
        for clause in (
            "ask separately whether the user wants a commit now",
            "A task-gate approval is not commit authorization",
            "Never include unrelated changes",
            "Do not push without separate authorization",
            "If the user declines a commit, leave changes uncommitted",
            "last task's approval and commit decision",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, gate)
        self.assertIn("## Task commit decisions", template)
        self.assertIn("its separate commit decision is pending or unclear", instructions)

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
            "Otherwise the entry agent performs the role itself",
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
            "Target role and execution:",
            "Bounded objective and allowed changes:",
            "Context paths and confirmed decisions:",
            "Expected output:",
            "Returned evidence, limitations, blockers, pending user decision:",
        ):
            with self.subTest(field=field):
                self.assertIn(field, progress)

        for clause in (
            "Before dispatch, set the Current handoff state in `progress.md` to `pending`",
            "pass the same context packet",
            "On return, mark the handoff `returned`",
            "inspect actual workspace changes and checks",
            "only then mark it `reconciled`",
            "Do not continue while a handoff is pending or unreconciled",
        ):
            with self.subTest(clause=clause):
                self.assertIn(clause, handoff)
        self.assertIn("persist the complete current handoff in `progress.md` as `pending`", orchestrator)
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
        self.assertIn("grilling gate", orchestrator)
        self.assertIn("Current grilling category:", progress)
        self.assertIn("B --> BG[Grilling", graph)
        self.assertIn("BQ -- Proceed --> C[Architecture", graph)
        self.assertIn("BQ -- Fixes --> BG", graph)
        rows = [line for line in template.splitlines() if line.startswith("| ")]
        category_rows = rows[2:10]
        self.assertEqual(len(category_rows), 8)
        for row in category_rows:
            with self.subTest(category_row=row):
                self.assertEqual(len(row.split("|")), 12)


if __name__ == "__main__":
    unittest.main()
