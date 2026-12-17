"""Unit and end-to-end tests of the reference implementation (equation numbers follow the manuscript)."""
import json
import os
import subprocess
import sys

import cv2
import numpy as np
import pytest
import torch

from dual_queue.allocation import (exact_budget_queue, fixed_cut_queue, fixed_cut_threshold, local_maxima,
                                   match_sites, merge_queues, peak_table, submit, tail_sum)
from dual_queue.local_feature import LightweightEncoder, local_feature_scores
from dual_queue.pixel_residual import (PixelResidualScorer, TailCalibration, area_residual, signed_residual,
                                       site_scale)
from dual_queue.public_eval import (ImagePeaks, bootstrap_difference, calibrated_cut, cap_cut, dog, dpub_maps,
                                    DPubScorer, evaluate, image_peaks, lattice_basis, lattice_shifts,
                                    realized_rate, repeat_bank)
from dual_queue.qualification import (LADDER, delta_r, isotonic_increasing, kappa50, max_matching, refire_rate,
                                      rho_sharp, transplant, wrong_object_partners)
from dual_queue.registration import (BlockRecord, RepeatBankIndex, estimate_translation, register_block,
                                     translate)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def rows(*items):
    """Peak table rows (value, block, y, x)."""
    return np.array(items, np.float64).reshape(-1, 4)


# ------------------------------------------------------------------------------------- tail transforms (Supplement S1b)
def test_tail_formulas_match_s1b():
    C = TailCalibration(np.array([1.0, 2.0, 3.0, 3.0, 4.0]))
    assert C.n == 5 and C.m == 4.0 and C.gap == pytest.approx(1.0)
    assert C.t1(4.0) == pytest.approx(np.log(6 / 2))            # one value >= 4, gamma = 1
    assert C.t1(3.0) == pytest.approx(-np.log(4 / 6))           # repeated values are counted
    assert C.t1(9.0) == pytest.approx(np.log(6)) == pytest.approx(C.cap)
    assert C.tstar(4.0) == pytest.approx(-np.log(1.5 / 6))
    assert C.tstar(5.0) == pytest.approx(np.log(6 / 0.5) + np.log(2.0))   # extension above m
    assert C.tstar(0.0) == pytest.approx(-np.log(5.5 / 6))


def test_tail_transforms_are_monotone_and_bounded():
    rng = np.random.default_rng(0)
    C = TailCalibration(rng.exponential(size=5000))
    v = np.linspace(-1, 30, 2000)
    t1, ts = C.t1(v), C.tstar(v)
    assert np.all(np.diff(t1) >= -1e-12) and np.all(np.diff(ts) >= -1e-12)
    assert t1.max() <= C.cap + 1e-12
    assert ts[-1] > C.cap                                       # T* keeps ranking beyond the maximum
    assert np.all(ts >= t1 - np.log(2) - 1e-12)
    const = TailCalibration(np.full(10, 2.0))
    assert const.gap == 1e-6


def test_count_ge_batched_equals_direct():
    rng = np.random.default_rng(1)
    C = TailCalibration(rng.normal(size=20000))
    q = rng.normal(size=(30, 300))
    direct = C.n - np.searchsorted(C.sorted, q, side="left")
    assert np.array_equal(C.count_ge(q), direct)


def test_d_score_sum_and_mask():
    rng = np.random.default_rng(2)
    sc = PixelResidualScorer().fit([rng.exponential(size=(20, 20)) for _ in range(5)],
                                   [rng.exponential(size=(20, 20)) for _ in range(5)])
    R = rng.exponential(size=(3, 20, 20))
    D = sc.score(R, R)
    assert D.max() <= sc.C_U.cap + 1e-6
    mask = np.zeros((20, 20), bool)
    mask[5:15, 5:15] = True
    Dm = sc.score(R, R, mask)
    assert np.allclose(Dm[:, mask], D[:, mask], atol=1e-6) and np.all(Dm[:, ~mask] == 0)
    C_I = TailCalibration(rng.exponential(size=1000))
    S = tail_sum(D[0], R[0], C_I)
    assert np.allclose(S, D[0] + C_I.t1(R[0]), atol=1e-5)    # archived tail sum (README)


# ------------------------------------------------------------------------------------- residual branches (Eq. (1) and Supplement S1)
def test_residual_area_branch_and_site_scale():
    bank = np.full((6, 41, 41), 100.0, np.float32)
    bank[0, 3, 3] = 255                                          # one defective repeat does not move the median
    x = np.full((41, 41), 100.0, np.float32)
    x[19:22, 19:22] = 0.0                                        # fully dark 3 x 3 spot on level L_c = 100
    e = signed_residual(x, bank)
    assert e[3, 3] == 0 and e[20, 20] == -100
    a = area_residual(e, L_c=100.0)
    assert 7.5 < abs(a[20, 20]) < 9.0                            # approximately the 9-px optical-equivalent area
    z = np.zeros((8, 4, 4), np.float32)
    assert np.all(site_scale(z, 0.6) == 0.6)                     # floor eps_e
    z = np.arange(8, dtype=np.float32)[:, None, None] * np.ones((1, 4, 4), np.float32)
    assert site_scale(z, 0.0)[0, 0] == pytest.approx(1.4826 * 2.0)


# ------------------------------------------------------------------------------------- registration and bank (1)
def test_subpixel_registration_recovers_shift():
    rng = np.random.default_rng(3)
    base = cv2.GaussianBlur(rng.normal(size=(120, 60)).astype(np.float32), (0, 0), 1.2) * 40 + 120
    moved = translate(base, 0.37, -0.21)
    dy, dx = estimate_translation(base, moved)
    assert abs(dy - 0.37) < 0.05 and abs(dx + 0.21) < 0.05
    back, _ = register_block(moved, base)
    assert np.abs(back - base)[10:-10, 10:-10].mean() < 0.1 * np.abs(moved - base)[10:-10, 10:-10].mean()


def test_bank_signed_order_quarter_period_and_skip():
    P = 100.0
    recs = [BlockRecord(k, 0, 0, k, 50 + k * P, 10.0) for k in range(12)]
    recs[7] = BlockRecord(7, 0, 0, 7, 50 + 7 * P + 30.0, 10.0)   # off by more than a quarter period
    recs[3] = BlockRecord(3, 0, 0, 3, 50 + 3 * P, 10.0, valid=False)
    idx = RepeatBankIndex(recs, P)
    # +1, -1, (+2 off by 30 px), (-2 invalid), +3, -3, +4, -4
    assert idx.bank(5) == [6, 4, 8, 2, 9, 1]
    assert idx.bank(0) is None                                   # only +1..+4 exist: fewer than six repeats
    other = BlockRecord(12, 0, 1, 5, 50 + 5 * P, 90.0)
    idx2 = RepeatBankIndex(recs + [other], P)
    assert 12 not in (idx2.bank(5) or [])                        # other column groups never enter the bank


# ------------------------------------------------------------------------------------- peaks and suppression (Section IV-D; archived merge in README)
def test_local_maxima_plateau_tie_break_and_order():
    m = np.full((30, 30), -1.0, np.float32)
    m += np.linspace(0, 0.5, 30, dtype=np.float32)[None, :] * 0   # flat background; excluded by the floor below
    m[5:7, 5:7] = 3.0                                            # 2 x 2 plateau -> first row-major pixel
    m[8, 9] = 2.0                                                # inside the 9 x 9 window of the plateau
    m[20, 20] = 3.0
    m[25, 3] = 1.0
    p = local_maxima(m, floor=0.0)
    assert p[:, 1:].tolist() == [[5, 5], [20, 20], [25, 3]]
    mask = np.ones_like(m, bool)
    mask[5, 5] = False
    p2 = local_maxima(m, mask, floor=0.0)
    assert [5, 6] in p2[:, 1:].tolist()                          # mask removes the first plateau pixel
    flat = local_maxima(np.zeros((12, 12), np.float32))
    assert flat[:, 1:].tolist() == [[0, 0]]                      # one flat 8-connected plateau -> one mark
    m2 = np.where(m > 0, m, 0).astype(np.float32)
    t = peak_table({3: m2, 1: m2})
    t = t[t[:, 0] > 0]
    assert t[:, 1].tolist() == [1, 1, 3, 3, 1, 3]               # ties: value, then block, row, column
    assert t[:2, 2:].tolist() == [[5, 5], [20, 20]]


def test_merge_zero_weight_guard_and_quota_order():
    q1 = rows([9, 0, 10, 10], [8, 0, 30, 10], [7, 0, 50, 10], [6, 0, 70, 10])
    q2 = rows([5, 1, 10, 10], [4, 1, 30, 10])
    m, used, _ = merge_queues([q1, q2], (1.0, 0.0))
    assert used == [4, 0] and len(m) == 4                        # w_j = 0 => empty queue
    m, used, _ = merge_queues([q1, q2], (0.75, 0.25))
    assert m[:, 0].tolist() == [9, 8, 7, 5, 6, 4]                # (a+1)/w ties broken by queue index
    m, used, _ = merge_queues([q1, q2], (0.5, 0.5))
    assert m[:, 0].tolist() == [9, 5, 8, 4, 7, 6]                # exhausted queue 2 leaves the rotation
    assert submit(q1, None).shape == (0, 4)


def test_merge_radius_exact_vs_pooled_including_diagonal_same_queue():
    q1 = rows([9, 0, 10, 10], [8, 0, 15, 15], [7, 1, 15, 15])    # (15,15) is 7.07 px from (10,10)
    q2 = rows([6, 0, 10, 10], [5, 0, 13, 14], [4, 0, 40, 40])
    m0, _, rej0 = merge_queues([q1, q2], (0.5, 0.5), radius=0)
    assert rej0 == 1 and len(m0) == 5                            # only the identical coordinate is rejected
    m8, _, rej8 = merge_queues([q1, q2], (0.5, 0.5), radius=8)
    # q2's two candidates within 8 px of (10, 10) are rejected without using quota (a_2 counts accepted marks),
    # then the diagonal same-queue neighbor (15, 15) of queue 1 is suppressed as well.
    assert m8[:, 0].tolist() == [9, 4, 7] and rej8 == 3
    assert [1, 15, 15] in m8[:, 1:].tolist()                     # other blocks are never suppressed


def test_fixed_cut_vs_exact_budget_modes():
    cal = rows(*[[10 - k, 0, 10 * k, 5] for k in range(10)])
    assert fixed_cut_threshold(cal, 0.5, 8.0, 1.0) == 6.0        # index floor(0.5 * 8 * 1) = 4
    assert fixed_cut_threshold(cal, 0.0, 8.0, 1.0) is None
    assert fixed_cut_threshold(cal, 1.0, 100.0, 1.0) == -np.inf
    ev1 = rows([9, 0, 10, 10], [8.5, 0, 12, 12], [8, 0, 40, 40], [7, 0, 60, 60], [5, 0, 80, 80])
    ev2 = rows([9, 0, 11, 11], [6.5, 0, 90, 90])
    marks, th = fixed_cut_queue([ev1, ev2], [cal, cal], (0.5, 0.5), 8.0, 1.0, radius=8)
    assert th == [6.0, 6.0]
    assert marks[:, 0].tolist() == [9, 6.5, 8, 7]                # 8.5 and q2's 9 are rejected, not refilled
    exact = exact_budget_queue([ev1, ev2], (0.5, 0.5), 5.0, 1.0, radius=8)
    assert exact[:, 0].tolist() == [9, 6.5, 8, 7, 5]             # uncut lists until K = floor(5 * 1) marks
    exact3 = exact_budget_queue([ev1, ev2], (0.5, 0.5), 3.0, 1.0, radius=8)
    assert len(exact3) == 3


def test_greedy_site_matching_in_rank_order():
    marks = rows([9, 0, 10, 10], [8, 0, 13, 10], [7, 2, 0, 0])
    sites = [(0, 11.0, 10.0), (0, 18.0, 10.0), (0, 40.0, 40.0), (2, 9.0, 0.0)]
    hit = match_sites(marks, sites)
    assert hit.tolist() == [True, True, False, False]            # 8 px radius, one site per mark


# ------------------------------------------------------------------------------------- repeat-scan and P1 checks (Eqs. (4)-(6), Supplements S2 and S3b)
def test_one_to_one_original_and_substitute_matching():
    p = np.array([[0, 0], [0, 5]])
    assert max_matching(p, np.array([[0, 3]])) == 1              # one-to-one, not "any neighbor"
    p = np.array([[0, 0], [0, 6]])
    q = np.array([[0, 3], [0, -4]])
    assert max_matching(p, q) == 2                               # a greedy first-come match would give 1
    assert max_matching(p, np.array([[0, 13]])) == 0
    rate, num, den = refire_rate([p, np.empty((0, 2))], [q, np.array([[1, 1]])])
    assert (num, den) == (2, 2) and rate == 1.0                  # pairs without first marks are skipped
    partners = wrong_object_partners([0, 1, 2, 3], ["a", "a", "a", "b"])
    assert partners == [1, 2, 0, None]
    v = delta_r([p, p, p, p], [q, np.array([[50, 50]]), np.array([[50, 50]]), q], partners)
    assert v["pairs"] == 3 and v["R_same"] == pytest.approx(2 / 6) and v["R_wrong"] == pytest.approx(2 / 6)


def test_sharp_to_soft_mark_density_ratio():
    energy = {g: float(g) for g in range(10)}
    marks = {g: (6 if g >= 8 else 2 if g <= 1 else 1) for g in range(10)}
    area = {g: 1.0 for g in range(10)}
    r = rho_sharp(energy, marks, area)
    assert r["groups_per_quintile"] == 2 and r["rho_sharp"] == pytest.approx(3.0)


def test_transplant_fixed_point_counts():
    x = np.array([2304, 2305, 65534, 1, 4096, 4096], dtype=np.uint16)
    change = np.array([1/128, 1/128, 1, -1, 0.125, -0.125])
    np.testing.assert_array_equal(transplant(x, change, 0), x)
    result = transplant(x, change, 0.5)
    assert result.dtype == np.uint16
    np.testing.assert_array_equal(result, [2304, 2306, 65535, 0, 4104, 4088])
    with pytest.raises(ValueError):
        transplant(x, change, 1, scale=0)


def test_p1_transplant_and_isotonic_half_recovery_contrast():
    x = np.full((5, 5), 250.0)
    s = np.zeros((5, 5)); s[2, 2] = 20.0; s[0, 0] = -0.6
    assert transplant(x, s, 1.0, scale=1, max_val=255)[2, 2] == 255
    assert transplant(x, s, 0.5, scale=1, max_val=255)[0, 0] == 250
    assert kappa50(LADDER, [0, 0.25, 1, 1]) == pytest.approx(0.25 + 0.25 / 3)
    assert isotonic_increasing([0, 0.6, 0.4, 1]).tolist() == pytest.approx([0, 0.5, 0.5, 1])
    assert kappa50(LADDER, [0, 0.6, 0.4, 1]) == pytest.approx(0.25)
    assert kappa50(LADDER, [0, 0.1, 0.2, 0.3]) is None


# ------------------------------------------------------------------------------------- LF (Supplement S1)
def test_local_feature_score_shape_zero_and_defect_location():
    torch.manual_seed(0)
    rng = np.random.default_rng(4)
    yy, xx = np.mgrid[0:96, 0:48]
    base = (120 + 50 * np.cos(2 * np.pi * yy / 8) * np.cos(2 * np.pi * xx / 8)).astype(np.float32)
    bank = np.stack([base + rng.normal(0, 0.5, base.shape).astype(np.float32) for _ in range(6)])
    enc = LightweightEncoder()
    lam0 = local_feature_scores(enc, base[None], bank[None])
    assert lam0.shape == (1, 96, 48)
    same = local_feature_scores(enc, bank[:1], bank[None])
    assert float(np.abs(same).max()) < 1e-3                       # a repeat that is in the bank scores zero
    x = base.copy()
    x[44:52, 20:28] = 20.0
    lam = local_feature_scores(enc, x[None], bank[None])[0]
    y, xpk = np.unravel_index(np.argmax(lam), lam.shape)
    assert abs(y - 48) <= 8 and abs(xpk - 24) <= 8 and lam.max() > 5 * lam0.max()


# ------------------------------------------------------------------------------------- public evaluation
def _grid_image(rng, spot=None):
    yy, xx = np.mgrid[0:160, 0:160]
    img = 128 + 60 * np.cos(2 * np.pi * yy / 11.0) * np.cos(2 * np.pi * xx / 11.0) + rng.normal(0, 2, (160, 160))
    if spot is not None:
        img -= 70 * np.exp(-((yy - spot[0]) ** 2 + (xx - spot[1]) ** 2) / 4.0)
    return np.clip(img, 0, 255).astype(np.float32)


def test_public_dpub_dog_and_realized_rate_caps():
    rng = np.random.default_rng(5)
    basis = lattice_basis(_grid_image(rng))
    # cos(y) cos(x) repeats along the two diagonals with length 11 / sqrt(2)
    assert basis is not None
    assert np.linalg.norm(basis[0]) == pytest.approx(11 / np.sqrt(2), abs=0.3)
    shifts = lattice_shifts(basis)

    def maps(img):
        return dpub_maps(img, repeat_bank(img, shifts))

    cal = [maps(_grid_image(rng)) for _ in range(3)]
    scorer = DPubScorer().fit(cal)
    valid = np.zeros((160, 160), bool)
    valid[40:120, 40:120] = True                                 # keep the in-frame repeat region
    normal_cal = [image_peaks(scorer.score(m), valid=valid) for m in cal]
    normal_test = [image_peaks(scorer.score(maps(_grid_image(rng))), valid=valid) for _ in range(3)]
    defect, dog_defect = [], []
    for k in range(4):
        c = (60 + 10 * k, 70 + 7 * k)
        img = _grid_image(rng, c)
        gt = np.zeros((160, 160), np.uint8)
        cv2.circle(gt, (c[1], c[0]), 6, 1, -1)                   # annotation covers the visible spot
        defect.append(image_peaks(scorer.score(maps(img)), gt, stratum="s%d" % (k % 2), valid=valid))
        dog_defect.append(image_peaks(dog(img), gt, stratum="s%d" % (k % 2), valid=valid))
    res = evaluate(normal_cal, normal_test, defect, budget=32.0, caps=(32.0, 16.0))
    assert res["calibrated"]["hits"] == 4 and res["calibrated"]["components"] == 4
    for cap in (32, 16):
        assert res["cap%d" % cap]["realized_marks_per_mp"] <= cap + 1e-9
    th = calibrated_cut(normal_cal, 32.0)
    assert realized_rate(normal_test, th) >= 0 and cap_cut(normal_test, 1e9) == -np.inf
    found = [np.ones(1, bool)] * 4
    none = [np.zeros(1, bool)] * 4
    bd = bootstrap_difference(found, none, [p.stratum for p in defect], n_boot=200)
    assert bd["diff_pp"] == 100.0 and bd["lo"] == 100.0
    yy, xx = np.mgrid[0:64, 0:64]
    flat = (120 - 60 * np.exp(-((yy - 30) ** 2 + (xx - 41) ** 2) / 2.0)).astype(np.float32)
    d = dog(flat)
    assert np.unravel_index(np.argmax(d), d.shape) == (30, 41)   # |G_1 - G_3| peaks on a point defect


# ------------------------------------------------------------------------------------- end to end
def test_demo_runs_end_to_end(tmp_path):
    out = tmp_path / "summary.json"
    proc = subprocess.run([sys.executable, os.path.join(ROOT, "examples", "demo_synthetic_roll.py"), "--json",
                           str(out)], capture_output=True, text=True, timeout=600)
    assert proc.returncode == 0, proc.stderr
    s = json.loads(out.read_text())
    assert s["Q1"]["shared_donors"] == 0 and s["Q1"]["pairs"] > 0
    assert set(s["lists"]) == {"D", "LF", "D+LF (tail sum)", "D || LF, r=0", "D || LF, r=8"}
    K = {v["exact_budget_marks"] for v in s["lists"].values()}
    assert len(K) == 1 and abs(K.pop() - s["budget_marks_per_mp"] * s["evaluation_mp"]) < 1.5   # K = floor(B S)
    assert s["lists"]["D || LF, r=8"]["fixed_cut_marks"] <= s["lists"]["D || LF, r=0"]["fixed_cut_marks"]
    b = s["bank_check"]
    assert b["same_column"]["wall_hit"] > b["other_column"]["wall_hit"]
    assert b["same_column"]["P1_hits_half_contrast"] > b["other_column"]["P1_hits_half_contrast"]


def test_public_script_on_synthetic_mvtec_layout(tmp_path):
    rng = np.random.default_rng(6)
    root = tmp_path / "data" / "grid"
    for sub in ("train/good", "test/good", "test/spot", "ground_truth/spot"):
        (root / sub).mkdir(parents=True)
    for k in range(4):
        cv2.imwrite(str(root / "train/good" / f"{k:03d}.png"), _grid_image(rng).astype(np.uint8))
        cv2.imwrite(str(root / "test/good" / f"{k:03d}.png"), _grid_image(rng).astype(np.uint8))
        c = (50 + 15 * k, 60 + 12 * k)
        cv2.imwrite(str(root / "test/spot" / f"{k:03d}.png"), _grid_image(rng, c).astype(np.uint8))
        gt = np.zeros((160, 160), np.uint8)
        cv2.circle(gt, (c[1], c[0]), 6, 255, -1)
        cv2.imwrite(str(root / "ground_truth/spot" / f"{k:03d}_mask.png"), gt)
    out = tmp_path / "public.json"
    proc = subprocess.run([sys.executable, os.path.join(ROOT, "examples", "public_tail_summation.py"), "--root",
                           str(tmp_path / "data"), "--n-cal", "3", "--boot", "100", "--json", str(out)],
                          capture_output=True, text=True, timeout=600)
    assert proc.returncode == 0, proc.stderr
    s = json.loads(out.read_text())
    assert s["results"]["D_pub"]["calibrated"]["components"] == 4
    assert s["results"]["D_pub"]["calibrated"]["hits"] >= 3
    assert s["results"]["D_pub"]["cap16"]["realized_marks_per_mp"] <= 16
    assert s["bootstrap_resamples"] == 100 and s["calibration_images"] == 3


def _load_public_script():
    import importlib.util
    spec = importlib.util.spec_from_file_location("public_tail_summation",
                                                  os.path.join(ROOT, "examples", "public_tail_summation.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_public_script_external_map_names_do_not_collide(tmp_path):
    mod = _load_public_script()
    base = tmp_path / "data" / "grid"
    maps = tmp_path / "maps"
    train0, test0, crack0 = (str(base / "train/good/000.png"), str(base / "test/good/000.png"),
                             str(base / "test/crack/000.png"))
    em = mod.ExternalMaps(str(maps), str(base))
    (maps / "train/good").mkdir(parents=True)
    np.save(maps / "train/good/000.npy", np.zeros((4, 4), np.float32))     # mirror form
    np.save(maps / "test_good_000.npy", np.ones((4, 4), np.float32))       # flat form
    np.save(maps / "crack_000.npy", np.full((4, 4), 2, np.float32))        # old form, unique for defects
    assert em.load(train0, (4, 4)).max() == 0 and em.load(test0, (4, 4)).min() == 1
    assert em.load(crack0, (4, 4)).min() == 2
    np.save(maps / "train_good_000.npy", np.zeros((4, 4), np.float32))
    with pytest.raises(ValueError, match="several external maps"):          # mirror and flat both present
        em.path(train0)
    with pytest.raises(ValueError, match="shape"):
        em.load(test0, (5, 4))
    legacy_only = tmp_path / "legacy"
    legacy_only.mkdir()
    np.save(legacy_only / "good_000.npy", np.zeros((4, 4), np.float32))    # old name shared by train and test
    with pytest.raises(FileNotFoundError, match="shared by train/good and test/good"):
        mod.ExternalMaps(str(legacy_only), str(base)).path(test0)


def test_public_script_with_external_maps_end_to_end(tmp_path):
    rng = np.random.default_rng(7)
    root = tmp_path / "data" / "grid"
    maps = tmp_path / "maps"
    for sub in ("train/good", "test/good", "test/spot", "ground_truth/spot"):
        (root / sub).mkdir(parents=True)
        (maps / sub).mkdir(parents=True)
    yy, xx = np.mgrid[0:160, 0:160]
    for k in range(4):
        for sub in ("train/good", "test/good"):
            cv2.imwrite(str(root / sub / f"{k:03d}.png"), _grid_image(rng).astype(np.uint8))
            np.save(maps / sub / f"{k:03d}.npy", rng.normal(0, 1, (160, 160)).astype(np.float32))
        c = (50 + 15 * k, 60 + 12 * k)
        cv2.imwrite(str(root / "test/spot" / f"{k:03d}.png"), _grid_image(rng, c).astype(np.uint8))
        gt = np.zeros((160, 160), np.uint8)
        cv2.circle(gt, (c[1], c[0]), 6, 255, -1)
        cv2.imwrite(str(root / "ground_truth/spot" / f"{k:03d}_mask.png"), gt)
        spot = rng.normal(0, 1, (160, 160)) + 20 * np.exp(-((yy - c[0]) ** 2 + (xx - c[1]) ** 2) / 8.0)
        np.save(maps / "test/spot" / f"{k:03d}.npy", spot.astype(np.float32))
    out = tmp_path / "public.json"
    proc = subprocess.run([sys.executable, os.path.join(ROOT, "examples", "public_tail_summation.py"), "--root",
                           str(tmp_path / "data"), "--n-cal", "3", "--boot", "50", "--external-maps", str(maps),
                           "--json", str(out)], capture_output=True, text=True, timeout=600)
    assert proc.returncode == 0, proc.stderr
    s = json.loads(out.read_text())
    assert set(s["results"]) == {"D_pub", "DoG", "EXT", "D_pub+EXT", "DoG+EXT"}
    assert s["results"]["EXT"]["calibrated"]["hits"] == 4
    # Independently form the two empirical tails on the calibration images.
    cal_keys = s["calibration_image_list"]
    def raw_dog(key):
        return dog(cv2.imread(str(root / (key + ".png")), cv2.IMREAD_GRAYSCALE).astype(np.float32))

    dog_tail = TailCalibration(np.concatenate([raw_dog(k).ravel() for k in cal_keys]))
    ext_tail = TailCalibration(np.concatenate([np.load(maps / (k + ".npy")).ravel() for k in cal_keys]))

    def combined_peaks(key, mask=None):
        fused = dog_tail.t1(raw_dog(key)).astype(np.float32) + ext_tail.t1(np.load(maps / (key + ".npy"))).astype(np.float32)
        return image_peaks(fused, mask)

    cal = [combined_peaks(k) for k in cal_keys]
    good = [combined_peaks(f"test/good/{k:03d}") for k in range(4)]
    defects = [combined_peaks(f"test/spot/{k:03d}", cv2.imread(str(root / f"ground_truth/spot/{k:03d}_mask.png"), 0))
               for k in range(4)]
    expected = evaluate(cal, good, defects)
    assert {name: result["hits"] for name, result in s["results"]["DoG+EXT"].items()} == {
        name: result["hits"] for name, result in expected.items()
    }
    assert s["results"]["DoG+EXT"]["cap16"]["realized_marks_per_mp"] <= 16
    assert any(k.startswith("D_pub+EXT - DoG+EXT") for k in s["paired_differences_pp"])
    assert all(k.startswith("D_pub+EXT - ") for k in s["paired_differences_pp"])
