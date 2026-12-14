"""Find competing normalized-sign windows in non-Gilgamesh eBL editions.

Ordinals count exported rows, including blank rows. They do not prove physical
continuity. The normalized export can include restorations and damaged readings.
"""

from collections import Counter, defaultdict
import json
from math import sqrt
from pathlib import Path

if __package__:
    from . import gap_search, witnesses
else:
    import gap_search
    import witnesses


def _stem(fid):
    return ".".join(fid.split(".")[:2])


def _pairs(tokens):
    return {(a, b) for a, b in zip(tokens, tokens[1:]) if a and b}


class Competitors:
    """Bigram-prefiltered search across separate chapter and witness streams."""

    def __init__(self, chapter_file: Path):
        self.stats = Counter()
        self.postings = defaultdict(set)
        self.rows = []
        for chapter in json.loads(Path(chapter_file).read_bytes()):
            text = chapter["textId"]
            work = f"{text['genre']}/{int(text['category'])}/{int(text['index'])}"
            if work == "L/1/4":
                continue
            name = f"{chapter['stage']} {chapter['name']}".strip()
            self.stats["chapters"] += 1
            for ms, signs in zip(chapter["manuscripts"], chapter["signs"], strict=True):
                if not signs:
                    self.stats["no_signs"] += 1
                    continue
                try:
                    fid, _ = witnesses._identity(ms)
                except ValueError:
                    # Without an ID we cannot exclude the query's own witness.
                    self.stats["no_id"] += 1
                    continue
                lines = signs.split("\n")
                end = len(lines) - ms["colophon"]["numberOfLines"] - ms["unplacedLines"]["numberOfLines"]
                if end <= 0:
                    self.stats["no_text"] += 1
                    continue
                self.stats["streams"] += 1
                stream = (work, name, fid, len(self.rows))
                for line in lines[:end]:
                    tokens = tuple("" if x == "X" else x for x in line.split())
                    for pair in _pairs(tokens):
                        self.postings[pair].add(len(self.rows))
                    self.rows.append((stream, tokens))
        self.stats["rows"] = len(self.rows)

    def _hits(self, tokens):
        result = set()
        for pair in _pairs(tokens):
            result.update(self.postings.get(pair, ()))
        return result

    def compare(self, before: tuple[str, ...], after: tuple[str, ...],
                width: int, exclude_id: str) -> dict:
        """Best two-sided bigram match in another witness, excluding suffix siblings."""
        if width < 1:
            raise ValueError("Expected at least one interior row")
        step = width + 1
        excluded = _stem(exclude_id)
        left, right = self._hits(before), self._hits(after)
        q1, q2 = gap_search.features(before), gap_search.features(after)
        best = None
        for first in left:
            last = first + step
            if last not in right:
                continue
            stream, a = self.rows[first]
            other, b = self.rows[last]
            work, chapter, fid, start = stream
            if stream != other or _stem(fid) == excluded:
                continue
            x = gap_search.dice(q1, gap_search.features(a))
            y = gap_search.dice(q2, gap_search.features(b))
            key = (-round(sqrt(x * y), 12), work, chapter, fid, first - start + 1)
            if best is None or key < best:
                best = key
        if best is None:
            return dict(score=0.0, work="", chapter="", witness="", first=0, last=0)
        cost, work, chapter, fid, ordinal = best
        return dict(score=-cost, work=work, chapter=chapter, witness=fid,
                    first=ordinal, last=ordinal + step)
