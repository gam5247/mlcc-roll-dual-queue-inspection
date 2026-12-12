import numpy as np
from dual_queue.candidates import average_precision, r_precision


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
