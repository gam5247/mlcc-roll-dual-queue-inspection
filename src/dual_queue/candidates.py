"""Rank a fixed list of previously nominated locations on registered maps."""
import numpy as np


def average_precision(y, score, weight=None):
    """Non-interpolated AP with one threshold per distinct score.

    y is binary. Weights can be a single vector or one row per resampling
    draw. Returns a fraction, or NaN for a draw with no positive weight.
    """
    y = np.asarray(y)
    score = np.asarray(score)
    if y.ndim != 1 or len(y) == 0 or not np.isin(y, [0, 1]).all():
        raise ValueError("Use a nonempty binary response")
    if score.shape != y.shape or not np.isfinite(score).all():
        raise ValueError("One finite score per candidate is required")
    w = np.ones(y.shape) if weight is None else np.asarray(weight, dtype=float)
    if w.ndim not in (1,2) or w.shape[-1] != len(y) or (w < 0).any() or not np.isfinite(w).all():
        raise ValueError("Supply finite, nonnegative weights per candidate")
    rank = np.argsort(score, kind="stable")[::-1]
    x = score[rank]
    ends = np.r_[np.flatnonzero(x[1:] != x[:-1]), len(x)-1]
    p = w[..., rank]
    hits = np.cumsum(p*y[rank],axis=-1)[..., ends]
    totals = np.cumsum(p,axis=-1)[..., ends]
    precision = np.divide(hits,totals,out=np.zeros_like(hits),where=totals>0)
    value = (precision*np.diff(hits,axis=-1,prepend=0)).sum(axis=-1)
    denom = hits[..., -1]
    return np.divide(value,denom,out=np.full_like(value,np.nan),where=denom>0)


def r_precision(y, score):
    """Precision with as many reviews as positives. Split a tie uniformly."""
    y = np.asarray(y)
    score = np.asarray(score)
    if y.ndim != 1 or y.shape != score.shape or not np.isin(y,[0,1]).all() or not np.isfinite(score).all():
        raise ValueError("Use binary responses paired with finite scores")
    n = int(y.sum())
    if not n:
        return np.nan
    cut = np.sort(score)[-n]
    above = score > cut
    return (y[above].sum()+(n-above.sum())*y[score==cut].mean())/n


def paired_ap_draws(y, scores, block, block_weights, *, seed=20261213,
                    draws=10_000, batch_size=128):
    """Paired, stratified bootstrap of the AP difference in percentage points.

    scores: (fits, 2, sites), first cross-column then column-matched.
    block: per-site indices into the full sampled frame, which includes
    blocks with no eligible site. Each distinct inverse inclusion weight in
    this study represents one stratum. Positive-free draws return NaN.
    """
    y, scores, block = np.asarray(y), np.asarray(scores), np.asarray(block)
    weight = np.asarray(block_weights, dtype=float)
    if (y.ndim != 1 or y.size == 0 or scores.ndim != 3 or not len(scores)
            or scores.shape[1:] != (2, len(y)) or block.shape != y.shape):
        raise ValueError("Expected paired fits and one block index per site")
    if (weight.ndim != 1 or not np.isfinite(weight).all() or (weight <= 0).any()
            or block.dtype.kind not in "iu" or (block < 0).any() or (block >= len(weight)).any()):
        raise ValueError("Check the sampled block frame and inclusion weights")
    if draws < 1 or batch_size < 1:
        raise ValueError("draws and batch_size must be positive")
    rng = np.random.default_rng(seed)
    freq = np.zeros((draws, len(weight)), dtype=np.int32)
    for value in np.unique(weight):
        ids = np.flatnonzero(weight == value)
        prob = np.full(len(ids), 1 / len(ids))
        freq[:, ids] = rng.multinomial(len(ids), prob, draws)
    change = np.empty(draws)
    for first in range(0, draws, batch_size):
        sl = slice(first, first + batch_size)
        sampled = freq[sl, :][:, block] * weight[block]
        pairs = [average_precision(y, matched, sampled) - average_precision(y, cross, sampled)
                 for cross, matched in scores]
        change[sl] = 100 * np.mean(pairs, axis=0)
    return change
