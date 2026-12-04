"""Public check of tail-score summation (Section VI-F) on an MVTec-AD-style folder.

Expected layout (MVTec AD grid as distributed; convert AITEX or LangFabric tiles to the same layout):

    <root>/<category>/train/good/*.png
    <root>/<category>/test/good/*.png
    <root>/<category>/test/<defect>/*.png
    <root>/<category>/ground_truth/<defect>/<name>_mask.png

For every image the in-image lattice is found by autocorrelation and six lattice translations form the
repeat bank; D_pub and DoG are computed, peaks are cut at 32 marks/MP on the pooled normal calibration images,
and hits are also reported under common realized-rate caps (at most 32 and 16 marks/MP on the normal test
images). A learned score (for example INP-Former maps exported as .npy files with the image stem as file name)
can be added with --external-maps; it is calibrated on the same calibration images and summed in tail units
(Eq. (8)). Paired differences use a within-stratum (defect type) image bootstrap.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

from dual_queue.pixel_residual import TailCalibration  # noqa: E402
from dual_queue.public_eval import (DPubScorer, bootstrap_difference, calibrated_cut, cap_cut, dog,  # noqa: E402
                                    dpub_maps, found_per_image, image_peaks, lattice_basis, lattice_shifts,
                                    realized_rate, repeat_bank)


def read_gray(path):
    img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise FileNotFoundError(path)
    return img.astype(np.float32)


def bank_maps(img, downsample=4):
    basis = lattice_basis(img[::downsample, ::downsample])
    if basis is None:
        raise ValueError("no lattice found")
    shifts = lattice_shifts((basis[0] * downsample, basis[1] * downsample))
    return dpub_maps(img, repeat_bank(img, shifts))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Public tail-summation check (Section VI-F)")
    ap.add_argument("--root", required=True)
    ap.add_argument("--category", default="grid")
    ap.add_argument("--n-cal", type=int, default=5, help="normal training images used for calibration")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--budget", type=float, default=32.0)
    ap.add_argument("--caps", type=float, nargs="*", default=[32.0, 16.0])
    ap.add_argument("--external-maps", default="", help="folder of <stem>.npy learned score maps (optional)")
    ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--json", default="")
    a = ap.parse_args(argv)

    base = os.path.join(a.root, a.category)
    train = sorted(glob.glob(os.path.join(base, "train", "good", "*.png")))
    rng = np.random.default_rng(a.seed)
    cal_paths = [train[k] for k in rng.permutation(len(train))[:a.n_cal]]
    test_good = sorted(glob.glob(os.path.join(base, "test", "good", "*.png")))
    defects = sorted(p for p in glob.glob(os.path.join(base, "test", "*", "*.png"))
                     if os.path.basename(os.path.dirname(p)) != "good")

    def key(p):
        return os.path.basename(os.path.dirname(p)) + "_" + os.path.splitext(os.path.basename(p))[0]

    def external(p):
        if not a.external_maps:
            return None
        return np.load(os.path.join(a.external_maps, key(p) + ".npy")).astype(np.float32)

    cal_maps = [bank_maps(read_gray(p)) for p in cal_paths]
    scorer = DPubScorer().fit(cal_maps)
    C_ext = None
    if a.external_maps:
        C_ext = TailCalibration(np.concatenate([external(p).ravel() for p in cal_paths]))

    def scores(p, maps=None):
        img = read_gray(p)
        maps = maps or bank_maps(img)
        out = {"D_pub": scorer.score(maps), "DoG": dog(img)}
        if C_ext is not None:
            ext = C_ext.t1(external(p)).astype(np.float32)
            out["EXT"] = ext
            out["D_pub+EXT"] = out["D_pub"] + ext
        return out

    cal_scores = [scores(p, m) for p, m in zip(cal_paths, cal_maps)]
    # DoG has no calibration-based transform; its raw values are cut like any other score.
    normal = [scores(p) for p in test_good]
    defect_scores, masks, strata = [], [], []
    for p in defects:
        d = os.path.basename(os.path.dirname(p))
        stem = os.path.splitext(os.path.basename(p))[0]
        m = cv2.imread(os.path.join(base, "ground_truth", d, stem + "_mask.png"), cv2.IMREAD_GRAYSCALE)
        defect_scores.append(scores(p))
        masks.append(m)
        strata.append(d)

    results, found = {}, {}
    for method in cal_scores[0]:
        nc = [image_peaks(s[method]) for s in cal_scores]
        nt = [image_peaks(s[method]) for s in normal]
        df = [image_peaks(s[method], m, st) for s, m, st in zip(defect_scores, masks, strata)]
        cuts = {"calibrated": calibrated_cut(nc, a.budget)}
        cuts.update({f"cap{c:g}": cap_cut(nt, c) for c in a.caps})
        results[method] = {}
        for name, th in cuts.items():
            f = found_per_image(df, th)
            found[(method, name)] = f
            results[method][name] = {"hits": int(sum(x.sum() for x in f)), "components": int(sum(len(x) for x in f)),
                                     "realized_marks_per_mp": round(realized_rate(nt, th), 2)}
    ref = "D_pub+EXT" if C_ext is not None else "D_pub"
    diffs = {}
    for method in results:
        if method == ref:
            continue
        for name in results[ref]:
            diffs[f"{ref} - {method} @ {name}"] = bootstrap_difference(found[(ref, name)], found[(method, name)],
                                                                       strata, n_boot=a.boot, seed=a.seed)
    out = {"category": a.category, "calibration_images": len(cal_paths), "normal_test_images": len(test_good),
           "defect_images": len(defects), "results": results, "paired_differences_pp": diffs}
    print(json.dumps(out, indent=1))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
