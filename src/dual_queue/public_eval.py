"""Public pixel analogue and realized-rate evaluation (D_pub in Supplement S6a; tail sums in the archived allocation module; see README).

In-image lattice translations replace the sensor-column bank on public images. The public pixel score D_pub
is a repeat-residual analogue of D: a 5 x 5 mean residual with polarity chosen by Otsu's method and a 5 x 5
root-mean-square residual, each divided by the tile or image standard deviation floored at 1, calibrated
(T*), combined by their maximum and calibrated again (T_1). DoG is the parameter-free point filter
|G_1 * x - G_3 * x|. Peaks are the 9 x 9 local maxima of Section IV-D; a component counts as found when a
retained peak lies inside its 8-connected annotation. One peak cutoff per dataset and method is fitted on the
pooled normal calibration images at 32 marks/MP; common realized-rate caps (at most 32 or 16 marks/MP on the
normal test images) re-place each method's cut so that compared methods carry at most the same workload.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Tuple

import cv2
import numpy as np
from scipy import ndimage as ndi

from .allocation import local_maxima
from .pixel_residual import TailCalibration


# ------------------------------------------------------------------------------------------------ lattice bank
def lattice_basis(img: np.ndarray, min_r: float = 3.0, max_r: float = 60.0, rel_height: float = 0.8):
    """Two shortest subpixel lattice vectors from autocorrelation peaks, or None if no 2-D lattice is found."""
    x = np.asarray(img, np.float32)
    x = x - cv2.GaussianBlur(x, (0, 0), 12)
    h, w = x.shape
    win = np.outer(np.hanning(h), np.hanning(w))
    spec = np.fft.fft2(x * win)
    ac = np.fft.fftshift(np.fft.ifft2(np.abs(spec) ** 2).real)
    ac /= ac.max()
    cy, cx = h // 2, w // 2
    mx = (ac == ndi.maximum_filter(ac, size=5)) & (ac > 0.08)
    ys, xs = np.nonzero(mx)
    r = np.hypot(ys - cy, xs - cx)
    keep = (r > min_r) & (r < max_r)
    pk = []
    for y, x_ in zip(ys[keep], xs[keep]):
        if 1 <= y < h - 1 and 1 <= x_ < w - 1:
            dy = 0.5 * (ac[y - 1, x_] - ac[y + 1, x_]) / (ac[y - 1, x_] - 2 * ac[y, x_] + ac[y + 1, x_] - 1e-9)
            dx = 0.5 * (ac[y, x_ - 1] - ac[y, x_ + 1]) / (ac[y, x_ - 1] - 2 * ac[y, x_] + ac[y, x_ + 1] - 1e-9)
            pk.append((y - cy + np.clip(dy, -1, 1), x_ - cx + np.clip(dx, -1, 1), ac[y, x_]))
    pk.sort(key=lambda p: np.hypot(p[0], p[1]))
    if len(pk) < 2:
        return None
    top = max(p[2] for p in pk)
    pk = [p for p in pk if p[2] >= rel_height * top]
    if len(pk) < 2:
        return None
    a = np.array(pk[0][:2])
    for p in pk[1:]:
        v = np.array(p[:2])
        if abs(a[0] * v[1] - a[1] * v[0]) / (np.linalg.norm(a) * np.linalg.norm(v)) > 0.5:
            return a, v
    return None


def shifted(img: np.ndarray, s: Sequence[float]) -> np.ndarray:
    """img(x + s) with bicubic interpolation; NaN outside the image."""
    M = np.float32([[1, 0, s[1]], [0, 1, s[0]]])
    src = np.asarray(img, np.float32)
    return cv2.warpAffine(src, M, (src.shape[1], src.shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP,
                          borderMode=cv2.BORDER_CONSTANT, borderValue=np.nan)


def lattice_shifts(basis, rings: int = 3) -> List[np.ndarray]:
    a, b = basis
    sh = [i * np.asarray(a) + j * np.asarray(b) for i in range(-rings, rings + 1) for j in range(-rings, rings + 1)
          if (i, j) != (0, 0)]
    return sorted(sh, key=lambda v: float(np.linalg.norm(v)))


def repeat_bank(img: np.ndarray, shifts: Sequence[np.ndarray], n: int = 6) -> np.ndarray:
    """Per pixel, the n nearest in-frame lattice translations (nearest shifts first)."""
    img = np.asarray(img, np.float32)
    bank = np.zeros((n,) + img.shape, np.float32)
    cnt = np.zeros(img.shape, np.int32)
    for s in shifts:
        donor = shifted(img, s)
        y, x = np.nonzero((cnt < n) & np.isfinite(donor))
        bank[cnt[y, x], y, x] = donor[y, x]
        cnt[y, x] += 1
        if cnt.min() >= n:
            break
    if cnt.min() < n:
        raise ValueError("incomplete in-image repeat bank")
    return bank


# ------------------------------------------------------------------------------------------------ pixel scores
def dpub_maps(img: np.ndarray, bank: np.ndarray) -> Dict[str, np.ndarray]:
    """Signed (Otsu polarity) 5 x 5 mean residual and 5 x 5 RMS residual, divided by max(1, image SD)."""
    img = np.asarray(img, np.float32)
    ref = np.median(bank, axis=0)
    delta = img - ref
    mean_ref = cv2.blur(ref, (5, 5))
    thr, _ = cv2.threshold(np.rint(mean_ref).clip(0, 255).astype(np.uint8), 0, 255, cv2.THRESH_OTSU)
    scale = max(1.0, float(img.std()))
    polarity = np.where(mean_ref <= thr + 0.5, 1.0, -1.0)
    return {"signed": (polarity * cv2.blur(delta, (5, 5)) / scale).astype(np.float32),
            "rms": (np.sqrt(np.clip(cv2.blur(delta ** 2, (5, 5)), 0, None)) / scale).astype(np.float32)}


def dog(img: np.ndarray) -> np.ndarray:
    """Parameter-free point filter: |G_1 * x - G_3 * x| (sigma 1 and 3 px)."""
    x = np.asarray(img, np.float32)
    return np.abs(cv2.GaussianBlur(x, (0, 0), 1.0) - cv2.GaussianBlur(x, (0, 0), 3.0))


class DPubScorer:
    """Calibrate the signed and RMS maps (T*), take their maximum and calibrate again (T_1)."""

    def fit(self, cal_maps: Sequence[Dict[str, np.ndarray]]) -> "DPubScorer":
        s = np.concatenate([m["signed"].ravel() for m in cal_maps])
        r = np.concatenate([m["rms"].ravel() for m in cal_maps])
        self.C_s, self.C_r = TailCalibration(s), TailCalibration(r)
        self.C_U = TailCalibration(np.maximum(self.C_s.tstar(s), self.C_r.tstar(r)))
        return self

    def score(self, maps: Dict[str, np.ndarray]) -> np.ndarray:
        U = np.maximum(self.C_s.tstar(maps["signed"]), self.C_r.tstar(maps["rms"]))
        return self.C_U.t1(U).astype(np.float32)


# ------------------------------------------------------------------------------------------------ evaluation
def components(mask: np.ndarray) -> Tuple[np.ndarray, int]:
    """8-connected annotation components."""
    return ndi.label(np.asarray(mask) > 0, structure=np.ones((3, 3), dtype=np.uint8))


@dataclass
class ImagePeaks:
    peaks: np.ndarray                 # (n, 3) rows (value, y, x) from local_maxima
    area_mp: float                    # evaluated area in megapixels
    labels: Optional[np.ndarray] = None  # component labels (defective images)
    n_components: int = 0
    stratum: str = ""                 # fabric or category, for the within-stratum bootstrap


def image_peaks(score: np.ndarray, gt_mask: Optional[np.ndarray] = None, stratum: str = "",
                valid: Optional[np.ndarray] = None) -> ImagePeaks:
    p = local_maxima(score, valid)
    area = float((valid.sum() if valid is not None else score.size) / 1e6)
    if gt_mask is None:
        return ImagePeaks(p, area, None, 0, stratum)
    lab, n = components(gt_mask)
    return ImagePeaks(p, area, lab, n, stratum)


def calibrated_cut(normal_cal: Sequence[ImagePeaks], budget: float = 32.0) -> float:
    """Peak cutoff at zero-based index floor(B S_cal) of the pooled descending calibration peak values."""
    vals = np.sort(np.concatenate([p.peaks[:, 0] for p in normal_cal]))[::-1]
    s = sum(p.area_mp for p in normal_cal)
    k = int(np.floor(budget * s))
    return float(vals[k]) if k < len(vals) else -np.inf


def realized_rate(normal_test: Sequence[ImagePeaks], theta: float) -> float:
    """Realized marks/MP on normal test images at cut theta."""
    n = sum(int((p.peaks[:, 0] > theta).sum()) for p in normal_test)
    return n / sum(p.area_mp for p in normal_test)


def cap_cut(normal_test: Sequence[ImagePeaks], cap: float) -> float:
    """Lowest cut whose realized rate on the normal test images is at most 'cap' marks/MP."""
    return calibrated_cut(normal_test, cap)


def found_per_image(defect: Sequence[ImagePeaks], theta: float) -> List[np.ndarray]:
    """Per defective image, flags of the components that contain at least one retained peak."""
    out = []
    for p in defect:
        f = np.zeros(p.n_components, bool)
        kept = p.peaks[p.peaks[:, 0] > theta]
        if len(kept) and p.n_components:
            lab = p.labels[kept[:, 1].astype(int), kept[:, 2].astype(int)]
            f[np.unique(lab[lab > 0]) - 1] = True
        out.append(f)
    return out


def evaluate(normal_cal: Sequence[ImagePeaks], normal_test: Sequence[ImagePeaks], defect: Sequence[ImagePeaks],
             budget: float = 32.0, caps: Sequence[float] = (32.0, 16.0)) -> Dict[str, Dict[str, float]]:
    """Hits and realized rates at the calibrated cut and under common realized-rate caps."""
    n_comp = sum(p.n_components for p in defect)
    res = {}
    cuts = {"calibrated": calibrated_cut(normal_cal, budget)}
    cuts.update({f"cap{int(c)}": cap_cut(normal_test, c) for c in caps})
    for name, th in cuts.items():
        hits = int(sum(f.sum() for f in found_per_image(defect, th)))
        res[name] = {"theta": th, "hits": hits, "components": n_comp, "realized_marks_per_mp":
                     realized_rate(normal_test, th)}
    return res


def bootstrap_difference(found_a: Sequence[np.ndarray], found_b: Sequence[np.ndarray], strata: Sequence[str],
                         n_boot: int = 1000, seed: int = 0, alpha: float = 0.05) -> Dict[str, float]:
    """Paired recall difference (percentage points) with a within-stratum image bootstrap interval."""
    a = np.array([f.sum() for f in found_a], np.float64)
    b = np.array([f.sum() for f in found_b], np.float64)
    n = np.array([len(f) for f in found_a], np.float64)
    strata = np.asarray(strata)
    groups = [np.flatnonzero(strata == s) for s in np.unique(strata)]
    rng = np.random.default_rng(seed)
    diffs = np.empty(n_boot)
    for t in range(n_boot):
        idx = np.concatenate([rng.choice(g, len(g), replace=True) for g in groups])
        tot = n[idx].sum()
        diffs[t] = 100.0 * (a[idx].sum() - b[idx].sum()) / tot if tot else 0.0
    point = 100.0 * (a.sum() - b.sum()) / n.sum()
    lo, hi = np.quantile(diffs, [alpha / 2, 1 - alpha / 2])
    return {"diff_pp": float(point), "lo": float(lo), "hi": float(hi)}
