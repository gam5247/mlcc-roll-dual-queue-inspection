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
