"""Detector-map subtraction, self-overlap qualification and signal probes.

Eq. (4) divides the pooled one-to-one matches within 6 px by the total number
of first-pass marks. Eq. (5) subtracts the substitute-block rate from the
original-block rate. A one-step rotation within each strip and column group
selects the substitute. Disjoint banks use opposite physical row parities
across passes and exclude all sampled surfaces.

The P1 probe adds a scaled spot profile at contrasts 0, 1/4, 1/2 and 1
(Eq. (6), Supplement S3b). The API calls the contrast kappa. The archived
column-balance check compares mark density across sharpness quintiles.
"""
from __future__ import annotations

from collections import defaultdict
from typing import Callable, Dict, Hashable, List, Mapping, Optional, Sequence, Tuple

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching

from .registration import BlockRecord

REFIRE_RADIUS = 6.0
LADDER = (0.0, 0.25, 0.5, 1.0)


def difference_maps(query: np.ndarray, references: np.ndarray) -> np.ndarray:
    """Eq. (2). Return the signed excess over six aligned detector maps.

    Supply one 2D score map and a stack of six maps of exactly the same size.
    The caller selects physical reference blocks before calling this function.
    For self-overlap qualification, use disjoint donors across passes and exclude all query blocks.
    """
    x = np.asarray(query, dtype=np.float32)
    bank = np.asarray(references, dtype=np.float32)
    if x.ndim != 2 or bank.shape != (6, *x.shape):
        raise ValueError("Expected a 2D query and six equally shaped reference maps")
    return x - np.median(bank, axis=0)


# Self-overlap qualification
def max_matching(p: np.ndarray, q: np.ndarray, radius: float = REFIRE_RADIUS) -> int:
    """Size of a maximum one-to-one (bipartite) matching between point sets within 'radius' (Euclidean)."""
    p = np.asarray(p, np.float64).reshape(-1, 2)
    q = np.asarray(q, np.float64).reshape(-1, 2)
    if len(p) == 0 or len(q) == 0:
        return 0
    near = ((p[:, None, :] - q[None, :, :]) ** 2).sum(-1) <= radius ** 2
    if not near.any():
        return 0
    match = maximum_bipartite_matching(csr_matrix(near.astype(np.int8)), perm_type="column")
    return int((match >= 0).sum())


def exclusive_matches(first, original, alternatives, radius=REFIRE_RADIUS):
    """Count original-block matches without a nearby peak in any substitute.

    Remove a first-pass mark even if the competing peak could also match a
    different mark. Then maximize the one-to-one match count on the original
    block. Do not refill after filtering. Keep the original denominator.
    """
    if not np.isfinite(radius) or radius < 0:
        raise ValueError("Use a nonnegative finite radius")
    a = np.asarray(first, dtype=float).reshape(-1, 2)
    keep = np.ones(len(a), dtype=bool)
    for item in alternatives:
        b = np.asarray(item, dtype=float).reshape(-1, 2)
        if len(b):
            d2 = np.square(a[:, None, :] - b[None, :, :]).sum(axis=-1)
            keep &= ~np.any(d2 <= radius**2, axis=1)
    return max_matching(a[keep], original, radius)


def refire_rate(first: Sequence[np.ndarray], second: Sequence[np.ndarray],
                radius: float = REFIRE_RADIUS) -> Tuple[float, int, int]:
    """Eq. (4): pooled forward match rate. Pairs without first-capture marks enter neither sum.

    Returns (rate, sum of m_p, sum of |L^(1)_p|).
    """
    num = den = 0
    for a, b in zip(first, second):
        a = np.asarray(a).reshape(-1, 2)
        if len(a) == 0:
            continue
        num += max_matching(a, b, radius)
        den += len(a)
    return (num / den if den else float("nan")), num, den


def wrong_object_partners(pair_keys: Sequence[Hashable], strata: Sequence[Hashable]) -> List[Optional[int]]:
    """Cyclic one-step rotation of the sampled pairs within each (strip, column group) stratum.

    Returns for every pair the index of the pair whose second capture replaces its own, or None when the
    stratum has a single pair (such pairs are excluded from Delta R).
    """
    by: Dict[Hashable, List[int]] = defaultdict(list)
    for k, s in enumerate(strata):
        by[s].append(k)
    out: List[Optional[int]] = [None] * len(pair_keys)
    for members in by.values():
        if len(members) < 2:
            continue
        for a, k in enumerate(members):
            out[k] = members[(a + 1) % len(members)]
    return out


def delta_r(first: Sequence[np.ndarray], second: Sequence[np.ndarray], partners: Sequence[Optional[int]],
            radius: float = REFIRE_RADIUS) -> Dict[str, float]:
    """Eq. (5) on pairs with a same-column substitute. R_wrong denotes R_diff."""
    keep = [k for k, p in enumerate(partners) if p is not None]
    same, _, _ = refire_rate([first[k] for k in keep], [second[k] for k in keep], radius)
    wrong, _, _ = refire_rate([first[k] for k in keep], [second[partners[k]] for k in keep], radius)
    return {"R_same": same, "R_wrong": wrong, "delta_R": same - wrong, "pairs": len(keep)}


def disjoint_donor_rule(sampled_surfaces: set, n_physical: int, capture: int) -> Callable[[BlockRecord], bool]:
    """Strict-mode donor filter: odd physical row ordinals for the first capture, even for the second,
    and no sampled surface in any donor pool (physical ordinal = ordinal mod n_physical)."""
    parity = 1 if capture == 1 else 0

    def allowed(rec: BlockRecord) -> bool:
        phys = rec.ordinal % n_physical
        return (phys % 2 == parity) and ((rec.strip, rec.group, phys) not in sampled_surfaces)

    return allowed


# Archived column-balance check
def edge_gradient_energy(block: np.ndarray, top_fraction: float = 0.1) -> float:
    """Sharpness proxy: mean squared gradient magnitude over the strongest 'top_fraction' of edge pixels."""
    gy, gx = np.gradient(np.asarray(block, np.float64))
    g2 = (gy ** 2 + gx ** 2).ravel()
    k = max(1, int(np.ceil(top_fraction * g2.size)))
    return float(np.mean(np.partition(g2, g2.size - k)[-k:]))


def rho_sharp(group_energy: Mapping[Hashable, float], group_marks: Mapping[Hashable, int],
              group_area_mp: Mapping[Hashable, float], quantile: float = 0.2) -> Dict[str, float]:
    """Compare mark densities in the sharpest and softest column-group quintiles.

    Groups are ranked by their (median) edge-gradient energy. The ratio measures how review workload
    concentrates across sensor tracks; it is neither a false-alarm rate nor evidence of optical causation.
    """
    keys = sorted(group_energy, key=lambda g: group_energy[g])
    k = max(1, int(round(quantile * len(keys))))
    soft, sharp = keys[:k], keys[-k:]
    Ns = sum(group_marks.get(g, 0) for g in sharp)
    Nb = sum(group_marks.get(g, 0) for g in soft)
    Ss = sum(group_area_mp[g] for g in sharp)
    Sb = sum(group_area_mp[g] for g in soft)
    rho = (Ns / Ss) / (Nb / Sb) if Nb > 0 else float("inf")
    return {"rho_sharp": rho, "N_s": Ns, "N_b": Nb, "S_s": Ss, "S_b": Sb, "groups_per_quintile": k}


# ------------------------------------------------------------------------------------------------------- P1
def transplant(x: np.ndarray, signal: np.ndarray, kappa: float, *,
               scale: float = 128, max_val: int = 65535) -> np.ndarray:
    """Apply Eq. (6) to a stored crop. kappa is alpha and signal is psi in gray levels.

    Production inputs already include the storage offset and use 128 counts per
    gray level. Add the scaled change in float32 before rounding to nearest
    (ties to even), saturating and returning uint16 counts. Never rescale x.
    For a crop in whole gray levels use scale=1, max_val=255.
    """
    if not np.isfinite(scale) or scale <= 0 or not 0 < max_val <= 65535:
        raise ValueError("Expected a positive finite scale and a uint16 upper bound")
    change = np.float32(kappa) * np.asarray(signal, dtype=np.float32)
    counts = np.asarray(x, dtype=np.float32) + np.float32(scale) * change
    return np.rint(counts).clip(0, max_val).astype(np.uint16)


def isotonic_increasing(y: Sequence[float], w: Optional[Sequence[float]] = None) -> np.ndarray:
    """Pool-adjacent-violators fit of a nondecreasing sequence (weighted least squares)."""
    y = np.asarray(y, np.float64)
    w = np.ones_like(y) if w is None else np.asarray(w, np.float64)
    vals, wts, cnt = [], [], []
    for yi, wi in zip(y, w):
        vals.append(yi); wts.append(wi); cnt.append(1)
        while len(vals) > 1 and vals[-2] > vals[-1]:
            tw = wts[-2] + wts[-1]
            v = (vals[-2] * wts[-2] + vals[-1] * wts[-1]) / tw
            c = cnt[-2] + cnt[-1]
            vals[-2:], wts[-2:], cnt[-2:] = [v], [tw], [c]
    return np.repeat(vals, cnt)


def kappa50(kappas: Sequence[float], hit_fraction: Sequence[float], level: float = 0.5,
            n_targets: Optional[Sequence[float]] = None) -> Optional[float]:
    """Contrast at which the isotonic fit reaches 'level' (linear interpolation).

    For the default level this is alpha_50 in Supplement S3b.
    Returns None when the fit never reaches the level within the ladder.
    """
    k = np.asarray(kappas, np.float64)
    o = np.argsort(k)
    k = k[o]
    fit = isotonic_increasing(np.asarray(hit_fraction, np.float64)[o],
                              None if n_targets is None else np.asarray(n_targets, np.float64)[o])
    if fit[0] >= level:
        return float(k[0])
    for a in range(1, len(k)):
        if fit[a] >= level:
            f0, f1 = fit[a - 1], fit[a]
            return float(k[a - 1] + (level - f0) / (f1 - f0) * (k[a] - k[a - 1]))
    return None
