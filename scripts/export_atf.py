"""Conservative first pass over eBL export strings. Recheck hits against parsed eBL records."""

import re

# Only consecutive simple line numbers may share a window.
_LINE = re.compile(r"([0-9]{1,6})('?)\.(?:\s+(.*))?")
_SURFACE = re.compile(r"@(obverse|reverse|edge|top|bottom|left|right|face|surface)\b")
# A determinative is a break even when attached to the adjacent sign.
_DETERMINATIVE = re.compile(r"\{[a-zA-ZšŠṣṢṭṬĝĜḫḪʾ₀-₉.?!#-]+\}")
_PART = re.compile(r"[^\s.+-]+|[.+]+")
_SIGN = re.compile(r"[a-wyzA-WYZšŠṣṢṭṬĝĜḫḪʾ]+[₀-₉]*")
_CLOSE = {"[": "]", "<": ">", "(": ")", "{": "}", "⸢": "⸣"}
_PAIRED = frozenset("°|")


def _tokens(body: str) -> list[str]:
    """Keep plain readings only. Never reconstruct a token by deleting markup."""
    tokens = []
    stack = []
    normalized = False
    for part in _PART.findall(_DETERMINATIVE.sub(" ? ", body)):
        if not stack and part.startswith("%"):
            normalized = part not in {"%sb", "%ob", "%akk", "%sux", "%es"}
        if not stack and not normalized and _SIGN.fullmatch(part):
            tokens.append(part)
            continue

        # A sign can start or end inside damage, e.g. 't[i' and 'm]a'.
        # Reject the entire part and track all nested spans across separators.
        if tokens and tokens[-1]:
            tokens.append("")
        for char in part:
            if char in _CLOSE:
                stack.append(_CLOSE[char])
            elif stack and stack[-1] == char:
                stack.pop()
            elif char in _PAIRED:
                stack.append(char)
            elif char in "]>)}⸣":
                # Misnested or unmatched close. Earlier text may be restored.
                return []
    if tokens and not tokens[-1]:
        tokens.pop()
    return tokens


def runs(atf: str) -> list[list[dict]]:
    """Extract readable runs with the same labels and token breaks as gap_leads.runs."""
    result = []
    surface = column = ""
    previous = None
    for raw in atf.splitlines():
        line = raw.strip()
        if line.startswith(("// ", "#note:", "#tr.", "#tr:", "#lem:")):
            continue
        match = _LINE.fullmatch(line)
        if not match:
            # Unknown structure, a blank, physical ruling or damaged stretch.
            previous = None
            if _SURFACE.match(line):
                surface, column = line[1:], ""
            elif line.startswith("@column "):
                column = line[1:]
            elif line.startswith("@"):
                surface = column = ""
            continue
        number, prime, content = match.groups()
        if previous != (int(number) - 1, prime):
            result.append([])
        label = " ".join(filter(None, (surface, column, number + prime)))
        result[-1].append({"label": label, "tokens": _tokens(content or "")})
        previous = int(number), prime
    return result
