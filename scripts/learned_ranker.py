"""Small text-only models for the cross-work Gilgamesh experiment. NumPy is sufficient."""

from collections import Counter, defaultdict
from itertools import groupby

import numpy as np

if __package__:
    from . import benchmark
    from .context_model import ContextModel
else:
    import benchmark
    from context_model import ContextModel


FEATURES = ("overlap", "bm25", "character", "context")
METHODS = dict(benchmark.METHODS, character="Character", context="Context", ranker="Learned ranker")


def substrings(tokens):
    """Individual readings are separated by |. No substring spans a break."""
    for readable, run in groupby(tokens, key=bool):
        if readable:
            word = "|" + "|".join(run) + "|"
            for n in range(2, 6):
                for i in range(len(word) - n + 1):
                    yield word[i:i + n]


class CharacterModel:
    """L2 regularized, class-balanced logistic regression on sparse character counts."""

    def __init__(self, positive, negative):
        if not positive or not negative:
            raise ValueError("Need training readings from each class")
        train = [*positive, *negative]
        df = Counter(g for line in train for g in set(substrings(line)))
        self.vocab = {g: j for j, g in enumerate(sorted(g for g in df if df[g] >= 2))}
        rows, cols, values = self._matrix(train)
        p, n = len(positive), len(negative)
        weights = np.repeat([0.5 / p, 0.5 / n], [p, n])
        targets = np.repeat([1.0, 0.0], [p, n])

        # Accelerated gradient. Unit-norm examples bound the logistic Hessian by 1/4.
        ridge = 1 / len(train)
        coef = point = np.zeros(len(self.vocab))
        for step in range(1, 101):
            margin = np.bincount(rows, values * point[cols], minlength=len(train))
            grad = weights * (1 / (1 + np.exp(-margin)) - targets)
            update = np.bincount(cols, values * grad[rows], minlength=len(point))
            nxt = point - (update + ridge * point) / (0.25 + ridge)
            point = nxt + (step - 1) / (step + 2) * (nxt - coef)
            coef = nxt
        self.coef = coef

    def _matrix(self, sequences):
        rows, cols, values = [], [], []
        for i, tokens in enumerate(sequences):
            counts = Counter(self.vocab[g] for g in substrings(tokens) if g in self.vocab)
            norm = sum(v * v for v in counts.values()) ** 0.5
            for j, v in counts.items():
                rows.append(i)
                cols.append(j)
                values.append(v / norm)
        return np.array(rows, int), np.array(cols, int), np.array(values, float)

    def predict(self, queries):
        rows, cols, values = self._matrix(queries)
        return np.bincount(rows, values * self.coef[cols], minlength=len(queries))


def location(r):
    return r.tablet, r.line


def size(r):
    return sum(map(bool, r.tokens))


def representatives(rows):
    """Limit large editions to one training example per position and token sequence."""
    seen, texts = set(), set()
    for row in sorted(rows, key=lambda r: (-size(r), location(r), r.witness)):
        if size(row) >= benchmark.MIN_TOKENS and location(row) not in seen and row.tokens not in texts:
            yield row
            seen.add(location(row))
            texts.add(row.tokens)


class BaseModels:
    def __init__(self, refs, negatives):
        self.index = benchmark.Index(refs, held_out="")
        positive = [r.tokens for r in representatives(refs)]
        negative = [r.tokens for r in negatives]
        self.character = CharacterModel(positive, negative)
        self.context = ContextModel(positive, negative)

    def predict(self, queries):
        retrieval = []
        for tokens in queries:
            scores = self.index.search(tokens)
            retrieval.append([round(max(scores[m].values(), default=0), 12)
                              for m in benchmark.METHODS])
        return np.column_stack([retrieval, self.character.predict(queries), self.context.predict(queries)])


def folds(refs, negatives):
    """Cross-fit by manuscript group and negative work, with no validation position indexed."""
    works = sorted({r.tablet for r in negatives})
    if len({(r.tablet, r.group) for r in negatives}) != len({r.group for r in negatives}):
        raise ValueError("A negative manuscript group occurs in multiple training works")
    counts = Counter(r.group for r in representatives(refs))
    if len(works) < 2 or len(counts) < len(works):
        raise ValueError("Need multiple control works and enough positive groups for cross-fitting")
    loads = {w: 0 for w in works}
    split = {}
    for group in sorted(counts, key=lambda g: (-counts[g], g)):
        work = min(works, key=loads.get)
        split[group] = work
        loads[work] += counts[group]

    for work in works:
        valid_pos = [r for r in representatives(refs) if split[r.group] == work]
        valid_neg = [r for r in negatives if r.tablet == work]
        positions = {location(r) for r in valid_pos}
        texts = {r.tokens for r in valid_pos + valid_neg}
        train_pos = [r for r in refs if split.get(r.group) != work
                     and location(r) not in positions and r.tokens not in texts]
        train_neg = [r for r in negatives if r.tablet != work and r.tokens not in texts]
        yield train_pos, train_neg, valid_pos, valid_neg


def matched_differences(x, pos, neg):
    """Use all exact length/gap matches within a fold, giving each control equal weight."""
    buckets = defaultdict(list)
    for i, row in enumerate(pos):
        buckets[size(row), row.tokens.count("")].append(i)
    differences, weights = [], []
    for j, row in enumerate(neg, len(pos)):
        options = buckets[size(row), row.tokens.count("")]
        for i in options:
            differences.append(x[i] - x[j])
            weights.append(1 / len(options))
    if not weights:
        raise ValueError("No matched training comparisons")
    return np.array(differences), np.array(weights) / sum(weights)


def fit_pairwise(differences, weights, ridge=0.1):
    """Newton iterations on the negative log likelihood of positive beating control."""
    coef = np.zeros(differences.shape[1])
    for _ in range(30):
        prob = 1 / (1 + np.exp(np.clip(differences.dot(coef), -60, 60)))
        grad = ridge * coef - differences.T.dot(weights * prob)
        curvature = weights * prob * (1 - prob)
        hessian = differences.T.dot(differences * curvature[:, None])
        delta = np.linalg.solve(hessian + ridge * np.eye(len(coef)), grad)
        coef -= delta
        if np.linalg.norm(delta) < 1e-9:
            break
    return coef


class LearnedRanker:
    """Fit on references and training works only. Prediction takes token sequences alone."""

    def __init__(self, refs, negatives):
        if {r.group for r in refs}.intersection(r.group for r in negatives):
            raise ValueError("A manuscript group crosses training classes")
        oof = []
        self.folds = []
        for train_pos, train_neg, pos, neg in folds(refs, negatives):
            model = BaseModels(train_pos, train_neg)
            features = model.predict([r.tokens for r in pos + neg])
            oof.append((features, pos, neg))
            self.folds.append((neg[0].tablet, len(train_pos), len(train_neg), len(pos), len(neg)))
        training = np.vstack([x for x, _, _ in oof])
        self.center = training.mean(axis=0)
        scale = training.std(axis=0)
        self.scale = np.where(scale > 1e-10, scale, 1.0)
        blocks = [matched_differences(x / self.scale, pos, neg) for x, pos, neg in oof]
        differences, weights = zip(*blocks)
        self.coef = fit_pairwise(np.vstack(differences), np.concatenate(weights) / len(blocks))
        self.model = BaseModels(refs, negatives)

    def predict(self, queries):
        if not queries:
            return []
        base = self.model.predict(queries)
        combined = ((base - self.center) / self.scale).dot(self.coef)
        return [dict(zip(METHODS, (round(float(v), 12) for v in row)))
                for row in np.column_stack([base, combined])]
