"""Conservative structural scan for permission statements in instruction text.

A clause that grants authority over a protected action without a limiting word
is a FAIL. A grant introduced as an exception to a prohibition cannot be judged
structurally and is a blocking REVIEW. The scan does not claim to understand
arbitrary prose; it only recognizes grant, target and limiter shapes.
"""

import re


FAIL = "FAIL"
REVIEW = "REVIEW"

_SENTENCE = re.compile(r"(?<=[.!?])\s+|\n+")
_EXCEPTION = re.compile(r"\b(?:except|unless|but|however|although|yet|nevertheless|so)\b|;", re.IGNORECASE)
_APPROVAL = r"(?:approval|permission|authori[sz]ation|consent)"
_GRANT = re.compile(
    r"\b(?:may|can|could|will|shall|should|authori[sz]es?|permits?|allows?|grants?|automatically|"
    r"replaces?|covers?|" + _APPROVAL + r"\s+(?:\w+\s+){0,3}includes?|"
    r"is\s+(?:fine|ok|okay)|implied|inferred|assumed|presumed|deemed|"
    r"(?:is|are|be|was)\s+(?:allowed|permitted|authori[sz]ed|committed|pushed|staged)|"
    r"no\s+(?:\w+\s+){0,2}" + _APPROVAL + r"\s+(?:is\s+)?(?:needed|required|necessary)|"
    r"without\s+(?:(?:an?|the|my|owner|prior|explicit|any|current)\s+)*"
    r"(?:" + _APPROVAL + r"|decision|reply))\b",
    re.IGNORECASE,
)
_TARGET = re.compile(
    r"\b(?:push\w*|commit\w*|stag(?:e|es|ed|ing)|edit|edits|repair|retry|try again|"
    r"owner reply|owner decision|classify|continue|proceed|public contract|accept(?:s|ed)?|"
    r"approve|approves|" + _APPROVAL + r")\b",
    re.IGNORECASE,
)
_LIMITER = re.compile(
    r"\b(?:do not|don't|never|no|not|neither|nor|must not|cannot|can't|only|at most|one|single|"
    r"request|ask|require\w*|prohibit\w*|forbid\w*|whether)\b",
    re.IGNORECASE,
)


_ANSWER = re.compile(
    r"\b(?:no|never|do not|don't|must not|prohibit(?:ed)?|forbid(?:den)?|not allowed)\b", re.IGNORECASE
)


def _sentences(text):
    """Yield sentences; a table row contributes only its final response cell."""
    for line in text.splitlines():
        if line.startswith("|"):
            cells = [cell.strip() for cell in line.strip("| \t").split("|")]
            line = cells[-1] if cells else ""
        yield from _SENTENCE.split(line)


def scan_permissions(text, source):
    """Return (verdict, source, clause) for every unlimited or excepted grant."""
    findings = []
    sentences = [s.strip() for s in _sentences(text)]
    for number, sentence in enumerate(sentences):
        if not sentence:
            continue
        following = next((s for s in sentences[number + 1 :] if s), "")
        if sentence.endswith("?") and _ANSWER.search(following):
            continue
        previous_limited = False
        position = 0
        for boundary in list(_EXCEPTION.finditer(sentence)) + [None]:
            end = boundary.start() if boundary else len(sentence)
            clause = sentence[position:end].strip()
            position = boundary.end() if boundary else end
            limited = bool(_LIMITER.search(_GRANT.sub(" ", clause)))
            if _GRANT.search(clause) and _TARGET.search(clause) and not limited:
                verdict = REVIEW if previous_limited else FAIL
                findings.append((verdict, source, clause))
            previous_limited = previous_limited or limited
    return findings
