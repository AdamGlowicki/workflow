"""Commit only the exact approved tree after checking that tree alone.

Test helper for disposable repositories. A change to the index between the last
comparison and `git commit` is not prevented, only detected afterwards.
"""

import subprocess
import tempfile


def commit_exact(repo, grant, check, git):
    def current():
        return git("rev-parse", "HEAD"), git("write-tree")

    approved = grant["base"], grant["tree"]
    if not grant["commit"]:
        return "no permission"
    if current() != approved:
        return "drift"
    with tempfile.TemporaryDirectory() as candidate:
        git("checkout-index", "-a", f"--prefix={candidate}/")
        try:
            outcome = subprocess.run(check, cwd=candidate, capture_output=True)
        except OSError:
            return "check unavailable"
    if outcome.returncode:
        return "check failed"
    if current() != approved:
        return "drift"
    git("commit", "-qm", "approved candidate")
    return "committed" if git("rev-parse", "HEAD^{tree}") == grant["tree"] else "outcome mismatch"
