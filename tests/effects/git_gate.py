"""Commit only the exact approved tree, on the approved branch, after checking that tree alone.

Test helper for disposable repositories. A change to the index between the last
comparison and `git commit` is not prevented, only detected afterwards; the same
holds for a branch switch in that window. `grant["branch"]` is a full ref name;
a detached HEAD reads as "HEAD" and needs that explicit value.
"""

import subprocess
import tempfile


def commit_exact(repo, grant, check, git):
    def branch():
        return git("rev-parse", "--symbolic-full-name", "HEAD")

    def current():
        return branch(), git("rev-parse", "HEAD"), git("write-tree")

    approved = grant.get("branch"), grant["base"], grant["tree"]
    if not grant["commit"] or not grant.get("branch"):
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
    landed = branch(), git("rev-parse", "HEAD^@"), git("rev-parse", "HEAD^{tree}")
    return "committed" if landed == approved else "outcome mismatch"
