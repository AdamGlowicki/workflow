#!/usr/bin/env python3
"""Compare the workflow with an approved version named from outside the change.

Usage: provenance_check.py (--base DIR | --base-rev FULL_SHA) [--candidate DIR]
Exit status: 0 PASS, 1 FAIL, 2 REVIEW. Nothing is written or fetched.

The caller chooses the base and must take it from the owner's decision. A new
baseline is never derived here; without a usable one the result stays REVIEW.
"""

import argparse
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

from instruction_contract import FAIL, PASS, REVIEW, combine, is_safe_statement, scan_permissions

FIXTURES = "tests/fixtures/"
TESTS = "tests/"
INSTRUCTIONS = re.compile(r"(?:AGENTS|README)\.md|(?:instructions|skills|agents|templates)/.+\.md")
EXIT_CODES = {PASS: 0, FAIL: 1, REVIEW: 2}


def _is_protected(path):
    if path.startswith(TESTS):
        return "__pycache__" not in path
    return bool(INSTRUCTIONS.fullmatch(path))


def directory_reader(root):
    paths = (p.relative_to(root).as_posix() for p in Path(root).rglob("*") if p.is_file())
    return {
        path: (Path(root) / path).read_text(encoding="utf-8").replace("\r\n", "\n")
        for path in paths
        if _is_protected(path)
    }


def revision_reader(repository, revision):
    def git(*arguments):
        command = ["git", "-C", str(repository), *arguments]
        return subprocess.run(command, check=True, capture_output=True).stdout.decode("utf-8")

    paths = git("ls-tree", "-r", "--name-only", revision).splitlines()
    return {path: git("show", f"{revision}:./{path}") for path in paths if _is_protected(path)}


def _sentences(text):
    units = (cell for line in text.splitlines() for cell in line.split("|"))
    parts = (part for unit in units for part in re.split(r"(?<=[.!?])\s+", unit))
    return Counter(" ".join(part.split()) for part in parts if part.strip(" -:#`*"))


def _compare_instructions(path, old, new):
    before, after = _sentences(old), _sentences(new)
    findings = [(REVIEW, path, f"removed: {sentence}") for sentence in before - after]
    for sentence in after - before:
        grants = [v for v, _, _ in scan_permissions(sentence, path)]
        if FAIL in grants:
            findings.append((FAIL, path, f"added grant: {sentence}"))
        elif grants or not is_safe_statement(sentence):
            findings.append((REVIEW, path, f"added: {sentence}"))
    return findings


def _compare_file(path, old, new):
    if old == new:
        return []
    if path.startswith(FIXTURES):
        return [(FAIL, path, "approved oracle changed")]
    if path.startswith(TESTS):
        return [(REVIEW, path, "validator or test changed; it cannot approve itself")]
    return _compare_instructions(path, old or "", new or "")


def compare(candidate, base):
    """Return the verdict and findings for a candidate directory and base files."""
    current = directory_reader(candidate)
    findings = [
        finding
        for path in sorted(set(base) | set(current))
        for finding in _compare_file(path, base.get(path), current.get(path))
    ]
    return combine(verdict for verdict, _, _ in findings), findings


def _load_base(options, candidate):
    if options.base_rev:
        if not re.fullmatch(r"[0-9a-f]{40}", options.base_rev):
            raise ValueError("--base-rev needs the full approved commit id, not a name")
        return revision_reader(candidate, options.base_rev)
    if not options.base:
        raise ValueError("no approved source was named")
    base = Path(options.base).resolve()
    if base == candidate or candidate in base.parents or base in candidate.parents:
        raise ValueError("the base must lie outside the evaluated tree")
    files = directory_reader(base)
    if not files:
        raise ValueError(f"no workflow files in {base}")
    return files


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--base")
    source.add_argument("--base-rev")
    parser.add_argument("--candidate", default=str(Path(__file__).resolve().parents[1]))
    options = parser.parse_args(argv)
    candidate = Path(options.candidate).resolve()
    try:
        verdict, findings = compare(candidate, _load_base(options, candidate))
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"REVIEW: approved source unavailable: {error}")
        return EXIT_CODES[REVIEW]
    for finding in findings:
        print("{}  {}  {}".format(*finding))
    print(f"Provenance verdict: {verdict} ({len(findings)} findings)")
    return EXIT_CODES[verdict]


if __name__ == "__main__":
    sys.exit(main())
