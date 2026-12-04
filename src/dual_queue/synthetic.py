"""Synthetic periodic line-scan roll for end-to-end checks.

The generator renders one strip of a periodic roll as a line-scan camera would image it:

* blocks of square cells (dark cells, bright walls) surrounded by bright outer metal, repeated along the
  circumference with a non-integer period and a small per-capture subpixel drift;
* sensor-column groups with their own lateral blur, gain and per-pixel column gain ripple, so that a reference
  taken from other columns does not cancel column-specific optics;
* a wrap-around zone: the scan covers more than one revolution, so the first 'n_wrap' surfaces of every column
  group are imaged twice with independent noise and drift (the re-scan pairs of Q1);
* wall micro-spots (small dark spots on cell walls) and block-touching marks (dark lines that cross from the
  outer metal into the block), both fixed to the physical surface so that both captures show them.

No production data is used or approximated; parameters are illustrative.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Tuple

import cv2
import numpy as np

from .registration import BlockRecord


@dataclass
class SyntheticRoll:
    strip: np.ndarray
    records: List[BlockRecord]
    period: float
    n_physical: int
    n_wrap: int
    block_shape: Tuple[int, int]
    crop_shape: Tuple[int, int]
    origins: np.ndarray                      # (n, 2) integer crop origins (y0, x0)
    inner_mask: np.ndarray                   # inspected inner area, crop coordinates
    metal_mask: np.ndarray                   # outer metal used for level scaling, crop coordinates
    wall_sites: List[Tuple[int, float, float]]   # (record index, y, x) in crop coordinates
    touch_sites: List[Tuple[int, float, float]]
    group_blur: np.ndarray
    group_gain: np.ndarray
    defects: Dict[Tuple[int, int], list] = field(default_factory=dict)

    def crop(self, i: int) -> np.ndarray:
        y0, x0 = self.origins[i]
        h, w = self.crop_shape
        return self.strip[y0:y0 + h, x0:x0 + w].astype(np.float32)

    def physical_id(self, i: int) -> int:
        return self.records[i].ordinal % self.n_physical


def _cell_pattern(ly: np.ndarray, lx: np.ndarray, bh: int, bw: int, cell: float, metal: float, dark: float,
                  wall: float) -> np.ndarray:
    inside = np.clip(np.minimum(bh / 2.0 - np.abs(ly), bw / 2.0 - np.abs(lx)) + 0.5, 0.0, 1.0)
    u = ly + bh / 2.0
    v = lx + bw / 2.0
    du = np.abs(np.mod(u + cell / 2.0, cell) - cell / 2.0)
    dv = np.abs(np.mod(v + cell / 2.0, cell) - cell / 2.0)
    wallness = np.clip(1.6 - np.minimum(du, dv), 0.0, 1.0)
    return metal * (1.0 - inside) + inside * (dark + (wall - dark) * wallness)


def make_synthetic_roll(seed: int = 0, n_groups: int = 8, n_physical: int = 40, n_wrap: int = 8,
                        block_shape: Tuple[int, int] = (96, 40), margin: int = 8, period: float = 118.37,
                        cell: float = 8.0, p_wall: float = 0.06, p_touch: float = 0.06,
                        noise: float = 1.5) -> SyntheticRoll:
    """Render one strip of a synthetic periodic roll with wrap-around, column optics and seeded defects."""
    rng = np.random.default_rng(seed)
    bh, bw = block_shape
    ch, cw = bh + 2 * margin, bw + 2 * margin
    pitch_x = cw + 4
    pad = 40
    n_rows = n_physical + n_wrap
    H = int(np.ceil(2 * pad + n_rows * period))
    W = n_groups * pitch_x + 8
    canvas = np.full((H, W), 200.0, np.float64)

    # Physical defects, fixed to (group, physical id) in local block coordinates.
    defects: Dict[Tuple[int, int], list] = {}
    for g in range(n_groups):
        for p in range(n_physical):
            items = []
            if rng.random() < p_wall:
                iy = rng.integers(2, bh // int(cell) - 1)
                ly = -bh / 2.0 + cell * iy
                lx = rng.uniform(-bw / 2.0 + 6, bw / 2.0 - 6)
                items.append(("wall", ly, lx, rng.uniform(35, 60)))
            if rng.random() < p_touch:
                side = rng.choice([-1.0, 1.0])
                ly0 = rng.uniform(-bh / 2.0 + 16, bh / 2.0 - 16)
                ang = rng.uniform(-0.5, 0.5)
                items.append(("touch", ly0, side, ang, rng.uniform(45, 70)))
            if items:
                defects[(g, p)] = items

    records: List[BlockRecord] = []
    origins = []
    wall_sites: List[Tuple[int, float, float]] = []
    touch_sites: List[Tuple[int, float, float]] = []
    centers = []
    for g in range(n_groups):
        cx = pitch_x * (g + 0.5) + 0.23 * g
        for k in range(n_rows):
            cy = pad + ch / 2.0 + k * period + rng.uniform(-0.35, 0.35)
            idx = len(records)
            records.append(BlockRecord(index=idx, strip=0, group=g, ordinal=k, center_y=float(cy), center_x=float(cx)))
            centers.append((cy, cx))
            y0, x0 = int(round(cy)) - ch // 2, int(round(cx)) - cw // 2
            origins.append((y0, x0))
            # Render the block and its surrounding metal in a window.
            wy0, wx0 = y0 - 2, x0 - 2
            yy, xx = np.mgrid[wy0:wy0 + ch + 4, wx0:wx0 + cw + 4].astype(np.float64)
            ly, lx = yy - cy, xx - cx
            val = _cell_pattern(ly, lx, bh, bw, cell, 200.0, 70.0, 170.0)
            for d in defects.get((g, k % n_physical), []):
                if d[0] == "wall":
                    _, sy, sx, amp = d
                    val -= amp * np.exp(-((ly - sy) ** 2 + (lx - sx) ** 2) / (2 * 0.9 ** 2))
                    wall_sites.append((idx, cy + sy - y0, cx + sx - x0))
                else:
                    _, sy0, side, ang, amp = d
                    p0 = np.array([sy0, side * (bw / 2.0 + 6.0)])
                    dirv = np.array([np.sin(ang), -side * np.cos(ang)])
                    p1 = p0 + 24.0 * dirv
                    seg = p1 - p0
                    t = np.clip(((ly - p0[0]) * seg[0] + (lx - p0[1]) * seg[1]) / (seg @ seg), 0, 1)
                    dist2 = (ly - p0[0] - t * seg[0]) ** 2 + (lx - p0[1] - t * seg[1]) ** 2
                    val -= amp * np.exp(-dist2 / (2 * 0.9 ** 2))
                    # Site: the point of the mark 6 px inside the block edge.
                    ts = (12.0) / 24.0
                    sp = p0 + ts * seg
                    touch_sites.append((idx, cy + sp[0] - y0, cx + sp[1] - x0))
            canvas[wy0:wy0 + ch + 4, wx0:wx0 + cw + 4] = val

    # Column-group optics: lateral blur, gain and per-pixel column gain ripple, then noise.
    group_blur = rng.permutation(np.linspace(0.6, 1.5, n_groups))
    group_gain = rng.uniform(0.88, 1.12, n_groups)
    out = canvas.copy()
    for g in range(n_groups):
        c0, c1 = g * pitch_x, (g + 1) * pitch_x
        band = cv2.GaussianBlur(canvas, (0, 0), sigmaX=float(group_blur[g]), sigmaY=0.7)[:, c0:c1]
        ripple = 1.0 + 0.03 * rng.standard_normal(c1 - c0)
        out[:, c0:c1] = band * group_gain[g] * ripple[None, :]
    out += noise * rng.standard_normal(out.shape)
    strip = np.clip(np.rint(out), 0, 255).astype(np.float32)

    yy, xx = np.mgrid[0:ch, 0:cw]
    dy, dx = np.abs(yy - (ch - 1) / 2.0), np.abs(xx - (cw - 1) / 2.0)
    inner = (dy <= bh / 2.0 - 3) & (dx <= bw / 2.0 - 3)
    metal = (dy >= bh / 2.0 + 3) | (dx >= bw / 2.0 + 3)
    return SyntheticRoll(strip=strip, records=records, period=period, n_physical=n_physical, n_wrap=n_wrap,
                         block_shape=block_shape, crop_shape=(ch, cw), origins=np.array(origins, int),
                         inner_mask=inner, metal_mask=metal, wall_sites=wall_sites, touch_sites=touch_sites,
                         group_blur=group_blur, group_gain=group_gain, defects=defects)
