"""Blind, group-held-out rediscovery of one- and two-row passages."""

import csv
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache

if __package__:
    from . import control_panel, gap_search, passage_windows, rediscovery_data as data, witnesses
else:
    import control_panel
    import gap_search
    import passage_windows
    import rediscovery_data as data
    import witnesses

FOLDS = 5


def signature(p):
    return control_panel.digest(f"rediscover-v1/{p.chapter}/{p.start}/{p.width}/{p.witness}")


def disjoint(passages):
    """Greedy interval selection independently for each tablet and gap width."""
    ends = Counter()
    for p in sorted(passages, key=lambda r: (r.width, r.chapter, r.start, signature(r))):
        key = p.width, p.chapter
        if p.start > ends[key]:
            yield p
            ends[key] = p.start + p.width + 1


def assignments(selected):
    loads = [0] * FOLDS
    groups = Counter(p.group for p in selected)
    assigned = {}
    for group in sorted(groups, key=lambda k: (-groups[k], k)):
        fold = loads.index(min(loads))
        assigned[group] = fold
        loads[fold] += groups[group]
    return assigned


@lru_cache(maxsize=8192)
def profile(p):
    return tuple(v for line in (p.lines[0], p.lines[-1])
                 for v in (sum(map(bool, line)), line.count("")))


def pools(target, epic, controls):
    """Use flanks only to select similar-sized controls. Keep target ID outside the ranker."""
    shape = profile(target)

    def distance(p):
        return sum(abs(a - b) for a, b in zip(shape, profile(p)))

    # Break ties in the previously frozen hash order.
    wrong = sorted((p for p in epic if p != target), key=distance)[:50]
    other = sorted(controls, key=distance)[:50]
    if len(wrong) != 50 or len(other) != 50:
        raise ValueError("Need at least 50 distinct decoys in each stratum")
    return sorted([target, *wrong[:49], *other], key=signature), sorted(wrong + other, key=signature)


@dataclass(frozen=True)
class Score:
    before: tuple
    after: tuple
    matched: gap_search.Match
    reverse: float
    tablet: float

    @property
    def ordered(self):
        return self.matched.score


def compare(search, left, right):
    return Score(left, right, search.match(left, right), search.match(right, left).score,
                 search.tablet_score(left, right))


def clipped(search, passage):
    """Sensitivity check at the lower limit of readable boundary evidence."""
    left = tuple(passage_windows._nearest(passage.lines[0], -1, 3))
    right = tuple(passage_windows._nearest(passage.lines[-1], 1, 3))
    return Score(left, right, search.match(left, right), 0, 0)


def winner(search, scores):
    """Review flag, with the same rule in both present and absent trials."""
    ordered = sorted(range(len(scores)), key=lambda i: -scores[i].ordered)
    first = scores[ordered[0]]
    if gap_search.reviewable(search, first.before, first.after, first.matched, scores[ordered[1]].ordered):
        return ordered[0]
    return None


def trial(ref, target, epic, controls, fold):
    gap = gap_search.Gap(target.chapter, target.start + 1, target.width)
    search = ref.masked(gap)
    present, absent = pools(target, epic, controls)
    scored = {p: compare(search, p.lines[0], p.lines[-1]) for p in set(present + absent)}
    true = scored[target]
    ranked = [scored[p] for p in present]
    best = winner(search, ranked)
    error = winner(search, [scored[p] for p in absent])

    def ranking(method):
        return gap_search.rank(getattr(true, method), [getattr(r, method) for r in ranked])

    candidate = ranking("ordered")
    location = search.placement(true.before, true.after)
    joint = bool(candidate and location and candidate <= 10 and location <= 10)
    thin = {p: clipped(search, p) for p in scored}
    reduced = thin[target]
    reduced_best = winner(search, [thin[p] for p in present])
    reduced_null = winner(search, [thin[p] for p in absent])
    reduced_rank = gap_search.rank(reduced.ordered, [thin[p].ordered for p in present])
    reduced_slot = search.placement(reduced.before, reduced.after)
    return {
        "fold": fold + 1, "tablet": target.chapter, "display_start": gap.start, "width": gap.width,
        "witness": target.witness, "group": target.group, "supported_edges": search.support(),
        "indexed_interior_rows_before_mask": sum(
            bool(ref.by_location.get((gap.tablet, i))) for i in range(gap.start, gap.start + gap.width)),
        "left": round(true.matched.left.score, 6), "right": round(true.matched.right.score, 6),
        "score": true.ordered, "tablet_rank": ranking("tablet"), "reversed_rank": ranking("reverse"),
        "candidate_rank": candidate, "position_rank": location, "joint_top10": joint,
        "flag": "none" if best is None else "true" if present[best] == target else "false",
        "flag_source": present[best].chapter if best is not None else "",
        "flag_witness": present[best].witness if best is not None else "",
        "empty_flag": error is not None, "empty_source": absent[error].chapter if error is not None else "",
        "empty_witness": absent[error].witness if error is not None else "",
        "thin_candidate_rank": reduced_rank, "thin_position_rank": reduced_slot,
        "thin_joint_top10": bool(reduced_rank and reduced_slot and reduced_rank <= 10 and reduced_slot <= 10),
        "thin_flag": "none" if reduced_best is None else "true" if present[reduced_best] == target else "false",
        "thin_empty_flag": reduced_null is not None,
    }


def run():
    passages = list(disjoint(data.positives()))
    assigned = assignments(passages)
    sources = dict(control_panel.positives())
    blocked = data.ml._read(data.PANEL, data.PANEL_HASH)["blocked"]
    corpus = witnesses.extract_readings(sources.items(), blocked_bases=blocked)
    sizes = {t: len(ch["lines"]) for t, ch in sources.items()}
    del sources
    negatives = sorted(data.controls(), key=signature)
    cases = []
    for fold in range(FOLDS):
        held = [p for p in passages if assigned[p.group] == fold]
        train = [r for r in corpus if assigned.get(r.group) != fold]
        if {r.group for r in train} & {p.group for p in held + negatives}:
            raise ValueError("Candidate manuscript group in reference")
        ref = gap_search.Reference(train, sizes)
        for width in (1, 2):
            epic = sorted((p for p in held if p.width == width), key=signature)
            others = [p for p in negatives if p.width == width]
            for target in epic:
                cases.append(trial(ref, target, epic, others, fold))
    return sorted(cases, key=lambda x: (x["width"], list(sizes).index(x["tablet"]), x["display_start"]))


def write_csv(path, cases):
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, fieldnames=list(cases[0]))
        out.writeheader()
        out.writerows(cases)
