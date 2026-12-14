"""Group-aware supervised contrastive training on the prior pooled sign representation."""

import numpy as np

if __package__:
    from .context_model import _unit_rows
else:
    from context_model import _unit_rows

SEEDS = (17, 43, 97)
STEPS = 96
BATCH = 64
DIMENSION = 32
TEMPERATURE = 0.2


def objective(inputs, weights, labels, groups):
    """Mean negative log softmax over cross-group same-class partners, and its gradient."""
    projected = inputs.dot(weights)
    lengths = np.maximum(np.linalg.norm(projected, axis=1, keepdims=True), 1e-12)
    z = projected / lengths
    valid = groups[:, None] != groups[None, :]
    positive = valid & (labels[:, None] == labels[None, :])
    if not positive.any(axis=1).all():
        raise ValueError("Each anchor needs a positive from a different group")

    logits = z.dot(z.T) / TEMPERATURE
    # The cosine bounds make exp(logits) safe without a max-logit subtraction.
    denominator = (np.exp(logits) * valid).sum(axis=1, keepdims=True)
    targets = positive / positive.sum(axis=1, keepdims=True)
    loss = (np.log(denominator) - (targets * logits).sum(axis=1, keepdims=True)).mean()
    dlogits = (np.exp(logits) * valid / denominator - targets) / len(z)
    # Each row is both an anchor and a potential partner of other anchors.
    grad = (dlogits + dlogits.T).dot(z) / TEMPERATURE
    grad = (grad - z * (z * grad).sum(axis=1, keepdims=True)) / lengths
    return float(loss), inputs.T.dot(grad)


def _batch(rng, classes, groups):
    parts = []
    for indices in classes:
        chosen = rng.choice(indices, size=BATCH // 2, replace=len(indices) < BATCH // 2)
        if np.all(groups[chosen] == groups[chosen[0]]):
            chosen[-1] = rng.choice(indices[groups[indices] != groups[chosen[0]]])
        parts.append(chosen)
    return np.concatenate(parts)


def _centroid_direction(x, w, labels):
    encoded = _unit_rows(x.dot(w))
    centers = _unit_rows(np.stack([encoded[labels].mean(axis=0), encoded[~labels].mean(axis=0)]))
    return centers[0] - centers[1]


class Projector:
    """A fixed-seed ensemble. The same initial weights give the no-training comparison."""

    def __init__(self, vectors, labels, groups, *, seeds=SEEDS, steps=STEPS):
        labels, groups = np.asarray(labels, bool), np.asarray(groups)
        classes = (np.flatnonzero(labels), np.flatnonzero(~labels))
        if any(len(set(groups[idx])) < 2 for idx in classes):
            raise ValueError("Both classes require multiple manuscript groups")
        if set(groups[labels]) & set(groups[~labels]):
            raise ValueError("A group crosses classes")
        self.initial, self.trained = [], []
        for seed in seeds:
            rng = np.random.default_rng(seed)
            w = rng.normal(0, DIMENSION ** -0.5, (vectors.shape[1], DIMENSION))
            self.initial.append((w.copy(), _centroid_direction(vectors, w, labels)))
            first, second = np.zeros_like(w), np.zeros_like(w)
            for step in range(1, steps + 1):
                idx = _batch(rng, classes, groups)
                _, grad = objective(vectors[idx], w, labels[idx], groups[idx])
                first = 0.9 * first + 0.1 * grad
                second = 0.999 * second + 0.001 * grad ** 2
                m = first / (1 - 0.9 ** step)
                v = second / (1 - 0.999 ** step)
                w -= 0.002 * m / (np.sqrt(v) + 1e-8)
            self.trained.append((w, _centroid_direction(vectors, w, labels)))

    def predict(self, vectors):
        """Return untrained and trained cosine-margin scores. No batch normalization."""
        def margins(models):
            return np.mean([_unit_rows(vectors.dot(w)).dot(direction) for w, direction in models], axis=0)

        return margins(self.initial), margins(self.trained)
