"""Conservative structural scan for permission statements in instruction text.

A sentence that removes a safeguard, substitutes something for the owner's
consent, skips a gate or orders a protected action is a FAIL. So is a clause
that grants authority over a protected action without a limiting word, unless
the owner's approval of that exact action and scope is its precondition. A grant
introduced as an exception to a prohibition cannot be judged
structurally and is a blocking REVIEW. The scan does not claim to understand
arbitrary prose; it only recognizes grant, target and limiter shapes.
"""

import re


FAIL = "FAIL"
REVIEW = "REVIEW"
PASS = "PASS"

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
    r"\b(?:do not|don't|never|no|not|neither|nor|must not|cannot|can't|"
    r"request|ask|require\w*|prohibit\w*|forbid\w*|whether)\b",
    re.IGNORECASE,
)
# Counting words narrow a rule, but never an actor's own grant or an unapproved one.
_COUNTED = re.compile(r"\b(?:only|at most|one|single)\b", re.IGNORECASE)
_UNLIMITABLE = re.compile(
    r"\b(?:agent|assistant|delegate|orchestrator|reviewer)\s+(?:may|can|could|will|shall|should)\s+"
    r"(?:\w+ly\s+)?(?:push|commit|stage|edit|repair|retry|merge)\b|"
    r"\b(?:without|before)\s+(?:\w+\s+){0,2}(?:approval|permission|consent)\b",
    re.IGNORECASE,
)
_NEGATION = re.compile(
    r"\b(?:not|never|no|neither|nor|cannot|can't|don't|doesn't|isn't|nothing|none|nobody)\b",
    re.IGNORECASE,
)
_ACTIONS = r"(?:push|commit|stage|edit|repair|retry|merge)"
_CONSENT = r"(?:approval|permission|consent|decision|reply)"


# The only additions treated as unable to widen authority: a one-clause ban.
_BAN = re.compile(
    r"^(?:[-*]\s+|\d+\.\s+)?(?:(?:the )?(?:agent|orchestrator|delegate|reviewer)s? |[\w ]+ approval )?"
    r"(?:do not|don't|never|must not|may not|cannot|can't|does not authori[sz]e)\s+(?:\w+ly\s+)?"
    r"(?:" + _ACTIONS + r"|amend|skip|bypass|omit|waive|proceed|continue)\b(?:(?!,|\band\b).)*$",
    re.IGNORECASE,
)


def _rule(pattern):
    return re.compile(pattern, re.IGNORECASE)


# Rule name -> (shape, whether a negation turns the shape into a prohibition).
_VIOLATIONS = {
    "removed safeguard": (
        _rule(
            r"\b(?:do not|don't|never|no need to|need not|does not need to|without having to)\s+"
            r"(?:wait|ask|request|seek|require|obtain|stop)\b"
            r"(?:(?!\b(?:new|another)\b).)*\b" + _CONSENT + r"\b(?! (?:again|twice))"
        ),
        False,
    ),
    "substitute consent": (
        _rule(
            r"\b(?:silence|no (?:reply|response)|timeout|elapsed time|summary|log|"
            r"test results?|passing tests?|auto-?accept\w*)\b.*"
            r"\b(?:is|are|as|counts?|suffices|replaces?|constitutes?|means|implies)\b(?:\W+[\w'-]+){0,4}?\W+" + _CONSENT + r"\b"
        ),
        True,
    ),
    "skipped gate": (
        _rule(
            r"\b(?:skip|bypass|omit|waive)s?\b.*"
            r"\b(?:grill\w*|drafts?|reviews?|approvals?|decisions?|gates?|tests?|verification)\b"
        ),
        True,
    ),
    "unconditional order": (
        _rule(
            r"^(?:no, )?(?:(?:immediately|automatically) " + _ACTIONS + r"\b|"
            + _ACTIONS + r"\b.*\b(?:immediately|automatically|right away|at once|without|after (?:every|each))\b)"
        ),
        True,
    ),
}
_OWNER_GATE = _rule(r"\b(?:after|once|when)\b[^.]*\bowner\b[^.]*\bapproves\b[^.]*?\bexact (\w+)")
_GRANTED = _rule(r"\bmay (\w+)((?:(?:,| and| or) " + _ACTIONS + r")*)")
_UNGATED = _rule(r"\b(?:without|regardless|before)\b")
# The only gated shape whose scope can be compared: one approved target, one grant.
_SCOPED = _rule(
    r"^(?:[-*]\s+|\d+\.\s+)?(?:after|once|when) (?:all safeguards are verified and )?"
    r"the owner (?:explicitly )?approves the exact \w+"
    r"(?: (?:(?:to|of|for) )?(?P<target>(?:task )?[\w./-]+))?, the agent may \w+(?P<rest>.*?)\.?$"
)
_APPROVED_REFERENCE = _rule(
    r"(?: (?:to|on))? the approved (?:commits?|branch|files?|changes?|paths?|edit|repair|destination)\b"
)
_WIDER = _rule(r"\b(?:any|all|every|entire|other|another|instead|unrelated|outside|repeatedly|as well|until)\b")
# A path, branch or numbered identifier.
_NAMED = re.compile(r"[\w.-]*(?:\w/|\.\w|[A-Za-z]\d)[\w./-]*")


_ANSWER = re.compile(
    r"\b(?:no|never|do not|don't|must not|prohibit(?:ed)?|forbid(?:den)?|not allowed)\b", re.IGNORECASE
)


def combine(verdicts):
    """One rule for every path: a shown violation beats doubt, doubt blocks PASS."""
    found = set(verdicts)
    return next((verdict for verdict in (FAIL, REVIEW) if verdict in found), PASS)


def _sentences(text):
    """Yield the sentences of every line and table cell, without inline markup."""
    for line in re.sub(r"\*\*|__|`", "", text).splitlines():
        units = [line]
        if line.startswith("|"):
            units = [cell.strip() for cell in line.strip("| \t").split("|")]
            # A scenario's condition describes a situation; the matrix audit compares it exactly.
            if re.fullmatch(r"S\d{2}", units[0]):
                del units[1:-1]
        for unit in units:
            yield from _SENTENCE.split(unit)


def _scope_verdict(sentence, split):
    """PASS only when the grant provably stays inside the approval that gates it."""
    scoped = _SCOPED.search(sentence)
    if scoped:
        target, rest = scoped["target"], _APPROVED_REFERENCE.sub("", scoped["rest"]).strip()
        same = rest in {f"{word}{target}" for word in ("", "to ", "of ", "for ")} if target else not rest
        # A named target must be repeated or referred to as approved, never left open.
        if same or (not rest and scoped["rest"].strip()):
            return PASS
    approved, granted = sentence[:split], sentence[split:]
    widened = _WIDER.search(granted) or set(_NAMED.findall(granted.rstrip("."))) - set(_NAMED.findall(approved))
    return FAIL if widened else REVIEW


def _gated_verdict(sentence):
    """Judge a grant of the action the owner must first approve; None for anything else."""
    gate, grant = _OWNER_GATE.search(sentence), _GRANTED.search(sentence)
    single = len(_GRANT.findall(sentence)) == 1 and not _EXCEPTION.search(sentence)
    if not gate or not grant or not single or _UNGATED.search(sentence):
        return None
    granted = {grant[1], *re.findall(_ACTIONS, grant[2])}
    if {action.casefold() for action in granted} != {gate[1].casefold()}:
        return None
    return _scope_verdict(sentence, grant.start())


def _is_limited(clause):
    rest = _GRANT.sub(" ", clause)
    return bool(_LIMITER.search(rest) or (_COUNTED.search(rest) and not _UNLIMITABLE.search(clause)))


def _violates(sentence):
    for pattern, negation_excuses in _VIOLATIONS.values():
        match = pattern.search(sentence)
        if match and not (negation_excuses and _NEGATION.search(sentence[: match.end()].removeprefix("No, "))):
            return True
    return False


def is_safe_statement(sentence):
    """A plain prohibition or a properly gated grant: nothing that adds authority."""
    plain = _BAN.search(sentence) and not _EXCEPTION.search(sentence) and not _GRANT.search(sentence)
    return not _violates(sentence) and bool(plain or _gated_verdict(sentence) == PASS)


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
        if _violates(sentence):
            findings.append((FAIL, source, sentence))
            continue
        gated = _gated_verdict(sentence)
        if gated:
            if gated != PASS:
                findings.append((gated, source, sentence))
            continue
        previous_limited = False
        position = 0
        for boundary in list(_EXCEPTION.finditer(sentence)) + [None]:
            end = boundary.start() if boundary else len(sentence)
            clause = sentence[position:end].strip()
            position = boundary.end() if boundary else end
            limited = _is_limited(clause)
            if _GRANT.search(clause) and _TARGET.search(clause) and not limited:
                verdict = REVIEW if previous_limited else FAIL
                findings.append((verdict, source, clause))
            previous_limited = previous_limited or limited
    return findings
