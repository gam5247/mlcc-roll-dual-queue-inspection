"""Pixel residual control D (Eq. (1) and Supplement S1b).

Eq. (1)  e_i = X_i - med_{j in N_i} X_j                                   (signed residual)
Supplement S1b  a_i = (2 pi sigma^2 / L_c) (G_sigma * e_i),  Z_{pt,i} = |e_i| / s_{ec},  Z_{ar,i} = |a_i| / s_{ac}
Supplement S1b  s_{yc}(u) = max(eps_y, 1.4826 MAD_{k in c} y_k(u)),  y in {e, a},  eps_e = 0.6, eps_a = 0.02
Supplement S1b  T_gamma(v; C) = -log[(#{v' in C : v' >= v} + gamma) / (|C| + 1)]
Supplement S1b: T* = T_{1/2} plus log[1 + (v - m) / max(m - m', 1e-6)] above the calibration maximum m
Supplement S1b  V_i = max(T_1/2(Z_{pt,i}; C_pt), T_1/2(Z_{ar,i}; C_ar)), S_D(i, u) = T_1(V_i(u); C_V)
The legacy function U() computes the extrapolated intermediate in S1b. Its final D (S_D) scores are equivalent.

G_sigma is a unit-sum 25 x 25 Gaussian with sigma = 3 px and reflect-101 padding. No parameter is learned.
"""
from __future__ import annotations

from typing import Iterable, Optional, Sequence, Tuple

import cv2
import numpy as np

MAD_CONSTANT = 1.4826
EPS_E = 0.6
EPS_A = 0.02
AREA_SIGMA = 3.0
AREA_KSIZE = 25


def signed_residual(x: np.ndarray, bank: np.ndarray) -> np.ndarray:
    """Eq. (1): signed residual against the pixelwise median of the six-repeat bank."""
    return (np.asarray(x, np.float32) - np.median(np.asarray(bank, np.float32), axis=0)).astype(np.float32)


def area_residual(e: np.ndarray, L_c: float, sigma: float = AREA_SIGMA, ksize: int = AREA_KSIZE) -> np.ndarray:
    """Supplement S1b, area branch: optical-equivalent area a_i in units of L_c (signed)."""
    g = cv2.GaussianBlur(np.ascontiguousarray(e, np.float32), (ksize, ksize), sigma,
                         borderType=cv2.BORDER_REFLECT_101)
    return (2.0 * np.pi * sigma ** 2 / float(L_c)) * g


def site_scale(z_stack: np.ndarray, floor: float) -> np.ndarray:
    """Supplement S1b: per-site floored MAD over the valid residual blocks of one column group.

    z_stack has shape (n_blocks, H, W); the MAD is taken about the site median across blocks.
    """
    z = np.asarray(z_stack, np.float32)
    med = np.median(z, axis=0)
    mad = np.median(np.abs(z - med[None]), axis=0)
    return np.maximum(float(floor), MAD_CONSTANT * mad).astype(np.float32)


class TailCalibration:
    """Empirical upper tail of a calibration multiset C (Supplement S1b); repeated values are counted."""

    def __init__(self, values: np.ndarray):
        v = np.sort(np.asarray(values, np.float64).ravel())
        if v.size == 0:
            raise ValueError("calibration multiset is empty")
        self.sorted = v
        self.n = int(v.size)
        self.m = float(v[-1])
        j = int(np.searchsorted(v, self.m, side="left")) - 1
        # m' is the next distinct calibration value below m; a gap of 1e-6 if C is constant.
        self.gap = max(self.m - float(v[j]), 1e-6) if j >= 0 else 1e-6

    @property
    def cap(self) -> float:
        """Upper bound of T_1, log(|C| + 1)."""
        return float(np.log(self.n + 1.0))

    def count_ge(self, v: np.ndarray) -> np.ndarray:
        """#{c' in C : c' >= v}; queries are sorted first, which makes large batches much faster."""
        v = np.asarray(v, np.float64)
        flat = v.ravel()
        if flat.size > 4096:
            o = np.argsort(flat, kind="stable")
            rank = np.empty(flat.size, np.int64)
            rank[o] = np.searchsorted(self.sorted, flat[o], side="left")
        else:
            rank = np.searchsorted(self.sorted, flat, side="left")
        return (self.n - rank).reshape(v.shape)

    def tail(self, v: np.ndarray, gamma: float) -> np.ndarray:
        """Supplement S1b: T_gamma(v; C)."""
        return -np.log((self.count_ge(v) + float(gamma)) / (self.n + 1.0))

    def t1(self, v: np.ndarray) -> np.ndarray:
        """T_1: capped at log(|C| + 1), used where scores are summed."""
        return self.tail(v, 1.0)

    def tstar(self, v: np.ndarray) -> np.ndarray:
        """Supplement S1b: T* = T_{1/2} that keeps increasing beyond the calibration maximum."""
        v = np.asarray(v, np.float64)
        s = self.tail(v, 0.5)
        above = v > self.m
        if np.any(above):
            s = np.array(s, dtype=np.float64, copy=True)
            s[above] += np.log1p((v[above] - self.m) / self.gap)
        return s


class PixelResidualScorer:
    """Compute R_pt, R_ar, U and D from registered blocks (Eq. (1) and Supplement S1b)."""

    def __init__(self, eps_e: float = EPS_E, eps_a: float = EPS_A, sigma: float = AREA_SIGMA,
                 ksize: int = AREA_KSIZE):
        self.eps_e, self.eps_a, self.sigma, self.ksize = eps_e, eps_a, sigma, ksize
        self.C_pt: Optional[TailCalibration] = None
        self.C_ar: Optional[TailCalibration] = None
        self.C_U: Optional[TailCalibration] = None

    # ---------------------------------------------------------------- residuals and per-site scales
    def residuals(self, x: np.ndarray, bank: np.ndarray, L_c: float) -> Tuple[np.ndarray, np.ndarray]:
        e = signed_residual(x, bank)
        return e, area_residual(e, L_c, self.sigma, self.ksize)

    def group_scales(self, e_stack: np.ndarray, a_stack: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Fit both branch scales for one column group (Supplement S1b)."""
        return site_scale(e_stack, self.eps_e), site_scale(a_stack, self.eps_a)

    @staticmethod
    def branches(e: np.ndarray, a: np.ndarray, s_e: np.ndarray, s_a: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Supplement S1b: point and area branch ratios."""
        return np.abs(e) / s_e, np.abs(a) / s_a

    # ---------------------------------------------------------------- calibration
    def fit(self, R_pt_cal: Sequence[np.ndarray], R_ar_cal: Sequence[np.ndarray],
            mask: Optional[np.ndarray] = None) -> "PixelResidualScorer":
        """Form C_pt, C_ar and C_U from unlabeled calibration blocks (inner-mask pixels only)."""
        pt = _masked(R_pt_cal, mask)
        ar = _masked(R_ar_cal, mask)
        self.C_pt, self.C_ar = TailCalibration(pt), TailCalibration(ar)
        self.C_U = TailCalibration(np.maximum(self.C_pt.tstar(pt), self.C_ar.tstar(ar)))
        return self

    def U(self, R_pt: np.ndarray, R_ar: np.ndarray) -> np.ndarray:
        return np.maximum(self.C_pt.tstar(R_pt), self.C_ar.tstar(R_ar))

    def score(self, R_pt: np.ndarray, R_ar: np.ndarray, mask: Optional[np.ndarray] = None) -> np.ndarray:
        """Compute D via the equivalent extrapolated intermediate in Supplement S1b.

        With a mask (broadcast over leading block axes) only the masked pixels are scored; the others are set
        to 0, the lowest possible tail score, so that peaks are never taken outside the inspected area.
        """
        if self.C_U is None:
            raise RuntimeError("call fit() first")
        if mask is None:
            return self.C_U.t1(self.U(R_pt, R_ar)).astype(np.float32)
        R_pt = np.asarray(R_pt)
        full = np.broadcast_to(mask, R_pt.shape)
        out = np.zeros(R_pt.shape, np.float32)
        out[full] = self.C_U.t1(self.U(R_pt[full], np.asarray(R_ar)[full]))
        return out


def _masked(arrays: Iterable[np.ndarray], mask: Optional[np.ndarray]) -> np.ndarray:
    out = []
    for a in arrays:
        a = np.asarray(a)
        out.append(a[mask] if mask is not None else a.ravel())
    return np.concatenate(out)
