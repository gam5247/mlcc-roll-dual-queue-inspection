from pathlib import Path

import numpy as np
import pytest

from dual_queue.block_rank import block_rank


def test_public_strip_summaries(monkeypatch, tmp_path):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "examples"))
    from reproduce_block_rank import figure_data, fixed_block_contrasts
    from reproduce_table_iv import DATA, occupancy, read_counts

    result = figure_data()
    _, changes = fixed_block_contrasts()
    # The simultaneous limits exclude zero for all four fixed-block contrasts.
    assert all(changes[m, "A2"][5] > 0 for m in result)
    np.testing.assert_allclose(changes["EfficientAD-S", "A2"][5:7], [.510293,5.869915],atol=1e-5)
    for model in result:
        np.testing.assert_allclose(changes[model, "A2"][:5], result[model]["all_blocks"])
    expected = {"INP-Former": [4.4, 2.6, 6.1], "PatchCore": [5.4, 3.8, 7.1],
                "EfficientAD-S": [3.2, 1.3, 5.1], "Dinomaly": [5.8, 4.3, 7.1]}
    for model, interval in expected.items():
        np.testing.assert_array_equal(result[model]["all_blocks"][2:].round(1), interval)
    counts = read_counts()
    totals = occupancy(counts)
    np.testing.assert_array_equal(totals["PatchCore", "A4"], [747, 601, 569, 203, 7])
    source = DATA.with_name("occupancy_by_strip.csv").read_text(encoding="utf-8")
    bad = tmp_path / "broken.csv"
    bad.write_text(source + source.splitlines()[1] + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate"):
        occupancy(counts, bad)
    counts["PatchCore"]["A4"][0, 1] += 1
    with pytest.raises(ValueError, match="disagree"):
        occupancy(counts)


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
