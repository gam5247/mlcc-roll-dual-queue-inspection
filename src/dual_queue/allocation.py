"""Extract peaks, suppress nearby marks and match reviewed sites.

The archived allocation experiment also combines calibrated scores and
merges ranked queues. Each step chooses the nonempty queue with the smallest
(accepted count + 1) / weight, breaking ties by queue index. Zero-weight
queues contribute no marks. The radius applies across queues within a block.

Fixed cuts admit peaks strictly above each queue's calibration threshold.
Exact budgets use the uncut lists until floor(budget * evaluation area)
marks have been accepted or the lists are exhausted.
"""
from __future__ import annotations

from collections import defaultdict
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

import numpy as np
from scipy import ndimage as ndi

from .pixel_residual import TailCalibration

PEAK_SIZE = 9
MATCH_RADIUS = 8.0


def tail_sum(D: np.ndarray, I: np.ndarray, C_I: TailCalibration) -> np.ndarray:
    """Add the calibrated upper-tail score of I to D for the archived allocation experiment."""
    return (np.asarray(D, np.float64) + C_I.t1(I)).astype(np.float32)


def local_maxima(score: np.ndarray, mask: Optional[np.ndarray] = None, size: int = PEAK_SIZE,
                 floor: float = -np.inf) -> np.ndarray:
    """9 x 9 local maxima on the mask; one first row-major pixel per 8-connected plateau.

    Returns an array of rows (value, y, x) sorted by descending value, then row, then column.
    """
    img = np.asarray(score, np.float64)
    if mask is not None:
        img = np.where(mask, img, -np.inf)
    high = ndi.maximum_filter(img, size=size, mode="constant", cval=-np.inf)
    peak = (img == high) & (img > floor) & np.isfinite(img)
    labels, n = ndi.label(peak, structure=np.ones((3, 3), dtype=np.uint8))
    if n == 0:
        return np.empty((0, 3), np.float64)
    lin = np.flatnonzero(peak)
    first = np.full(n + 1, peak.size, dtype=np.int64)
    np.minimum.at(first, labels.ravel()[lin], lin)
    y, x = np.unravel_index(first[1:], peak.shape)
    v = img[y, x]
    rows = np.column_stack((v, y, x)).astype(np.float64)
    return rows[np.lexsort((x, y, -v))]


def peak_table(score_maps: Mapping[int, np.ndarray], mask: Optional[np.ndarray] = None,
               size: int = PEAK_SIZE) -> np.ndarray:
    """Descending peak list over many blocks: rows (value, block, y, x) ordered by -value, block, y, x."""
    chunks = []
    for b, m in score_maps.items():
        p = local_maxima(m, mask, size)
        if len(p):
            chunks.append(np.column_stack((p[:, 0], np.full(len(p), b, np.float64), p[:, 1:])))
    if not chunks:
        return np.empty((0, 4), np.float64)
    rows = np.concatenate(chunks, 0)
    return rows[np.lexsort((rows[:, 3], rows[:, 2], rows[:, 1], -rows[:, 0]))]


def fixed_cut_threshold(cal_peaks: np.ndarray, weight: float, budget: float, s_cal_mp: float) -> Optional[float]:
    """theta_j at zero-based index floor(w_j B S_cal) of the descending calibration peak list.

    Returns None for an empty queue (w_j = 0) and -inf when the list is shorter than the index.
    """
    if weight <= 0:
        return None
    k = int(np.floor(weight * budget * s_cal_mp))
    vals = np.asarray(cal_peaks)[:, 0] if np.ndim(cal_peaks) == 2 else np.asarray(cal_peaks)
    return float(vals[k]) if k < len(vals) else -np.inf


def submit(peaks: np.ndarray, theta: Optional[float]) -> np.ndarray:
    """P(M_j, theta_j): evaluation peaks strictly above theta_j; empty when theta_j is None (w_j = 0)."""
    if theta is None:
        return peaks[:0]
    return peaks[peaks[:, 0] > theta]


def merge_queues(lists: Sequence[np.ndarray], weights: Sequence[float], radius: float = 0.0,
                 max_marks: Optional[int] = None) -> Tuple[np.ndarray, List[int], int]:
    """Merge descending peak lists in global quota order.

    lists: descending peak tables (value, block, y, x), one per queue. radius 0 rejects a candidate only at an
    already listed (block, row, column); radius > 0 rejects a candidate within that Euclidean distance of any
    listed mark in the same block, from either queue. Returns (marks, accepted per queue, rejected count).
    """
    idx = [0] * len(lists)
    used = [0] * len(lists)
    r2 = float(radius) ** 2
    exact = set()
    by_block: Dict[int, List[Tuple[float, float]]] = defaultdict(list)
    rows: List[np.ndarray] = []
    rejected = 0
    while max_marks is None or len(rows) < max_marks:
        avail = [j for j, v in enumerate(lists) if weights[j] > 0 and idx[j] < len(v)]
        if not avail:
            break
        j = min(avail, key=lambda q: ((used[q] + 1) / weights[q], q))
        row = lists[j][idx[j]]
        idx[j] += 1
        blk, y, x = int(row[1]), float(row[2]), float(row[3])
        if radius <= 0:
            key = (blk, y, x)
            if key in exact:
                rejected += 1
                continue
            exact.add(key)
        else:
            if any((y - py) ** 2 + (x - px) ** 2 <= r2 for py, px in by_block[blk]):
                rejected += 1
                continue
            by_block[blk].append((y, x))
        used[j] += 1
        rows.append(row)
    marks = np.array(rows, np.float64).reshape(-1, 4)
    return marks, used, rejected


def fixed_cut_queue(eval_peaks: Sequence[np.ndarray], cal_peaks: Sequence[np.ndarray], weights: Sequence[float],
                    budget: float, s_cal_mp: float, radius: float = 0.0) -> Tuple[np.ndarray, List[Optional[float]]]:
    """Return the merged list and the thresholds estimated from each queue of calibration peaks."""
    thetas = [fixed_cut_threshold(c, w, budget, s_cal_mp) for c, w in zip(cal_peaks, weights)]
    lists = [submit(p, t) for p, t in zip(eval_peaks, thetas)]
    marks, _, _ = merge_queues(lists, weights, radius)
    return marks, thetas


def exact_budget_queue(eval_peaks: Sequence[np.ndarray], weights: Sequence[float], budget: float,
                       s_eval_mp: float, radius: float = 0.0) -> np.ndarray:
    """Exact-budget mode: the same merge on the uncut lists until K = floor(B S_eval) marks are listed."""
    K = int(np.floor(budget * s_eval_mp))
    marks, _, _ = merge_queues(list(eval_peaks), weights, radius, max_marks=K)
    return marks


def match_sites(marks: np.ndarray, sites: Sequence[Tuple[int, float, float]],
                radius: float = MATCH_RADIUS) -> np.ndarray:
    """Greedy matching: marks in descending rank each claim the nearest unclaimed site within 8 px.

    marks: review list rows (value, block, y, x) in list order. sites: (block, y, x). Returns hit flags.
    """
    hit = np.zeros(len(sites), bool)
    by_block: Dict[int, List[int]] = defaultdict(list)
    for k, (b, _, _) in enumerate(sites):
        by_block[int(b)].append(k)
    r2 = float(radius) ** 2
    for row in marks:
        b, y, x = int(row[1]), float(row[2]), float(row[3])
        best, bd = -1, np.inf
        for k in by_block.get(b, ()):
            if hit[k]:
                continue
            d = (sites[k][1] - y) ** 2 + (sites[k][2] - x) ** 2
            if d <= r2 and d < bd:
                best, bd = k, d
        if best >= 0:
            hit[best] = True
    return hit
