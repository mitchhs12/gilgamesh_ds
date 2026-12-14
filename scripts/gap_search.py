"""Score an explicit gap by its boundaries. The missing text never enters the query."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from math import sqrt


@dataclass(frozen=True)
class Gap:
    tablet: str
    start: int  # First masked display position, one based
    width: int

    def __post_init__(self):
        if self.start < 1 or self.width < 1:
            raise ValueError("Invalid first position or width")

    def boundary(self, after):
        return self.tablet, self.start + self.width if after else self.start - 1

    def hides(self, location):
        tablet, line = location
        return tablet == self.tablet and self.start <= line < self.start + self.width


@lru_cache(maxsize=32768)
def features(tokens):
    """Weighted distinct n-grams. An empty unit breaks adjacency."""
    grams = set()
    tail = ()
    for token in tokens:
        if not token:
            tail = ()
            continue
        tail = (*tail[-2:], token)
        for length in range(1, len(tail) + 1):
            grams.add(tail[-length:])
    return frozenset(grams), sum(map(len, grams))


def dice(a, b):
    if not a[1] or not b[1]:
        return 0.0
    overlap = sum(map(len, a[0] & b[0]))
    return 2 * overlap / (a[1] + b[1])


@dataclass(frozen=True)
class Anchor:
    score: float = 0.0
    witness: str = ""
    tokens: tuple = ()
    bigram: bool = False


@dataclass(frozen=True)
class Match:
    left: Anchor
    right: Anchor

    @property
    def score(self):
        return round(sqrt(self.left.score * self.right.score), 12)

    @property
    def anchored(self):
        return self.left.bigram and self.right.bigram


def rank(score, scores):
    """Worst rank among positive ties. Abstention counts as a miss."""
    return sum(s >= score for s in scores) if score > 0 else None


class Reference:
    """Per-reading features without fitted statistics. All lookups enforce the query mask."""

    def __init__(self, rows, sizes):
        self.sizes = sizes
        self.by_location = defaultdict(list)
        self.postings = defaultdict(set)
        self.tablets = defaultdict(Counter)
        for r in rows:
            location = r.tablet, r.line
            if not 1 <= r.line <= sizes[r.tablet]:
                raise ValueError("Reading outside chapter")
            grams = features(r.tokens)
            if not grams[1]:
                continue
            self.by_location[location].append((r, grams))
            self.tablets[r.tablet].update(grams[0])
            for g in grams[0]:
                if len(g) == 1:
                    self.postings[g].add(location)

    def masked(self, gap):
        return Search(self, gap)


class Search:
    def __init__(self, reference, gap):
        if gap.start + gap.width - 1 > reference.sizes[gap.tablet]:
            raise ValueError("Gap extends beyond chapter")
        self.reference, self.gap = reference, gap
        # Only the whole-tablet comparator needs frequency subtraction. Features
        # with no witness outside the interval have zero support.
        self.removed = Counter()
        for line in range(gap.start, gap.start + gap.width):
            for _, grams in reference.by_location.get((gap.tablet, line), ()):
                self.removed.update(grams[0])

    def available(self, location):
        if self.gap.hides(location):
            return ()
        return self.reference.by_location.get(location, ())

    def support(self):
        return sum(bool(self.available(self.gap.boundary(s))) for s in (False, True))

    def _best(self, location, query):
        best = Anchor()
        for row, reference in self.available(location):
            score = dice(query, reference)
            if score <= 0 or score < best.score:
                continue
            paired = any(len(g) == 2 for g in query[0] & reference[0])
            if (score > best.score or paired > best.bigram
                    or (paired == best.bigram and row.witness < best.witness)):
                best = Anchor(score, row.witness, row.tokens, paired)
        return best

    def match(self, before, after):
        return Match(self._best(self.gap.boundary(False), features(before)),
                     self._best(self.gap.boundary(True), features(after)))

    def tablet_score(self, before, after):
        query = features(before)[0] | features(after)[0]
        counts = self.reference.tablets[self.gap.tablet]
        shared = sum(len(g) for g in query if counts[g] > self.removed[g])
        return round(shared / sum(map(len, query)), 12) if query else 0.0

    def _possible(self, query, offset):
        """Candidate starts reachable from an overlapping token at this offset."""
        slots = set()
        for gram in query[0]:
            if len(gram) == 1:
                for tablet, line in self.reference.postings.get(gram, ()):
                    start = line - offset
                    if (1 < start <= self.reference.sizes[tablet] - self.gap.width
                            and not self.gap.hides((tablet, line))):
                        slots.add((tablet, start))
        return slots

    def locations(self, before, after):
        """Scan all tablets, omitting zero scores only. No preference for marked gaps."""
        left, right = features(before), features(after)
        width = self.gap.width
        possible = self._possible(left, -1) & self._possible(right, width)
        scores = {}
        for tablet, start in possible:
            a = self._best((tablet, start - 1), left)
            b = self._best((tablet, start + width), right)
            score = Match(a, b).score
            if score:
                scores[tablet, start] = score
        return scores

    def placement(self, before, after):
        scores = self.locations(before, after)
        target = self.gap.tablet, self.gap.start
        return rank(scores.get(target, 0.0), scores.values())


def reviewable(search, before, after, match, best_other):
    """An automatic screen for closer reading, never a manuscript identification."""
    return (match.anchored and match.score > best_other
            and search.placement(before, after) == 1)
