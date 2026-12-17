"""Registration and the same-column repeat bank (Section IV-A, Eq. (1)).

This synthetic example uses phase correlation and ECC. The production updater
subtracts the two linearized gradient coefficients from the initial center (S1b).

Within each strip, blocks whose centers share a sensor-column position form a group c. Each block is
registered to the median template of its group by a subpixel translation and recropped with Lanczos-4
interpolation; its gray levels are multiplied by L_c divided by its own metal level, where L_c is the
median metal level of the group. The repeat bank N_i holds six distinct circumferential repeats of block i
in the same strip and group, taken in signed ordinal order (+1, -1, +2, -2, ..., +-4) among blocks within a
quarter period of the expected displacement. Blocks with fewer than six eligible repeats are skipped.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Sequence, Tuple

import cv2
import numpy as np

#: Block crop used in the manuscript (rows along the circumference x columns).
BLOCK_SHAPE = (344, 80)
#: Number of repeats in the bank N_i.
N_REPEATS = 6
#: Signed ordinal order +1, -1, +2, -2, +3, -3, +4, -4.
SIGNED_ORDINAL_OFFSETS = (1, -1, 2, -2, 3, -3, 4, -4)


def signed_offsets(max_offset: int) -> Tuple[int, ...]:
    """Signed ordinal order (+1, -1, ..., +max_offset, -max_offset)."""
    out: List[int] = []
    for k in range(1, int(max_offset) + 1):
        out += [k, -k]
    return tuple(out)


@dataclass(frozen=True)
class BlockRecord:
    """One block of the scan.

    'ordinal' is the circumferential position index of the block in its column group; two captures of the
    same physical surface in the wrap-around zone differ by one revolution in 'ordinal'.
    """

    index: int
    strip: int
    group: int
    ordinal: int
    center_y: float
    center_x: float
    valid: bool = True


# ----------------------------------------------------------------------------------------------- registration
def estimate_translation(template: np.ndarray, image: np.ndarray, max_shift: float = 4.0) -> Tuple[float, float]:
    """Subpixel translation s = (dy, dx) with image(p) ~ template(p - s).

    Windowed phase correlation gives the start and an ECC translation fit refines it to subpixel accuracy.
    Returns (0, 0) when the refinement fails or the shift exceeds 'max_shift' pixels.
    """
    t = np.ascontiguousarray(template, dtype=np.float32)
    m = np.ascontiguousarray(image, dtype=np.float32)
    win = cv2.createHanningWindow((t.shape[1], t.shape[0]), cv2.CV_32F)
    # Remove the mean first: a windowed DC level would add a common peak at zero shift.
    (dx, dy), _ = cv2.phaseCorrelate(t - float(t.mean()), m - float(m.mean()), win)
    W = np.float32([[1, 0, -dx], [0, 1, -dy]])
    try:
        _, W = cv2.findTransformECC(m, t, W, cv2.MOTION_TRANSLATION,
                                    (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 60, 1e-5), None, 1)
    except cv2.error:
        return 0.0, 0.0
    dy, dx = -float(W[1, 2]), -float(W[0, 2])
    return (dy, dx) if abs(dy) <= max_shift and abs(dx) <= max_shift else (0.0, 0.0)


def translate(image: np.ndarray, dy: float, dx: float) -> np.ndarray:
    """Return out(y, x) = image(y - dy, x - dx) with Lanczos-4 interpolation and reflect-101 border."""
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    src = np.ascontiguousarray(image, dtype=np.float32)
    return cv2.warpAffine(src, M, (src.shape[1], src.shape[0]), flags=cv2.INTER_LANCZOS4,
                          borderMode=cv2.BORDER_REFLECT_101)


def register_block(image: np.ndarray, template: np.ndarray) -> Tuple[np.ndarray, Tuple[float, float]]:
    """Register one block crop to the group template by a subpixel translation (Lanczos-4 recrop)."""
    dy, dx = estimate_translation(template, image)
    return translate(image, -dy, -dx), (dy, dx)


def metal_level(block: np.ndarray, metal_mask: np.ndarray) -> float:
    """Median gray level of the outer metal of one block."""
    return float(np.median(np.asarray(block, np.float32)[metal_mask]))


@dataclass
class RegisteredGroup:
    """Registered, level-scaled blocks X_i of one column group."""

    X: np.ndarray            # (n, H, W) float32
    template: np.ndarray     # (H, W) median template the blocks were registered to
    shifts: np.ndarray       # (n, 2) estimated (dy, dx) of every crop
    levels: np.ndarray       # (n,) own metal level of every registered crop
    L_c: float               # median metal level of the group


def register_group(crops: np.ndarray, metal_mask: np.ndarray) -> RegisteredGroup:
    """Register every crop of one column group to its median template and scale it to L_c.

    Implements the transform that produces X_i in Section IV-A: subpixel translation to the median template,
    Lanczos-4 recrop and multiplication of the gray levels by L_c / (own metal level).
    """
    crops = np.asarray(crops, np.float32)
    template = np.median(crops, axis=0)
    reg = np.empty_like(crops)
    shifts = np.zeros((len(crops), 2), np.float64)
    for k, c in enumerate(crops):
        reg[k], shifts[k] = register_block(c, template)
    levels = np.array([metal_level(r, metal_mask) for r in reg], np.float64)
    L_c = float(np.median(levels))
    X = reg * (L_c / np.maximum(levels, 1e-6))[:, None, None].astype(np.float32)
    return RegisteredGroup(X=X.astype(np.float32), template=template, shifts=shifts, levels=levels, L_c=L_c)


# ----------------------------------------------------------------------------------------------- repeat bank
class RepeatBankIndex:
    """Lookup of same-strip, same-column-group circumferential repeats (the bank N_i of Eq. (1))."""

    def __init__(self, records: Sequence[BlockRecord], period: float):
        self.records = list(records)
        self.period = float(period)
        self._groups: Dict[Tuple[int, int], List[int]] = {}
        for r in self.records:
            self._groups.setdefault((r.strip, r.group), []).append(r.index)
        self._pos: Dict[int, Tuple[Tuple[int, int], int]] = {}
        for key, idx in self._groups.items():
            idx.sort(key=lambda j: self.records[j].center_y)
            for p, j in enumerate(idx):
                self._pos[j] = (key, p)

    def group_members(self, strip: int, group: int) -> List[int]:
        return list(self._groups.get((strip, group), []))

    def bank(self, i: int, n_repeats: int = N_REPEATS, offsets: Sequence[int] = SIGNED_ORDINAL_OFFSETS,
             allowed: Optional[Callable[[BlockRecord], bool]] = None) -> Optional[List[int]]:
        """Record indices of the bank N_i, or None when fewer than n_repeats repeats are eligible.

        A valid candidate at signed offset k must pass the optional 'allowed' filter
        and lie within a quarter period of the expected displacement k * period.
        The repeat-scan test uses this filter to keep donors disjoint across passes.
        """
        key, p = self._pos[i]
        members = self._groups[key]
        ri = self.records[i]
        out: List[int] = []
        for k in offsets:
            q = p + int(k)
            if q < 0 or q >= len(members):
                continue
            j = members[q]
            rj = self.records[j]
            if j == i or not rj.valid or j in out:
                continue
            if allowed is not None and not allowed(rj):
                continue
            if abs((rj.center_y - ri.center_y) - k * self.period) >= self.period / 4.0:
                continue
            out.append(j)
            if len(out) == n_repeats:
                return out
        return None


def median_reference(bank_images: np.ndarray) -> np.ndarray:
    """Pixelwise median of the bank (the reference subtracted in Eq. (1))."""
    return np.median(np.asarray(bank_images, np.float32), axis=0)
