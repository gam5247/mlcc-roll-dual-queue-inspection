"""Evaluate selected positions on unmodified maps of a second acquisition."""
from collections import defaultdict
import numpy as np


def block_rank(targets, marks, read_second, mask, radius=6):
    """Score each first-pass mark against the other blocks on the same track.

    targets: sequence of (strip, column group, physical ordinal), as used by
        same_column.plan_references. The group sizes need not all be equal.
    marks: N x 4 (ignored score, target index, row, column).
    read_second(key): raw map for one target on the other pass. Call this
        function separately for each observer, then average the credits.
    mask: common Boolean inspection region. Only pixel centers in the
        intersection of this region and the closed disk are scored.

    Returns N x 2. Column 0 is first-place credit (1/t for a t-way tie for
    first place). Column 1 is the fraction of comparisons won against the
    other blocks, giving half credit for ties. No peak threshold is used.
    """
    targets = tuple(targets)
    if len(set(targets)) != len(targets):
        raise ValueError("Each physical target must occur once")
    mask = np.asarray(mask, dtype=bool)
    marks = np.asarray(marks)
    if mask.ndim != 2 or not mask.any() or not np.isfinite(radius) or radius < 0:
        raise ValueError("Expected a nonempty 2D mask and nonnegative radius")
    if marks.ndim != 2 or marks.shape[1] != 4:
        raise ValueError("Expected (score, index, row, column) in each row")
    fields = marks[:, 1:]
    if not np.isfinite(fields).all() or not np.equal(fields, np.floor(fields)).all():
        raise ValueError("Indices and pixel coordinates must be integers")
    if (fields < 0).any() or (fields >= [len(targets), *mask.shape]).any():
        raise ValueError("Index or coordinate out of range")
    ids, yy, xx = fields.astype(int).T
    if not mask[yy, xx].all():
        raise ValueError("Queries must lie inside the inspection mask")
    groups = defaultdict(list)
    for j, (strip, track, _) in enumerate(targets):
        groups[strip, track].append(j)
    bound = int(np.ceil(radius))
    dy, dx = np.mgrid[-bound:bound+1, -bound:bound+1]
    disk = (dx**2 + dy**2 <= radius**2)
    dy, dx = dy[disk], dx[disk]
    out = np.empty((len(marks), 2), dtype=float)
    for group in groups.values():
        rows = np.flatnonzero(np.isin(ids, group))
        if len(rows) == 0:
            continue
        if len(group) < 2:
            raise ValueError("At least two blocks are required in each queried group")
        y = yy[rows, None] + dy
        x = xx[rows, None] + dx
        valid = (y >= 0) & (y < mask.shape[0]) & (x >= 0) & (x < mask.shape[1])
        y, x = np.where(valid, y, 0), np.where(valid, x, 0)
        valid &= mask[y, x]
        peaks = []
        for idx in group:
            field = np.asarray(read_second(targets[idx]))
            if field.shape != mask.shape or not np.isfinite(field[mask]).all():
                raise ValueError("Missing or invalid second-pass values in mask")
            peaks.append(np.where(valid, field[y, x], -np.inf).max(axis=1))
        peaks = np.stack(peaks, axis=1)
        own = peaks[np.arange(len(rows)), np.searchsorted(group, ids[rows]), None]
        tied = (peaks == own).sum(axis=1)
        out[rows, 0] = (peaks <= own).all(axis=1) / tied
        out[rows, 1] = ((peaks < own).sum(axis=1) + .5 * (tied - 1)) / (len(group)-1)
    return out
