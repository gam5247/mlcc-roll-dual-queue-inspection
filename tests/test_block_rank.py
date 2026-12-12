import numpy as np
import pytest

from dual_queue.block_rank import block_rank


def test_ties_edges_and_interleaved_tracks():
    # Three blocks in one track, two in another. Ignore the missing corner.
    keys = [(0, 0, 1), (1, 0, 1), (0, 0, 2), (1, 0, 2), (0, 0, 3)]
    mask = np.ones((4, 4), bool)
    mask[1, 0] = False
    raw = {k: np.zeros(mask.shape) for k in keys}
    raw[keys[0]][0, 1] = 3
    raw[keys[2]][0, 0] = 3
    raw[keys[4]][1, 0] = 20
    raw[keys[4]][1, 1] = 20  # outside the disk of radius 1 at (0,0)
    raw[keys[3]][3, 3] = 2
    queries = [[1, 2, 0, 0], [5, 4, 0, 0], [5, 3, 3, 3], [4, 1, 0, 0]]
    v = block_rank(keys, queries, raw.__getitem__, mask, 1)
    np.testing.assert_allclose(v, [[.5, .75], [0, 0], [1, 1], [.5, .5]])
    assert block_rank(keys, queries[:1], raw.__getitem__, mask, 0)[0, 0] == 1
    with pytest.raises(ValueError):
        block_rank(keys, [[99, 1, 1, 0]], raw.__getitem__, mask, 2)
    with pytest.raises(ValueError):
        block_rank(keys[:1], [[0, 0, 1, 1]], raw.__getitem__, mask, 2)
