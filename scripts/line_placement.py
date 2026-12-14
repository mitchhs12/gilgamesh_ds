"""Infer an edition display row from a reading and its ordered neighbors."""

from collections import Counter

if __package__:
    from .benchmark import Index
else:
    from benchmark import Index


def _rank(scores, target):
    """Count tied positions at their last rank, as in the single-line pilot."""
    value = round(scores.get(target, 0), 12)
    if value <= 0:
        return None
    return sum(round(score, 12) >= value for score in scores.values())


class Placement:
    """Index only the reference readings supplied by the caller for this fold."""

    def __init__(self, refs, tablet_sizes):
        self.sizes = dict(tablet_sizes)
        self.locations = [(r.tablet, r.line) for r in refs]
        if any(not 1 <= line <= self.sizes.get(t, 0) for t, line in self.locations):
            raise ValueError("Reference outside its tablet's display rows")
        self.index = Index(refs, held_out="")

    def _scores(self, tokens):
        """Give each query line unit peak weight before shifting or clipping."""
        best = Counter()
        for doc, score in self.index.search(tokens)["bm25"].items():
            key = self.locations[doc]
            best[key] = max(best[key], score)
        peak = max(best.values(), default=0)
        if not peak:
            return Counter()
        return Counter({k: v / peak for k, v in best.items()})

    def probe(self, center, sides, target):
        if not set(sides) <= {-1, 1}:
            raise ValueError("Flank offsets must be -1 or +1")
        middle = self._scores(center)
        flanks, reversed_flanks = Counter(), Counter()
        for offset, tokens in sides.items():
            for (tablet, row), score in self._scores(tokens).items():
                # A flank can point to a center with no surviving reference.
                # Reverse only the offset, preserving every token and bigram.
                for dest, candidate in ((flanks, row - offset), (reversed_flanks, row + offset)):
                    if 1 <= candidate <= self.sizes[tablet]:
                        dest[tablet, candidate] += score

        ordered = middle + flanks
        reversed_order = middle + reversed_flanks
        count = 1 + len(sides)
        # The editorial target enters only after all candidates are scored.
        # Pass None for a control line with no Gilgamesh target.
        tablet, line = target if target is not None else (None, 0)
        return {
            "center_rank": _rank(middle, target),
            "flanks_rank": _rank(flanks, target),
            "ordered_rank": _rank(ordered, target),
            "reversed_rank": _rank(reversed_order, target),
            "ordered_score": round(max(ordered.values(), default=0.0) / count, 12),
            "reversed_score": round(max(reversed_order.values(), default=0.0) / count, 12),
            "supported": any((tablet, line + offset) in self.index.locations for offset in sides),
            "indexed": target in self.index.locations,
        }
