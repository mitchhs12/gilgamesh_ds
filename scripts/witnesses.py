"""Read conservative runs of manuscript transliterations from the saved eBL displays."""

import re
from dataclasses import dataclass

if __package__:
    from . import assemble
else:
    import assemble


@dataclass(frozen=True)
class Reading:
    tablet: str
    line: int  # One-based display position, not the printed line number.
    witness: str
    group: str
    tokens: tuple[str, ...]  # An empty string breaks adjacency.


def _plain(part: dict) -> bool:
    return (part.get("enclosureType") == [] and part.get("erasure") == "NONE"
            and not any(part.get(k) for k in ("flags", "modifiers", "sign", "surrogate")))


def _reading(part: dict) -> str:
    if part["type"] not in ("Reading", "Logogram") or not _plain(part):
        return ""
    # Even an unenclosed reading can have a break inside its name (t[i → ti).
    names = part.get("nameParts", [])
    if len(names) != 1 or names[0]["type"] != "ValueToken" or not _plain(names[0]):
        return ""
    value = part.get("cleanValue", "")
    if value != part.get("value") or not value.isalnum() or value.lower() == "x":
        return ""
    return value


def _tokens(content: list[dict]) -> tuple[str, ...]:
    result = []
    for word in content:
        # A word can start in a lacuna and end with intact readings. Inspect
        # individual parts, treating all non-words and unsupported parts as gaps.
        eligible = word["type"] == "Word" and word.get("erasure", "NONE") == "NONE"
        parts = word.get("parts") if eligible else None
        for part in parts or [None]:
            if part and part["type"] == "Joiner" and part["value"] == "-" and _plain(part):
                continue
            token = _reading(part) if part else ""
            if token or (result and result[-1]):
                result.append(token)
    if result and not result[-1]:
        result.pop()
    return tuple(result)


def _identity(manuscript: dict) -> tuple[str, str]:
    number = manuscript.get("museumNumber") or {}
    if number.get("prefix") and number.get("number"):
        base = f"{number['prefix']}.{number['number']}"
        suffix = number.get("suffix")
        return (f"{base}.{suffix}" if suffix else base), base
    accession = (manuscript.get("accession") or "").strip()
    if not accession:
        raise ValueError("Manuscript lacks a museum number or accession")
    return accession, accession


def load_readings() -> list[Reading]:
    return extract_readings((tablet, assemble.load_chapter("Standard Babylonian", tablet))
                            for tablet in assemble.SB_TABLETS)


def extract_readings(chapters, *, blocked_bases=frozenset()) -> list[Reading]:
    """Keep unambiguous library readings, grouping possible joins before filtering."""
    parents = {}
    aliases = {}
    blocked = set()
    rows = []

    def representative(witness):
        while parents[witness] != witness:
            witness = parents[witness]
        return witness

    for tablet, chapter in chapters:
        if not chapter:
            raise ValueError(f"Missing Standard Babylonian tablet {tablet}")
        local = {}
        for manuscript in chapter["manuscripts"]:
            mid = manuscript.get("id")
            if mid is None or mid in local:
                raise ValueError(f"Missing or duplicate manuscript ID on tablet {tablet}")
            witness, base = _identity(manuscript)
            local[mid] = witness, manuscript["type"]
            parents.setdefault(witness, witness)
            if base in blocked_bases:
                blocked.add(witness)

            # Hold possible joins together. A shared number or a tablet-local
            # siglum stem alone cannot establish a physical join.
            # Erra uses superscript letters and Roman numerals before its suffix.
            stem = re.sub(r"[a-zA-Z]+$", "", manuscript.get("siglumDisambiguator") or "")
            if not stem:
                raise ValueError(f"Invalid siglum for {witness} on tablet {tablet}")
            siglum = (tablet, manuscript["provenance"], manuscript["period"],
                      manuscript["type"], stem)
            for key in ((base,), siglum):
                other = aliases.setdefault(key, witness)
                left, right = representative(witness), representative(other)
                parents[max(left, right)] = min(left, right)

        for line, display in enumerate(chapter["lines"], 1):
            readings = {}
            for variant in display["variants"]:
                for entry in variant["manuscripts"]:
                    mid = entry.get("manuscriptId")
                    if mid not in local:
                        raise ValueError(f"Unknown manuscript {mid} on tablet {tablet}")
                    witness, kind = local[mid]
                    # K.7224's tablet IV placement is explicitly provisional.
                    # Suppress every copy of a repeated witness at this position.
                    if witness in readings or kind != "Library" or witness == "K.7224":
                        readings[witness] = ()
                    else:
                        readings[witness] = _tokens(entry["line"]["content"])
            rows.extend((tablet, line, witness, tokens)
                        for witness, tokens in readings.items() if tokens)

    # Later tablets can connect groups from earlier ones.
    excluded = {representative(w) for w in blocked}
    return [Reading(t, i, w, representative(w), tokens) for t, i, w, tokens in rows
            if representative(w) not in excluded]
