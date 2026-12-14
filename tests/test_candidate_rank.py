import numpy as np
from dual_queue.candidates import average_precision, r_precision, paired_ap_draws


def test_weighted_thresholds_and_ties():
    y = np.array([1, 0, 1, 0])
    x = np.array([2., 1., 1., 0.])
    w = np.array([1., 3., 2., 4.])
    assert np.isclose(average_precision(y, x), (1. + 2./3.)/2.)
    assert np.isclose(average_precision(y, x, w), (1. + 2.*.5)/3.)
    assert np.isclose(r_precision(y, x), .75)
    assert np.isclose(average_precision(y, x*0, w), .3)
    assert np.isclose(average_precision(y[::-1], x[::-1], w[::-1]), 2./3.)
    draws = average_precision(y, x, np.array([w, w*(1-y), w*y]))
    np.testing.assert_allclose(draws, [2./3., np.nan, 1.])


def test_paired_replay_preserves_block_and_fit_links():
    # Site zero and one are tied negatives/positives from one block.
    # The fifth block has no site but must still enter the sampling frame.
    y = np.array([0, 1, 1, 0, 0])
    ids = np.array([0, 0, 1, 2, 3])
    w = np.array([1., 1., 2., 2., 2.])
    estimates = np.array([[[1, 1, 2, 3, 4], [1, 1, 5, 2, 1]],
                          [[2, 1, 3, 1, 5], [1, 2, 2, 1, 3]]])
    rng = np.random.default_rng(42)
    freq = np.column_stack([rng.multinomial(n, [1/n]*n, 41) for n in (2, 3)])
    expect = []
    for draw in freq:
        weights = (draw*w)[ids]
        diffs = [average_precision(y, a[1], weights) - average_precision(y, a[0], weights)
                 for a in estimates]
        expect.append(np.mean(diffs)*100)
    actual = paired_ap_draws(y, estimates, ids, w, seed=42, draws=41, batch_size=7)
    np.testing.assert_allclose(actual, expect, atol=1e-12)
    reverse = paired_ap_draws(y, estimates[:, ::-1], ids, w, seed=42, draws=41)
    np.testing.assert_allclose(actual, -reverse, atol=1e-12)


def test_excluding_substitute_peaks_precedes_matching():
    from dual_queue.qualification import exclusive_matches
    # Both of the first two marks could match the original. The second also
    # has a substitute exactly at the inclusive 6-px boundary.
    first = [[0,0], [0,10], [40,2]]
    original = [[0,5], [40,2]]
    assert exclusive_matches(first, original, [[], [[0,16]]]) == 2
    assert exclusive_matches(first, original, [[[0,5]]]) == 1
    assert exclusive_matches(first, [], [[]]) == 0
