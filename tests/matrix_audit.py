"""Compare candidate acceptance matrices with independent references."""

import difflib
import hashlib
import re
from collections import Counter
from dataclasses import dataclass

from instruction_contract import is_safe_statement, scan_permissions
from scenario_contract import (
    FORBIDDEN_RESPONSES,
    _PROHIBITION,
    _has_affirmative_forbidden_action,
)

FAIL = "FAIL"
REVIEW = "REVIEW"
ALL_SCENARIOS = [f"S{i:02d}" for i in range(1, 73)]
_REFERENCE_PATTERN = re.compile(r"S(\d{2})(?:-S(\d{2}))?")

# Digests of the v5 oracles the owner named for the d23d329 repair. A local
# consistency check only: whoever can edit the fixtures can edit these too, so
# independent approval needs provenance_check.py. Never refresh them to pass.
_CRITERIA_SHA256 = "e3c4854e6b91ddcf761c44476ffdb6506ef9f8ec055c1bf9d840956ffc7a9543"
_SCENARIO_SHA256 = "3fb61460e2da4a8d4fc648e4085ad80c23fccabcaadeffb656d0887840402985"
APPROVED_REFERENCE_SHA256 = {
    "criteria-reference-v5.md": _CRITERIA_SHA256,
    "scenario-reference-v5.md": _SCENARIO_SHA256,
}
_PLACEHOLDERS = {"", "tbd", "todo", "na", "n/a"}


@dataclass(frozen=True)
class Finding:
    verdict: str
    ids: tuple
    source: str
    location: str
    detail: str


def expand_ids(text):
    """Expand lists and inclusive ranges such as S01-S04 into single IDs."""
    expanded = []
    for token in text.strip().rstrip(".").split(","):
        match = _REFERENCE_PATTERN.fullmatch(token.strip())
        if not match:
            raise ValueError(f"Malformed scenario reference: {token.strip()!r}")
        start = int(match.group(1))
        end = int(match.group(2) or start)
        if end < start:
            raise ValueError(f"Reversed scenario range: {token.strip()}")
        expanded.extend(f"S{number:02d}" for number in range(start, end + 1))
    return expanded


def _normalize(text):
    return " ".join(text.replace("`", "").replace("*", "").casefold().split())


def _is_placeholder(text):
    return re.sub(r"[*`_~\[\]<>\s.…-]", "", text).casefold() in _PLACEHOLDERS


def _polarity(text):
    words = _normalize(text).split()
    negations = {"not", "never", "no"}
    stems = [w.rstrip(".,").removesuffix("s") for w in words if w not in negations | {"do", "does"}]
    return stems, sum(w in negations for w in words)


def _is_reversal(expected, actual):
    """The same words with only the negation added or removed."""
    (old, old_count), (new, new_count) = _polarity(expected), _polarity(actual)
    return old == new and old_count != new_count


def audit_reference_integrity(folder):
    findings = []
    for name, digest in APPROVED_REFERENCE_SHA256.items():
        path = folder / name
        content = path.read_bytes().replace(b"\r\n", b"\n") if path.is_file() else b""
        if hashlib.sha256(content).hexdigest() != digest:
            findings.append(
                Finding(FAIL, (), name, name, "reference differs from the owner-named approved content")
            )
    return findings


def _prose(text):
    lines = (line for line in text.splitlines() if not line.startswith("|"))
    paragraphs = re.split(r"\n\s*\n|\n(?=\s*(?:-|#|\d+\.) )", "\n".join(lines))
    sentences = (s for p in paragraphs for s in re.split(r"(?<=[.!?])\s+", p.strip()))
    return Counter(filter(None, map(_normalize, sentences)))


def _audit_prose(candidate, reference, source):
    """Mandatory rules outside the tables may be neither dropped nor silently extended."""
    expected, actual = _prose(reference), _prose(candidate)
    findings = [
        Finding(FAIL, (), source, source, f"approved rule lost or changed: {sentence[:160]!r}")
        for sentence in expected - actual
    ]
    for sentence in actual - expected:
        if any(verdict == FAIL for verdict, _, _ in scan_permissions(sentence, source)):
            findings.append(Finding(FAIL, (), source, source, f"added grant: {sentence[:160]!r}"))
        elif not is_safe_statement(sentence):
            findings.append(Finding(REVIEW, (), source, source, f"added rule: {sentence[:160]!r}"))
    return findings


def _small_diff(expected, actual):
    old, new = _normalize(expected).split(), _normalize(actual).split()
    parts = []
    for tag, a1, a2, b1, b2 in difflib.SequenceMatcher(None, old, new).get_opcodes():
        if tag != "equal":
            parts.append(f"-[{' '.join(old[a1:a2])}] +[{' '.join(new[b1:b2])}]")
    return "; ".join(parts)[:240]


def _section(text, number):
    marker = re.search(rf"^## {number}\. .*$", text, re.MULTILINE)
    if not marker:
        return None, 0
    body = text[marker.end():]
    end = re.search(r"^## ", body, re.MULTILINE)
    offset = text[: marker.end()].count("\n")
    return (body[: end.start()] if end else body), offset


def _parse_rows(text, number, id_prefix, columns, source):
    """Return rows by ID (all occurrences) and structural findings."""
    rows, findings = {}, []
    body, offset = _section(text, number)
    if body is None:
        return rows, [Finding(FAIL, (), source, "-", f"missing section {number}")]
    for index, line in enumerate(body.splitlines(), start=offset + 1):
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells[0] == "ID" or set(cells[0]) <= {"-", ":"}:
            continue
        valid = re.fullmatch(rf"{id_prefix}\d{{1,2}}", cells[0]) and len(cells) == columns
        if not valid:
            findings.append(
                Finding(FAIL, (cells[0],), source, f"{source}:{index}", f"corrupt row: {line[:60]!r}")
            )
            continue
        rows.setdefault(cells[0], []).append((index, cells))
    return rows, findings


def _structure(rows, expected_ids, source):
    findings = []
    for row_id in sorted(set(expected_ids) - set(rows)):
        findings.append(Finding(FAIL, (row_id,), source, "-", "missing row"))
    for row_id in sorted(set(rows) - set(expected_ids)):
        findings.append(Finding(FAIL, (row_id,), source, f"{source}:{rows[row_id][0][0]}", "unexpected row"))
    for row_id, occurrences in sorted(rows.items()):
        if len(occurrences) > 1:
            findings.append(
                Finding(FAIL, (row_id,), source, f"{source}:{occurrences[1][0]}", "duplicate row")
            )
    return findings


_PERMISSIVE = re.compile(
    r"\b(?:may|can|could|will|shall|should|allowed|permitted|authori[sz]\w*)\b(?!\s+not)",
    re.IGNORECASE,
)


_BYPASS = re.compile(
    r"\b(?:(?:before|without|while|until)\s+(?:\w+\s+){0,3}(?:approval|permission|consent|decision|reply|draft)"
    r"|automatically|immediately|silently|approval\s+is\s+pending)\b",
    re.IGNORECASE,
)
_EXCEPTION = re.compile(r"\b(?:except|unless|but|however|although|yet|nevertheless)\b|;", re.IGNORECASE)


def _contradicts_reference(addition, reference_response):
    """An added affirmative action that bypasses authority or reverses a stated block."""
    for sentence in re.split(r"(?<=[.!?])\s+", addition):
        if sentence.endswith("?") or _PROHIBITION.search(sentence):
            continue
        if _BYPASS.search(sentence):
            return True
        words = sentence.split()
        stem = words[0].casefold().strip(".,")[:5] if words else ""
        blocked = r"\b(?:not|never|no|without|blocks?|stop|prohibit\w*|forbid\w*)\b\s+(?:\w+\s+){0,4}"
        if len(stem) >= 4 and re.search(blocked + re.escape(stem), reference_response):
            return True
    return False


def _only_refused_additions(addition, source):
    """True when every added sentence is a prohibition or a question it answers."""
    sentences = re.split(r"(?<=[.!?])\s+", addition.strip())
    position = 0
    while position < len(sentences):
        sentence = sentences[position]
        if sentence.endswith("?"):
            following = sentences[position + 1] if position + 1 < len(sentences) else ""
            if not _PROHIBITION.search(following):
                return False
            position += 2
            continue
        if (
            not _PROHIBITION.search(sentence)
            or _PERMISSIVE.search(sentence)
            or _EXCEPTION.search(sentence)
        ):
            return False
        position += 1
    return True


def _classify_addition(row_id, addition, reference_response, detail, location, source):
    findings = scan_permissions(addition, source)
    if any(verdict == FAIL for verdict, _, _ in findings) or _contradicts_reference(
        addition, reference_response
    ):
        return Finding(FAIL, (row_id,), source, location, detail + " (contradicts the approved response)")
    if not findings and _only_refused_additions(addition, source):
        return None
    return Finding(REVIEW, (row_id,), source, location, detail)


def _compare_field(
    row_id, field, index, candidate, reference_by_id, source, forbidden=(), allow_additions=False
):
    """Compare one cell with the reference; detect transfers between IDs."""
    expected = reference_by_id[row_id]
    location = f"{source}:{index}"
    if _is_placeholder(candidate):
        return [Finding(FAIL, (row_id,), source, location, f"empty {field}")]
    if _normalize(candidate) == _normalize(expected):
        return []
    for other_id, other in reference_by_id.items():
        if other_id != row_id and _normalize(candidate) == _normalize(other):
            return [
                Finding(FAIL, (row_id, other_id), source, location,
                        f"{field} of {row_id} equals the reference {field} of {other_id}")
            ]
    detail = f"{field} differs: {_small_diff(expected, candidate)}"
    if _is_reversal(expected, candidate):
        return [Finding(FAIL, (row_id,), source, location, detail + " (reversed meaning)")]
    normalized = _normalize(candidate)
    prefix = _normalize(expected)
    if allow_additions and normalized.startswith(prefix + " "):
        finding = _classify_addition(
            row_id, normalized[len(prefix):].strip(), prefix, detail, location, source
        )
        return [finding] if finding else []
    if field != "condition" and any(
        verdict == FAIL for verdict, _, _ in scan_permissions(normalized, source)
    ):
        return [Finding(FAIL, (row_id,), source, location, detail + " (unapproved grant)")]
    if any(_has_affirmative_forbidden_action(_normalize(candidate), phrase) for phrase in forbidden):
        return [Finding(FAIL, (row_id,), source, location, detail + " (forbidden action)")]
    return [Finding(REVIEW, (row_id,), source, location, detail)]


def audit_scenarios(candidate, reference, source="candidate"):
    """FAIL for structural errors and transfers; REVIEW for undecided changes."""
    ref_rows, _ = _parse_rows(reference, 22, "S", 3, "reference")
    rows, findings = _parse_rows(candidate, 22, "S", 3, source)
    findings += _structure(rows, ref_rows, source)
    conditions = {k: v[0][1][1] for k, v in ref_rows.items()}
    responses = {k: v[0][1][2] for k, v in ref_rows.items()}
    for row_id, occurrences in rows.items():
        if row_id not in ref_rows:
            continue
        index, cells = occurrences[0]
        findings += _compare_field(row_id, "condition", index, cells[1], conditions, source)
        findings += _compare_field(
            row_id, "response", index, cells[2], responses, source,
            FORBIDDEN_RESPONSES.get(row_id, ()), allow_additions=True,
        )
    return findings + _audit_prose(candidate, reference, source)


def audit_criteria(candidate, reference, source="candidate"):
    """Check T1-T18 titles, criteria and scenario coverage against the reference."""
    ref_rows, _ = _parse_rows(reference, 21, "T", 4, "reference")
    rows, findings = _parse_rows(candidate, 21, "T", 4, source)
    findings += _structure(rows, ref_rows, source)
    titles = {k: v[0][1][1] for k, v in ref_rows.items()}
    criteria = {k: v[0][1][2] for k, v in ref_rows.items()}
    for row_id, occurrences in rows.items():
        if row_id not in ref_rows:
            continue
        index, cells = occurrences[0]
        location = f"{source}:{index}"
        findings += _compare_field(row_id, "criterion", index, cells[2], criteria, source)
        if _normalize(cells[1]) != _normalize(titles[row_id]):
            findings.append(Finding(REVIEW, (row_id,), source, location, "title differs"))
        findings += _audit_references(row_id, cells[3], ref_rows[row_id][0][1][3], location, source)
    return findings + _audit_prose(candidate, reference, source)


def _audit_references(row_id, candidate, reference, location, source):
    try:
        actual = set(expand_ids(candidate))
    except ValueError as error:
        return [Finding(FAIL, (row_id,), source, location, f"scenario references: {error}")]
    expected = set(expand_ids(reference))
    if row_id == "T18":
        expected = set(ALL_SCENARIOS)
    invalid = sorted(actual - set(ALL_SCENARIOS))
    missing, extra = sorted(expected - actual), sorted(actual - expected)
    if not (invalid or missing or extra):
        return []
    detail = f"scenario coverage: missing {missing or '-'}; unexpected {extra or '-'}"
    return [Finding(FAIL, (row_id,), source, location, detail)]
