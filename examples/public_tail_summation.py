"""Public check of tail-score summation (Section VII-B, Supplement S7b) on an MVTec-AD-style folder.

Expected layout (MVTec AD grid as distributed; convert AITEX or LangFabric tiles to the same layout):

    <root>/<category>/train/good/*.png
    <root>/<category>/test/good/*.png
    <root>/<category>/test/<defect>/*.png
    <root>/<category>/ground_truth/<defect>/<name>_mask.png

For every image the in-image lattice is found by autocorrelation and six lattice translations form the
repeat bank; D_pub and DoG are computed, peaks are cut at 32 marks/MP on the pooled normal calibration images,
and hits are also reported under common realized-rate caps (at most 32 and 16 marks/MP on the normal test
images). Paired differences use a within-stratum (defect type) image bootstrap with 1,000 resamples by default,
as in Supplement S7b.

External learned score maps (--external-maps, e.g. INP-Former maps exported with the official code) are named
by the image path relative to <root>/<category>, so train/good/000.png and test/good/000.png never share a file.
Two naming schemes are accepted:

    mirror:  <maps>/train/good/000.npy, <maps>/test/good/000.npy, <maps>/test/crack/000.npy
    flat:    <maps>/train_good_000.npy, <maps>/test_good_000.npy, <maps>/test_crack_000.npy

The older <defect>_<stem>.npy name (e.g. crack_000.npy) is still read for defective test images, where it is
unique. It is never read for good images because train/good/000.png and test/good/000.png both mapped to
good_000.npy; a run that finds only such a file stops with an error instead of silently reusing one map. If
more than one candidate file exists for an image the script also stops. Each map must have the image's height
and width. The learned score is calibrated on the same calibration images (T_1) and summed with D_pub or the calibrated DoG in tail
units (Supplement S5a).

The script computes D_pub and DoG directly. With external INP maps it evaluates EXT, D_pub+EXT and
DoG+EXT, including their calibrated and common-cap results and the paired difference between the two
tail sums. PatchCore maps and P_4x comparisons are outside this example. Calibration images are drawn at random from
train/good (--seed); pass --cal-list to fix them, and keep them disjoint from the images used to fit the
external model.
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


def rel_key(base, path):
    """Image path relative to the category folder, without extension, with '/' separators."""
    rel = os.path.relpath(os.path.splitext(path)[0], base)
    return rel.replace(os.sep, "/")


def legacy_key(path):
    """Pre-2026-12 map name <parent folder>_<stem>; ambiguous for train/good versus test/good."""
    return os.path.basename(os.path.dirname(path)) + "_" + os.path.splitext(os.path.basename(path))[0]


class ExternalMaps:
    """Resolve one .npy map per image by relative path and refuse ambiguous or missing names."""

    def __init__(self, folder, base):
        self.folder, self.base = folder, base

    @staticmethod
    def legacy_allowed(p):
        return os.path.basename(os.path.dirname(p)) != "good"

    def candidates(self, p):
        rel = rel_key(self.base, p)
        out = [os.path.join(self.folder, *rel.split("/")) + ".npy",
               os.path.join(self.folder, rel.replace("/", "_") + ".npy")]
        if self.legacy_allowed(p):
            out.append(os.path.join(self.folder, legacy_key(p) + ".npy"))
        return out

    def path(self, p):
        found = sorted({os.path.normcase(os.path.abspath(c)) for c in self.candidates(p) if os.path.isfile(c)})
        if len(found) > 1:
            raise ValueError(f"several external maps match {rel_key(self.base, p)}: {found}")
        if not found:
            legacy = os.path.join(self.folder, legacy_key(p) + ".npy")
            hint = ""
            if os.path.isfile(legacy) and not self.legacy_allowed(p):
                hint = (f" ({os.path.basename(legacy)} exists but the old name is shared by train/good and "
                        "test/good; re-export with the relative-path name)")
            raise FileNotFoundError(f"no external map for {rel_key(self.base, p)}; tried "
                                    f"{self.candidates(p)[:2]}{hint}")
        return found[0]

    def load(self, p, shape):
        m = np.load(self.path(p)).astype(np.float32)
        if m.shape != tuple(shape):
            raise ValueError(f"external map for {rel_key(self.base, p)} has shape {m.shape}, image has {shape}; "
                             "resize the exported map to native pixels first")
        return m


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Public tail-summation check (Section VII-B, Supplement S7b)")
    ap.add_argument("--root", required=True)
    ap.add_argument("--category", default="grid")
    ap.add_argument("--n-cal", type=int, default=5, help="normal training images drawn for calibration")
    ap.add_argument("--cal-list", default="", help="text file of calibration images relative to "
                    "<root>/<category> (one per line, e.g. train/good/003.png); overrides --n-cal")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--budget", type=float, default=32.0)
    ap.add_argument("--caps", type=float, nargs="*", default=[32.0, 16.0])
    ap.add_argument("--external-maps", default="", help="folder of learned score maps named by relative image "
                    "path (train/good/000.npy or train_good_000.npy); optional")
    ap.add_argument("--boot", type=int, default=1000, help="bootstrap resamples (Supplement S7b uses 1,000)")
    ap.add_argument("--json", default="")
    a = ap.parse_args(argv)

    base = os.path.join(a.root, a.category)
    train = sorted(glob.glob(os.path.join(base, "train", "good", "*.png")))
    if a.cal_list:
        with open(a.cal_list, encoding="utf-8") as fh:
            cal_paths = [os.path.join(base, *ln.strip().replace("\\", "/").split("/")) for ln in fh if ln.strip()]
        missing = [p for p in cal_paths if not os.path.isfile(p)]
        if missing:
            raise FileNotFoundError(f"calibration images not found: {missing[:3]}")
    else:
        if len(train) < a.n_cal:
            raise ValueError(f"{len(train)} training images found, --n-cal {a.n_cal} requested")
        rng = np.random.default_rng(a.seed)
        cal_paths = [train[k] for k in rng.permutation(len(train))[:a.n_cal]]
    test_good = sorted(glob.glob(os.path.join(base, "test", "good", "*.png")))
    defects = sorted(p for p in glob.glob(os.path.join(base, "test", "*", "*.png"))
                     if os.path.basename(os.path.dirname(p)) != "good")

    ext_maps = ExternalMaps(a.external_maps, base) if a.external_maps else None

    cal_maps = [bank_maps(read_gray(p)) for p in cal_paths]
    scorer = DPubScorer().fit(cal_maps)
    C_ext = None
    if ext_maps is not None:
        C_dog = TailCalibration(np.concatenate([dog(read_gray(p)).ravel() for p in cal_paths]))
        C_ext = TailCalibration(np.concatenate([ext_maps.load(p, read_gray(p).shape).ravel() for p in cal_paths]))

    def scores(p, maps=None):
        img = read_gray(p)
        maps = maps or bank_maps(img)
        out = {"D_pub": scorer.score(maps), "DoG": dog(img)}
        if C_ext is not None:
            ext = C_ext.t1(ext_maps.load(p, img.shape)).astype(np.float32)
            out["EXT"] = ext
            out["D_pub+EXT"] = out["D_pub"] + ext
            out["DoG+EXT"] = C_dog.t1(out["DoG"]).astype(np.float32) + ext
        return out

    cal_scores = [scores(p, m) for p, m in zip(cal_paths, cal_maps)]
    # Standalone DoG uses raw scores. Its fusion with EXT uses calibrated tails.
    normal = [scores(p) for p in test_good]
    defect_scores, masks, strata = [], [], []
    for p in defects:
        d = os.path.basename(os.path.dirname(p))
        stem = os.path.splitext(os.path.basename(p))[0]
        m = cv2.imread(os.path.join(base, "ground_truth", d, stem + "_mask.png"), cv2.IMREAD_GRAYSCALE)
        if m is None:
            raise FileNotFoundError(os.path.join(base, "ground_truth", d, stem + "_mask.png"))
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
    out = {"category": a.category, "calibration_images": len(cal_paths),
           "calibration_image_list": [rel_key(base, p) for p in cal_paths],
           "normal_test_images": len(test_good), "defect_images": len(defects), "bootstrap_resamples": a.boot,
           "results": results, "paired_differences_pp": diffs}
    print(json.dumps(out, indent=1))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
