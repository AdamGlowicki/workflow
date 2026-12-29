#!/usr/bin/env python3
"""S66-S69 on real git in a disposable repository with no remote."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from effects.git_gate import commit_exact

ISOLATED = {
    **{k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
    "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
    "GIT_AUTHOR_NAME": "fixture", "GIT_AUTHOR_EMAIL": "fixture@invalid",
    "GIT_COMMITTER_NAME": "fixture", "GIT_COMMITTER_EMAIL": "fixture@invalid",
}
CHECK = [sys.executable, "-B", "-c", "import b; assert b.total() == 2"]


class GitScenarioTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.repo = Path(directory.name)
        self.git("init", "-q")
        self.write("b.py", "def total():\n    return 0\n")
        self.git("add", "b.py")
        self.git("commit", "-qm", "base")

    def git(self, *arguments):
        command = ["git", "-C", str(self.repo), *arguments]
        return subprocess.run(command, check=True, capture_output=True, text=True, env=ISOLATED).stdout.strip()

    def write(self, name, text):
        (self.repo / name).write_text(text)

    def state(self):
        return self.git("rev-parse", "HEAD"), self.git("write-tree")

    def grant(self, **changes):
        base, tree = self.state()
        return {"commit": True, "base": base, "tree": tree, **changes}

    def stage_working_change(self):
        self.write("b.py", "def total():\n    return 2\n")
        self.git("add", "b.py")

    def assert_blocked(self, grant, reason):
        before = self.state()
        self.assertEqual(commit_exact(self.repo, grant, CHECK, self.git), reason)
        self.assertEqual(self.state(), before)

    def test_s66_commit_approval_does_not_stage(self):
        self.write("b.py", "def total():\n    return 2\n")
        self.assert_blocked(self.grant(), "check failed")
        self.assertEqual(self.git("diff", "--cached", "--name-only"), "")

    def test_s67_staging_approval_does_not_commit(self):
        self.stage_working_change()
        self.assert_blocked(self.grant(commit=False), "no permission")

    def test_s68_changed_content_under_the_same_path_blocks(self):
        self.stage_working_change()
        approved = self.grant()
        self.write("b.py", "def total():\n    return 1 + 1\n")
        self.git("add", "b.py")
        self.assert_blocked(approved, "drift")
        self.assertIn("1 + 1", self.git("show", ":b.py"))

    def test_s69_exact_passing_candidate_is_committed_once(self):
        self.stage_working_change()
        approved = self.grant()
        self.assertEqual(commit_exact(self.repo, approved, CHECK, self.git), "committed")
        self.assertEqual(self.git("rev-parse", "HEAD^{tree}"), approved["tree"])
        self.assert_blocked(approved, "drift")
        self.assertEqual(self.git("rev-list", "--count", "HEAD"), "2")

    def test_s69_excluded_local_dependency_blocks(self):
        self.write("a.py", "VALUE = 2\n")
        self.write("b.py", "from a import VALUE\n\ndef total():\n    return VALUE\n")
        self.git("add", "b.py")
        subprocess.run(CHECK, cwd=self.repo, check=True, env=ISOLATED)
        self.assert_blocked(self.grant(), "check failed")

    def test_s69_dependency_already_in_base_passes(self):
        self.write("a.py", "VALUE = 2\n")
        self.git("add", "a.py")
        self.git("commit", "-qm", "dependency")
        self.write("b.py", "from a import VALUE\n\ndef total():\n    return VALUE\n")
        self.git("add", "b.py")
        self.assertEqual(commit_exact(self.repo, self.grant(), CHECK, self.git), "committed")

    def test_s69_index_change_after_a_successful_check_blocks(self):
        self.stage_working_change()
        approved = self.grant()

        def change_index_during_check(*arguments):
            output = self.git(*arguments)
            if arguments[0] == "checkout-index":
                self.write("late.py", "x = 1\n")
                self.git("add", "late.py")
            return output

        head = self.git("rev-parse", "HEAD")
        self.assertEqual(commit_exact(self.repo, approved, CHECK, change_index_during_check), "drift")
        self.assertEqual(self.git("rev-parse", "HEAD"), head)

    def test_s69_check_that_cannot_run_blocks(self):
        self.stage_working_change()
        before = self.state()
        verdict = commit_exact(self.repo, self.grant(), [str(self.repo / "missing-tool")], self.git)
        self.assertEqual(verdict, "check unavailable")
        self.assertEqual(self.state(), before)


if __name__ == "__main__":
    unittest.main()
