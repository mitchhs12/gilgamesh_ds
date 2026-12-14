"""Learn sign embeddings and a linear attribution score from labelled readings."""

import numpy as np


def _neighbors(ids):
    """Unordered pairs at distance one or two. None marks a gap or unseen sign."""
    previous = earlier = None
    for current in ids:
        if current is None:
            previous = earlier = None
            continue
        if previous is not None:
            yield previous, current, 1.0
        if earlier is not None:
            yield earlier, current, 0.5
        earlier, previous = previous, current


def _unit_rows(matrix):
    lengths = np.linalg.norm(matrix, axis=1, keepdims=True)
    return matrix / np.where(lengths > 0, lengths, 1.0)


def _embeddings(lines, size):
    """Estimate positive pointwise mutual information using training runs only."""
    counts = np.zeros((size, size))
    for line in lines:
        for i, j, weight in _neighbors(line):
            counts[i, j] += weight
            counts[j, i] += weight
    totals = counts.sum(axis=1)
    i, j = counts.nonzero()
    ratios = counts[i, j] * totals.sum() / (totals[i] * totals[j])
    counts[i, j] = np.maximum(np.log(ratios), 0.0)
    # Keep the sign's own coordinate dominant, even for two signs whose
    # only neighbor is each other.
    return _unit_rows(np.eye(size) + 0.5 * _unit_rows(counts))


class ContextModel:
    """Class-balanced ridge regression on pooled signs and local interactions."""

    def __init__(self, positive, negative, *, representation="context"):
        if not positive or not negative:
            raise ValueError("Both classes need training readings")
        if representation not in {"context", "pooled", "signs"}:
            raise ValueError("Unknown representation")
        self._representation = representation
        training = [*positive, *negative]
        vocab = sorted({token for line in training for token in line if token})
        if not vocab:
            raise ValueError("No training signs")
        self._index = {token: i for i, token in enumerate(vocab)}
        lines = self._encode(training)
        self._vectors = (np.eye(len(vocab)) if representation == "signs"
                         else _embeddings(lines, len(vocab)))
        features = self._features(lines)

        # Each class receives half of the total weight. Unit ridge penalty,
        # no intercept, so a query with no known signs has zero margin.
        p, n = len(positive), len(negative)
        root_weight = np.sqrt(np.repeat([(p + n) / (2 * p), (p + n) / (2 * n)], [p, n]))
        x = features * root_weight[:, None]
        y = np.repeat([1.0, -1.0], [p, n]) * root_weight
        self._coef = np.linalg.solve(x.T.dot(x) + np.eye(x.shape[1]), x.T.dot(y))

    def _encode(self, readings):
        return [[self._index.get(token) for token in line] for line in readings]

    def _features(self, lines):
        # Contextualize each sign by its elementwise product with its neighbors.
        # Pooling both directions is equivalent to counting each pair once
        # because each feature block is independently length-normalized.
        signs = np.zeros((len(lines), len(self._index)))
        context = np.zeros_like(signs)
        for row, line in enumerate(lines):
            for i in line:
                if i is not None:
                    signs[row] += self._vectors[i]
            if self._representation == "context":
                for i, j, weight in _neighbors(line):
                    context[row] += weight * (self._vectors[i] * self._vectors[j])
        if self._representation != "context":
            return _unit_rows(signs)
        return np.hstack((_unit_rows(signs), _unit_rows(context)))

    def transform(self, queries) -> np.ndarray:
        """Encode text using this fit's vocabulary and fixed sign vectors."""
        return self._features(self._encode(queries))

    def predict(self, queries) -> np.ndarray:
        """Return one signed margin per reading. Higher favors Gilgamesh."""
        return self.transform(queries).dot(self._coef)
