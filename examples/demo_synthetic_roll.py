"""End-to-end demo of dual-queue same-scan inspection on a synthetic periodic line-scan roll.

Example of the pixel and feature branches (Sections IV and V).
For the learned-map comparison in Algorithm 1 see dual_queue.same_column.
  1. render a synthetic strip with column-group optics, wrap-around and seeded wall spots and touching marks;
  2. register blocks per column group, scale them to L_c and build the six-repeat same-column bank (Eq. (1));
  3. compute D (Eqs. (7)-(10)) and LF (Eq. (11)) with calibration on random unlabeled blocks;
  4. build review lists at a fixed budget: D, LF, the tail sum D+LF (Supplement S5a) and D || LF with exact
     (r = 0) and pooled 8-px (r = 8) merging (Supplement S5a), in fixed-cut and exact-budget modes;
  5. compare recurrence on original and substitute blocks with disjoint repeat donors
     (Eqs. (4)-(5)), Q2 column balance (Supplement S5d) and a P1 transplanted contrast ladder (Eq. (6));
  6. repeat D with a bank taken from other sensor-column groups.

Default runs use a lightweight seeded random encoder for LF so the demo finishes in seconds on a CPU;
pass --use-wrn for the frozen ImageNet Wide-ResNet-50-2 encoder of the manuscript (torchvision fetches
the weights on first use). All numbers come from synthetic data and say nothing about production rolls.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time

import numpy as np
import torch

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

from dual_queue.allocation import (exact_budget_queue, fixed_cut_queue, fixed_cut_threshold,  # noqa: E402
                                   local_maxima, match_sites, merge_queues, peak_table, tail_sum)
from dual_queue.local_feature import LightweightEncoder, WideResNetEncoder, local_feature_scores  # noqa: E402
from dual_queue.pixel_residual import PixelResidualScorer, TailCalibration  # noqa: E402
from dual_queue.qualification import (LADDER, delta_r, disjoint_donor_rule, edge_gradient_energy,  # noqa: E402
                                      kappa50, rho_sharp, transplant, wrong_object_partners)
from dual_queue.registration import RepeatBankIndex, register_group, signed_offsets  # noqa: E402
from dual_queue.synthetic import make_synthetic_roll  # noqa: E402

#: review lists: name -> (queue maps, weights w_j, merge radius r)
METHODS = {
    "D": (("D",), (1.0,), 0),
    "LF": (("LF",), (1.0,), 0),
    "D+LF (tail sum)": (("S",), (1.0,), 0),
    "D || LF, r=0": (("D", "LF"), (0.5, 0.5), 0),
    "D || LF, r=8": (("D", "LF"), (0.5, 0.5), 8),
}


class PixelQueue:
    """D for one choice of repeat bank: residuals, per-group MAD scales and tail calibration."""

    def __init__(self, X, L, recs, inner):
        self.X, self.L, self.recs, self.inner = X, L, recs, inner
        self.scorer = PixelResidualScorer()
        self.scales = {}

    def _key(self, i):
        return self.recs[i].strip, self.recs[i].group

    def residuals(self, ids, banks, images=None):
        out = [self.scorer.residuals(self.X[i] if images is None else images[k], self._bank(i, b), self.L[i])
               for k, (i, b) in enumerate(zip(ids, banks))]
        return np.stack([o[0] for o in out]), np.stack([o[1] for o in out])

    def _bank(self, i, b):
        # Repeats from other column groups are brought to the level L of block i's own group.
        return self.X[b] * (self.L[i] / self.L[b])[:, None, None]

    def fit(self, ids, banks, cal):
        e, a = self.residuals(ids, banks)
        for key in sorted({self._key(i) for i in ids}):
            ks = [k for k, i in enumerate(ids) if self._key(i) == key]
            self.scales[key] = self.scorer.group_scales(e[ks], a[ks])
        pos = {i: k for k, i in enumerate(ids)}
        rp, ra = self.ratios(ids, e, a)
        self.scorer.fit([rp[pos[i]] for i in cal], [ra[pos[i]] for i in cal], self.inner)
        return self.scorer.score(rp, ra, self.inner)

    def ratios(self, ids, e, a):
        sp = np.stack([self.scales[self._key(i)][0] for i in ids])
        sa = np.stack([self.scales[self._key(i)][1] for i in ids])
        return self.scorer.branches(e, a, sp, sa)

    def score(self, ids, banks, images=None):
        e, a = self.residuals(ids, banks, images)
        return self.scorer.score(*self.ratios(ids, e, a), mask=self.inner)


def other_column_bank(recs, by_go, i, n=6, allowed=None):
    """Bank from the nearest other column groups at (or next to) the same ordinal; distance ablation analogue."""
    g, k = recs[i].group, recs[i].ordinal
    groups = sorted({r.group for r in recs} - {g}, key=lambda h: (abs(h - g), -(h - g)))
    out = []
    for h in groups:
        for d in (0,) + signed_offsets(12):
            j = by_go.get((h, k + d))
            if j is not None and (allowed is None or allowed(recs[j])):
                out.append(j)
                break
        if len(out) == n:
            return out
    return None


def queue_marks(maps, qs, w, r, cal_tab, budget, s_cal, slot):
    """Fixed-cut review list of a single block given its score maps (used for re-scan pairs)."""
    lists = []
    for q, wq in zip(qs, w):
        th = fixed_cut_threshold(cal_tab[q], wq, budget, s_cal)
        p = local_maxima(maps[q][slot], None)
        rows = np.column_stack([p[:, 0], np.full(len(p), slot), p[:, 1:]]) if len(p) else np.empty((0, 4))
        lists.append(rows[:0] if th is None else rows[rows[:, 0] > th])
    m, _, _ = merge_queues(lists, w, r)
    return m[:, 2:4]


def run(seed: int = 0, budget: float = 64.0, use_wrn: bool = False, verbose: bool = True) -> dict:
    t0 = time.perf_counter()
    torch.set_num_threads(max(1, min(4, os.cpu_count() or 1)))
    roll = make_synthetic_roll(seed=seed)
    recs, inner = roll.records, roll.inner_mask
    n_inner = int(inner.sum())

    # ---------------------------------------- registration and level scaling per column group (Section IV-A)
    X = np.zeros((len(recs),) + roll.crop_shape, np.float32)
    L = np.zeros(len(recs), np.float64)
    groups = sorted({(r.strip, r.group) for r in recs})
    for key in groups:
        members = [r.index for r in recs if (r.strip, r.group) == key]
        reg = register_group(np.stack([roll.crop(i) for i in members]), roll.metal_mask)
        X[members], L[members] = reg.X, reg.L_c
    index = RepeatBankIndex(recs, roll.period)
    by_go = {(r.group, r.ordinal): r.index for r in recs}
    banks = {r.index: index.bank(r.index) for r in recs}
    res_ids = [i for i, b in banks.items() if b is not None]
    pos = {i: k for k, i in enumerate(res_ids)}

    # Calibration: random unlabeled blocks from one revolution outside the wrap-around zone.
    rng = np.random.default_rng(seed + 1)
    one_rev = [i for i in res_ids if roll.n_wrap <= recs[i].ordinal < roll.n_physical]
    cal = sorted(rng.choice(one_rev, size=len(one_rev) // 3, replace=False).tolist())
    cal_set = set(cal)
    ev = [i for i in res_ids if i not in cal_set]
    s_cal, s_ev = len(cal) * n_inner / 1e6, len(ev) * n_inner / 1e6

    # ---------------------------------------- D (Eqs. (1) and (7)-(10)) and LF (Eq. (11))
    pq = PixelQueue(X, L, recs, inner)
    Dmap = pq.fit(res_ids, [banks[i] for i in res_ids], cal)
    enc = WideResNetEncoder() if use_wrn else LightweightEncoder()
    LFmap = local_feature_scores(enc, X[res_ids], np.stack([X[banks[i]] for i in res_ids]))
    C_lf = TailCalibration(np.concatenate([LFmap[pos[i]][inner] for i in cal]))
    maps = {"D": Dmap, "LF": LFmap, "S": tail_sum(Dmap, LFmap, C_lf)}

    def tables(mp, ids):
        return {n: peak_table({i: mp[n][pos[i]] for i in ids}, inner) for n in mp}

    cal_tab, ev_tab = tables(maps, cal), tables(maps, ev)
    wall = [s for s in roll.wall_sites if s[0] in set(ev)]
    touch = [s for s in roll.touch_sites if s[0] in set(ev)]

    out = {"blocks": len(recs), "residual_blocks": len(res_ids), "calibration_blocks": len(cal),
           "evaluation_blocks": len(ev), "evaluation_mp": round(s_ev, 3), "budget_marks_per_mp": budget,
           "wall_sites": len(wall), "touch_sites": len(touch), "lists": {}}
    fixed = {}
    for name, (qs, w, r) in METHODS.items():
        marks, _ = fixed_cut_queue([ev_tab[q] for q in qs], [cal_tab[q] for q in qs], w, budget, s_cal, r)
        exact = exact_budget_queue([ev_tab[q] for q in qs], w, budget, s_ev, r)
        fixed[name] = marks
        out["lists"][name] = {
            "fixed_cut_marks": len(marks), "realized_marks_per_mp": round(len(marks) / s_ev, 1),
            "wall_hit": int(match_sites(marks, wall).sum()), "touch_hit": int(match_sites(marks, touch).sum()),
            "exact_budget_marks": len(exact), "exact_wall_hit": int(match_sites(exact, wall).sum()),
            "exact_touch_hit": int(match_sites(exact, touch).sum())}

    # ---------------------------------------- Q1: wrap-around re-scan pairs with disjoint repeat donors
    pairs = []
    for key in groups:
        for k in range(roll.n_wrap):
            a, b = by_go.get((key[1], k)), by_go.get((key[1], k + roll.n_physical))
            if a is not None and b is not None:
                pairs.append((a, b))
    sampled = {(recs[a].strip, recs[a].group, roll.physical_id(a)) for a, _ in pairs}
    rules = {1: disjoint_donor_rule(sampled, roll.n_physical, 1), 2: disjoint_donor_rule(sampled, roll.n_physical, 2)}
    sb = {c: [index.bank(p[c - 1], offsets=signed_offsets(24), allowed=rules[c]) for p in pairs] for c in (1, 2)}
    keep = [k for k in range(len(pairs)) if sb[1][k] is not None and sb[2][k] is not None]
    shared = sum(len(set(sb[1][k]) & set(sb[2][k])) for k in keep)
    nk = len(keep)
    sid = [pairs[k][0] for k in keep] + [pairs[k][1] for k in keep]
    sbk = [sb[1][k] for k in keep] + [sb[2][k] for k in keep]
    qD = pq.score(sid, sbk)
    qLF = local_feature_scores(enc, X[sid], np.stack([X[b] for b in sbk]))
    qmaps = {"D": qD * inner, "LF": qLF * inner, "S": tail_sum(qD, qLF, C_lf) * inner}
    partners = wrong_object_partners(list(range(nk)), [(recs[pairs[k][0]].strip, recs[pairs[k][0]].group) for k in keep])
    q1 = {}
    for name, (qs, w, r) in METHODS.items():
        first = [queue_marks(qmaps, qs, w, r, cal_tab, budget, s_cal, k) for k in range(nk)]
        second = [queue_marks(qmaps, qs, w, r, cal_tab, budget, s_cal, nk + k) for k in range(nk)]
        v = delta_r(first, second, partners)
        q1[name] = {"R_same": round(v["R_same"], 3), "R_wrong": round(v["R_wrong"], 3),
                    "delta_R": round(v["delta_R"], 3), "first_capture_marks": int(sum(len(f) for f in first))}
    out["Q1"] = {"pairs": nk, "shared_donors": int(shared), "methods": q1}

    # ---------------------------------------- Q2: sharp / soft column-group mark density
    energy = {key: float(np.median([edge_gradient_energy(X[i]) for i in index.group_members(*key)]))
              for key in groups}
    area = {key: sum(n_inner for i in ev if (recs[i].strip, recs[i].group) == key) / 1e6 for key in groups}
    q2 = {}
    for name, marks in fixed.items():
        cnt = {key: 0 for key in groups}
        for row in marks:
            rr = recs[int(row[1])]
            cnt[(rr.strip, rr.group)] += 1
        q2[name] = round(rho_sharp(energy, cnt, area)["rho_sharp"], 2)
    out["Q2_rho_sharp"] = q2

    # ---------------------------------------- P1: transplanted contrast ladder in the pixel queue
    clean = [i for i in ev if not roll.defects.get((recs[i].group, roll.physical_id(i)))][:24]
    cy, cx = (roll.crop_shape[0] - 1) / 2.0, (roll.crop_shape[1] - 1) / 2.0
    yy, xx = np.mgrid[0:roll.crop_shape[0], 0:roll.crop_shape[1]]
    prng = np.random.default_rng(seed + 2)
    targets = []
    for i in clean:
        ty = cy - roll.block_shape[0] / 2.0 + 8.0 * prng.integers(2, roll.block_shape[0] // 8 - 1)
        tx = cx + prng.uniform(-roll.block_shape[1] / 2.0 + 6, roll.block_shape[1] / 2.0 - 6)
        targets.append((i, ty, tx, -45.0 * np.exp(-((yy - ty) ** 2 + (xx - tx) ** 2) / (2 * 0.9 ** 2))))

    def ladder(queue, bank_of, th):
        hits = {}
        for kap in LADDER:
            imgs = np.stack([transplant(X[i], s, kap) for i, _, _, s in targets])
            dm = queue.score([t[0] for t in targets], [bank_of(t[0]) for t in targets], imgs)
            h = 0
            for (i, ty, tx, _), m in zip(targets, dm):
                pk = local_maxima(m, inner)
                pk = pk[pk[:, 0] > th]
                h += int(np.any((pk[:, 1] - ty) ** 2 + (pk[:, 2] - tx) ** 2 <= 64.0))
            hits[kap] = h
        return hits

    th_D = fixed_cut_threshold(cal_tab["D"], 1.0, budget, s_cal)
    hits = ladder(pq, lambda i: banks[i], th_D)
    k50 = kappa50(LADDER, [hits[k] / max(1, len(targets)) for k in LADDER])
    out["P1"] = {"targets": len(targets), "hits": {str(k): hits[k] for k in LADDER},
                 "kappa50": None if k50 is None else round(k50, 3)}

    # ---------------------------------------- bank check: same-column versus other-column repeats
    ob = {i: other_column_bank(recs, by_go, i) for i in res_ids}
    o_ids = [i for i in res_ids if ob[i] is not None]
    o_cal = [i for i in cal if ob[i] is not None]
    o_ev = [i for i in ev if ob[i] is not None]
    pq_o = PixelQueue(X, L, recs, inner)
    Do = pq_o.fit(o_ids, [ob[i] for i in o_ids], o_cal)
    opos = {i: k for k, i in enumerate(o_ids)}
    o_cal_tab = peak_table({i: Do[opos[i]] for i in o_cal}, inner)
    o_ev_tab = peak_table({i: Do[opos[i]] for i in o_ev}, inner)
    o_marks, (th_o,) = fixed_cut_queue([o_ev_tab], [o_cal_tab], (1.0,), budget, len(o_cal) * n_inner / 1e6)
    o_hits = ladder(pq_o, lambda i: ob[i], th_o)
    ok_o = [k for k in keep]
    oq = {c: [other_column_bank(recs, by_go, pairs[k][c - 1], allowed=rules[c]) for k in ok_o] for c in (1, 2)}
    o_keep = [j for j in range(len(ok_o)) if oq[1][j] is not None and oq[2][j] is not None]
    if o_keep:
        oid = [pairs[ok_o[j]][0] for j in o_keep] + [pairs[ok_o[j]][1] for j in o_keep]
        obk = [oq[1][j] for j in o_keep] + [oq[2][j] for j in o_keep]
        oD = {"D": pq_o.score(oid, obk) * inner}
        no = len(o_keep)
        f1 = [queue_marks(oD, ("D",), (1.0,), 0, {"D": o_cal_tab}, budget, len(o_cal) * n_inner / 1e6, k) for k in range(no)]
        f2 = [queue_marks(oD, ("D",), (1.0,), 0, {"D": o_cal_tab}, budget, len(o_cal) * n_inner / 1e6, no + k) for k in range(no)]
        pr = wrong_object_partners(list(range(no)), [recs[pairs[ok_o[j]][0]].group for j in o_keep])
        ov = delta_r(f1, f2, pr)
    else:
        ov = {"R_same": float("nan"), "R_wrong": float("nan")}
    o_wall = [s for s in wall if s[0] in set(o_ev)]
    out["bank_check"] = {
        "same_column": {"wall_hit": out["lists"]["D"]["wall_hit"], "fixed_cut_marks": out["lists"]["D"]["fixed_cut_marks"],
                        "P1_hits_half_contrast": hits[0.5], "Q1_R_same": q1["D"]["R_same"], "Q1_R_wrong": q1["D"]["R_wrong"]},
        "other_column": {"wall_hit": int(match_sites(o_marks, o_wall).sum()), "fixed_cut_marks": len(o_marks),
                         "P1_hits_half_contrast": o_hits[0.5], "Q1_R_same": round(ov["R_same"], 3),
                         "Q1_R_wrong": round(ov["R_wrong"], 3)}}
    out["seconds"] = round(time.perf_counter() - t0, 2)
    out["encoder"] = "WideResNet50-2" if use_wrn else "lightweight"

    if verbose:
        _report(out, s_ev)
    return out


def _report(out, s_ev):
    print(f"Synthetic roll: {out['blocks']} blocks, {out['residual_blocks']} with a six-repeat bank, "
          f"{out['calibration_blocks']} calibration, {out['evaluation_blocks']} evaluated ({s_ev:.3f} MP)")
    print(f"Sites in evaluated blocks: {out['wall_sites']} wall spots, {out['touch_sites']} touching marks; "
          f"budget {out['budget_marks_per_mp']:g} marks/MP; LF encoder: {out['encoder']}")
    print(f"{'review list':18s} {'marks':>6s} {'/MP':>6s} {'wall':>5s} {'touch':>6s} | exact budget: "
          f"{'marks':>5s} {'wall':>5s} {'touch':>6s}")
    for name, v in out["lists"].items():
        print(f"{name:18s} {v['fixed_cut_marks']:6d} {v['realized_marks_per_mp']:6.1f} {v['wall_hit']:5d} "
              f"{v['touch_hit']:6d} |               {v['exact_budget_marks']:5d} {v['exact_wall_hit']:5d} "
              f"{v['exact_touch_hit']:6d}")
    q = out["Q1"]
    print(f"Q1 on {q['pairs']} re-scan pairs with disjoint donors (shared donors: {q['shared_donors']}):")
    for name, v in q["methods"].items():
        print(f"  {name:18s} R_same {v['R_same']:.3f}  R_wrong {v['R_wrong']:.3f}  dR {v['delta_R']:.3f} "
              f"({v['first_capture_marks']} first-capture marks)")
    print("Q2 rho_sharp:", ", ".join(f"{k} {v}" for k, v in out["Q2_rho_sharp"].items()))
    p = out["P1"]
    print(f"P1 ladder on {p['targets']} clean blocks: hits {p['hits']}, kappa50 {p['kappa50']}")
    b = out["bank_check"]
    for k in ("same_column", "other_column"):
        v = b[k]
        print(f"Bank {k:12s}: D wall hits {v['wall_hit']} with {v['fixed_cut_marks']} marks, P1 half-contrast "
              f"hits {v['P1_hits_half_contrast']}, Q1 R_same {v['Q1_R_same']} R_wrong {v['Q1_R_wrong']}")
    print(f"Done in {out['seconds']} s")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Dual-queue same-scan inspection on a synthetic roll")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--budget", type=float, default=64.0, help="nominal review density B in marks/MP")
    ap.add_argument("--use-wrn", action="store_true", help="use the frozen Wide-ResNet-50-2 encoder for LF")
    ap.add_argument("--json", type=str, default="", help="optional path for the summary as JSON")
    a = ap.parse_args(argv)
    out = run(a.seed, a.budget, a.use_wrn)
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
