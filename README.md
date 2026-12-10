# Dual-Queue Same-Scan Inspection for Line-Scanned Periodic Rolls

Reference implementation for the IEEE Access manuscript
**"Dual-Queue Same-Scan Inspection With Self-Overlap Qualification for Line-Scanned MLCC Gravure Rolls."**

Gunhyup Kim (Department of Systems Management Engineering), Jihwan Park (Department of Intelligent Software), and Jongpil Jeong (Department of Smart Factory Convergence), Sungkyunkwan University, Suwon 16419, Republic of Korea.

Line-scanned gravure rolls carry two kinds of defects that compete for one review budget: small spots on the
cell walls and larger marks that touch the printed block. The method builds its reference from the scan
itself and qualifies the resulting review list on the scan's own overlaps, without labels.

- **Same-column subpixel repeat bank (Eq. 1).** Blocks are grouped by strip and sensor column, registered to
  the group's median template by a subpixel translation (Lanczos-4 recrop) and scaled to the group's metal
  level. Six circumferential repeats imaged by the same sensor columns form the reference, so column-specific
  gain, offset and blur largely cancel.
- **Pixel residual queue D (Eqs. 2-6).** Point and optical-equivalent area branches of the signed residual,
  per-site MAD scaling and empirical tail calibration (T* and T_1). Nothing is learned.
- **Local feature reference queue LF (Eq. 7).** Frozen Wide-ResNet-50-2 features (layers 2-3, threefold
  input, 256-D random projection) compared only with the same six repeats, with a +-1-token search.
- **Dual-queue allocation (Eqs. 8-9).** Pixel-scale scores are summed in tail units; D (or D+INP) and LF get
  separate queues of one review budget, merged in global quota order with exact-coordinate (r = 0) or pooled
  8-px spatial suppression (r = 8), in fixed-cut (deployment) and exact-budget (equal workload) modes.
- **Self-overlap qualification (Eqs. 10-13).** Q1 re-fire on wrap-around re-scan pairs with a maximum
  one-to-one 6-px matching, disjoint repeat donors and a wrong-object control; Q2 sharp/soft sensor-column
  mark balance; P1 transplanted contrast ladder with an isotonic kappa_50.
- **Public tail-summation check (Section VI-F).** In-image lattice analogue D_pub, DoG baseline, calibrated
  cuts and common realized-rate caps with a within-stratum image bootstrap.

D and LF need no roll-specific network training: D is built from the scan's own same-column repeats with
per-site MAD scaling and empirical tail calibration, and LF compares frozen ImageNet features with the same
repeats. Only the optional pixel complements (INP-Former, Dinomaly) are trained on normal blocks.

## Deployment tiers

All three tiers keep the same LF queue and the same unified r = 8 merge; they differ in the pixel queue. Times are the
median of three synchronized runs on the same 20 blocks (RTX 5060, batch 1, warm models; Table S6a), and hours scale
that median to one roll scan of 179,927 blocks, excluding decoding and offline calibration. Detection counts are human-confirmed hits at equal workload (K = 243 marks on 1,000 fresh blocks) and calibrated 32 marks/MP
(Tables S1a, S1c, S2a and S4b).

| Tier | Pixel queue | ms/block | Hours per roll scan | Fresh-31 (K=243 / 32/MP) | Wall-113 (32 marks/MP) | Holdout site-weighted clear | Q1 corrected |
|---|---|---:|---:|---:|---:|---:|---:|
| D ‖ LF | D only, nothing trained | 81.7 | 4.1 | 21 / 21 (of 31) | 80 / 113 | 76.0% | 62.0 pp |
| D+INP ‖ LF | D plus INP-Former trained on normal blocks | 159.1 | 8.0 | 26 / 27 (of 31) | 94 / 113 | 76.0% | 65.0 pp |
| D+Di ‖ LF | D plus Dinomaly trained on normal blocks | 256.4 | 12.8 | 26 / 26 (of 31) | 96 / 113 | 84.8% | 69.0 pp |

With all models resident on a 48 GB L40S, projected online times were 3.86, 5.13 and 8.92 hours for the three tiers and 9.71 hours for the four-model ensemble. The high-sensitivity tier saved little time in this setting (Table S6d).

With INP-Former trained on four blocks per microbatch, the split recovered 26 of 31 clear touching sites in each of three fits against 21, 21 and 22 for three-way summation (conditional three-fit mean +15.1 pp, 95% CI [2.2, 31.0]; only the first individual fit excluded zero). Including faint sites, the split recovered 58, 57 and 54 of 92 sites against 48, 50 and 49 for summation (conditional three-fit mean +8.0 pp [0.0, 16.5]). Table S12 reports the three fits with all four model seeds varied together, conditional three-fit means for both split-minus-sum and hybrid-minus-ensemble contrasts, and the repeat-differenced controls.

## Evaluation sets and operators (quick reference)

The set names follow Table III of the manuscript.

| Set | Content |
|---|---|
| Re-scan pairs | 23,097 same-column block pairs; Q1 uses 1,000 random pairs (3 overlap training and 4 calibration blocks) and 707 wrong-object pairs |
| Seams | 20 seams; 17 for pixel comparison; 438 windows at 16 seams; 2,452 partial blocks at 11 seams; 297 four-reference windows in strips 6, 14 and 21 |
| Calibration | 1,024 random blocks, 15.58 MP, unlabeled |
| Touch-28 | 28 clear block-touching defects (55 clear or faint) among 175 candidate centers sampled from 1,166 on the 284 read blocks |
| Wall-85 | 85 wall defects confirmed among 94 historical wall candidates, in 79 of the same blocks |
| Holdout | 3 folds of 7 test strips; 716, 670 and 662 calibration blocks from the other 14 strips |
| Fresh-31 | 31 clear block-touching defects (92 clear or faint) among all 345 candidate centers on 124 read blocks of 1,000 fresh random blocks (15.21 MP); candidates come from the 16-detector frame |
| Fresh-28 | 28 wall defects confirmed in two blinded 30-item draws over 373 wall candidates on the same 124 fresh blocks: a fresh-block stratified wall sample, not a random census |
| Wall-113 | Wall-85 and 28 wall defects confirmed in the fresh sample (Wall-85 scored in the strip holdout, Fresh-28 with full-roll models and cuts) |
| Ladder-170 | Wall-85 signals transplanted into two other strips each at four contrasts, with a sham control |
| Scratch-473 | 473 segments of 336 scratch trajectories anchored on the outer metal; 40 segments of 33 trajectories in the wrap-around zone |

| Term | Meaning |
|---|---|
| `A+B` | tail-score sum: the two calibrated scores are added per pixel and form one queue (Eq. 8) |
| `A \|\| B` (‖) | dual queue: one review budget split between two separate queues and merged in global quota order (Eq. 9) |
| r = 8 | unified deployment merge: every method keeps its frozen peak threshold, then pooled 8-px suppression (closed Euclidean ball) across the merged list, with no refill at a fixed cut; used in Figs. 5-7 (except Fig. 6(b), which uses r = 0) and Tables S1–S14 |
| r = 0 | exact-coordinate merging; reported in the supplement for comparison |
| Q1 | wrap-around re-fire on re-scan pairs with disjoint repeat donors and a wrong-object control |
| Q2 | sharp/soft sensor-column mark balance |
| P1 | transplanted contrast ladder (Ladder-170) with an isotonic kappa_50 |
| P2 | outer-metal-anchored natural scratches (Scratch-473) |

## Repository layout

```
SUPPLEMENTARY_RESULTS.md   Tables S1–S14 of the manuscript supplement
src/dual_queue/
  registration.py      Eq. (1)        subpixel registration, level scaling, same-column six-repeat bank
  pixel_residual.py    Eqs. (2)-(6)   residual branches, per-site MAD, tail calibration T* and T_1, score D
  local_feature.py     Eq. (7)        LF with Wide-ResNet-50-2 (and a fast seeded stand-in for tests)
  allocation.py        Eqs. (8)-(9)   tail sum, 9x9 peaks, quota-ordered merge, fixed-cut/exact-budget, matching
  qualification.py     Eqs. (10)-(13) Q1 matching and wrong-object control, Q2 ratio, P1 ladder and kappa_50
  public_eval.py       Section VI-F   D_pub, DoG, component hits, calibrated cuts and realized-rate caps
  synthetic.py         synthetic periodic line-scan roll (no production data)
examples/
  demo_synthetic_roll.py     end-to-end run of Algorithm 1 and Q1/Q2/P1 on a synthetic roll
  public_tail_summation.py   Section VI-F check on an MVTec-AD-style folder
figures/
  figure_data.json and make_fig4-7 scripts: aggregate result plots of the manuscript
  supplementary_data.json    machine-readable Tables S1–S14
tests/
  test_dual_queue.py
```

## Installation

Python 3.10 or newer.

```bash
pip install -r requirements.txt
pip install -e .        # optional; the examples and tests also run from the source tree
```

## Quickstart

```bash
python examples/demo_synthetic_roll.py            # synthetic roll, lightweight LF encoder, CPU, a few seconds
python examples/demo_synthetic_roll.py --use-wrn  # LF with the frozen ImageNet Wide-ResNet-50-2 of the paper
pytest -q
```

The demo renders one strip with eight sensor-column groups that differ in blur and gain, a wrap-around zone
of eight re-scanned surfaces per group, wall spots and block-touching marks. It prints the review lists of
D, LF, the tail sum D+LF and D || LF (r = 0 and r = 8) at a fixed budget, Q1 on the re-scan pairs with
disjoint donors, the Q2 ratio, a P1 ladder and the same pixel queue with a bank taken from other sensor
columns. Example output (lightweight encoder, seed 0; values can differ slightly across platforms and
library versions):

```
review list         marks    /MP  wall  touch | exact budget: marks  wall  touch
D                      76   93.0    18      7 |                  52    18      7
LF                    164  200.7     9      8 |                  52     5      8
D+LF (tail sum)        93  113.8    13      7 |                  52    12      7
D || LF, r=0          146  178.7    18      8 |                  52     9      8
D || LF, r=8          100  122.4    18      8 |                  52    18      8
...
Bank same_column : D wall hits 18 with 76 marks, P1 half-contrast hits 24, Q1 R_same 0.481 R_wrong 0.0
Bank other_column: D wall hits 0 with 43 marks, P1 half-contrast hits 0, Q1 R_same 0.583 R_wrong 0.167
```

These numbers describe the synthetic generator only. Realized marks/MP differ from the nominal budget
because each cut is fixed on 85 calibration blocks and a few burst blocks collect many marks (in this run,
five blocks hold 46% of the LF marks); the paper reports realized workloads for the same reason. The demo
calibrates on one shared set of blocks; the strict Q1 mode of the paper additionally uses pass-specific MAD
anchors and a guarded calibration set.

## Public-dataset check (Section VI-F)

This check covers pixel-scale tail summation (Eq. 8, D_pub+INP) only. AITEX, LangFabric and MVTec AD grid have
no sensor-column bank, LF or two-regime site lists, so they do not test the dual-queue split.

Download the data from the original distributors and keep their licenses:
[MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad) (category `grid`),
[AITEX fabric](https://www.aitex.es/afid/) and LangFabric (Y.-Q. Ni et al., *Sci. Data*, 2026,
doi: [10.1038/s41597-026-08651-9](https://doi.org/10.1038/s41597-026-08651-9)).
MVTec AD already has the expected layout; convert AITEX and LangFabric tiles to the same layout
(`train/good`, `test/<defect>`, `ground_truth/<defect>/<name>_mask.png`).

```bash
python examples/public_tail_summation.py --root /data/mvtec_ad --category grid --n-cal 5
# add a learned pixel score (e.g. INP-Former maps) to test Eq. (8):
python examples/public_tail_summation.py --root /data/mvtec_ad --category grid --external-maps /maps/inp_grid
```

External maps are named by the image path relative to `<root>/<category>`, either mirrored
(`/maps/inp_grid/train/good/000.npy`, `/maps/inp_grid/test/crack/000.npy`) or flattened
(`train_good_000.npy`, `test_crack_000.npy`), at the image's native height and width. The older
`<defect>_<name>.npy` form is read only for defective test images: for good images it named
`train/good/000.png` and `test/good/000.png` identically, so the script stops instead of reusing one map.
It also stops when two candidate files match one image. Use `--cal-list` to fix the calibration images
(paths relative to the category folder) and keep them disjoint from the images used to fit the learned model.

The script reports component hits and realized marks/MP on the normal test images at the calibrated cut
(32 marks/MP) and under common caps of at most 32 and 16 marks/MP, plus paired differences with a
within-stratum image bootstrap (1,000 resamples by default, as in Table VIII; `--boot` changes it).
The example computes D_pub and DoG directly. Given native-size external INP maps, it also evaluates INP, D_pub+INP and DoG+INP, including their common-cap counts and the D_pub+INP minus DoG+INP contrast. PatchCore training, the P_4x columns, and the P_4x+INP cap and paired comparison require additional code and maps. The executable layout targets MVTec-style images. With five recorded grid calibrators, it recovers the published D_pub and DoG component counts (154 and 79 of 170); its realized normal rates are 146.50 and 90.64 marks/MP (Table VIII: 146.4 and 91.1). The DoG+INP path has been checked on synthetic external maps. Its published component counts have not been independently reproduced with this example. External maps and manifests for reproducing all published configurations are not bundled.

## Figures

```bash
python figures/make_fig4_bank_ablation.py
python figures/make_fig5_operating.py
python figures/make_fig6_qualification.py
python figures/make_fig7_ladder.py
```

The scripts redraw the aggregate result plots (Figs. 4-7) from `figures/figure_data.json` into
`figures/out/`. The image figures of the manuscript (Figs. 1-3 and 8) show production scans and are not
part of this repository.
Figs. 5 and 7 and Fig. 6(a) use the unified r = 8 merge for every method; Fig. 6(b) uses exact-coordinate merging (r = 0).

## Supplementary results

[SUPPLEMENTARY_RESULTS.md](SUPPLEMENTARY_RESULTS.md) holds the fourteen supplementary tables cited in the manuscript;
[figures/supplementary_data.json](figures/supplementary_data.json) holds the same numbers.

| Table | Content |
|---|---|
| [S1](SUPPLEMENTARY_RESULTS.md#s1-table-v-r0-and-ksweep) | Unified r = 8 detection metrics of all 16 methods (8, 16 and 32 marks/MP, Exact 138, K = 243-486, clear-or-faint, holdout site weighting) and archived r = 0 rows |
| [S2](SUPPLEMENTARY_RESULTS.md#s2-fresh28-vs-wall85) | Wall-85 (full roll and holdout), Fresh-28 and Wall-113 at 8, 16 and 32 marks/MP |
| [S3](SUPPLEMENTARY_RESULTS.md#s3-matched-r8-and-k243-pairs) | Matched r = 8 cells and paired equal-workload comparisons at r = 8 and r = 0 |
| [S4](SUPPLEMENTARY_RESULTS.md#s4-p1-q1-deployment-r8) | P1 contrast ladder, Q1 re-fire and Q2 (including D+Di ‖ LF) at r = 8, archived r = 0 Q1/Q2, per-position control |
| [S5](SUPPLEMENTARY_RESULTS.md#s5-reader2-sensitivity) | Inter-rater confusion matrices, cross-read and substitution sensitivity |
| [S6](SUPPLEMENTARY_RESULTS.md#s6-matched-boundary-timing) | Synchronized three-run timing of 13 configurations on the same 20 blocks, hours per roll scan, archived timing boundaries, and resident L40S scoring with staging control (S6d) |
| [S7](SUPPLEMENTARY_RESULTS.md#s7-public-tail-summation) | Public-dataset tail summation (Table VIII mirror) |
| [S8](SUPPLEMENTARY_RESULTS.md#s8-repeat-differenced-and-bank-ablations) | Same-column repeat-differenced learned detectors on Q1 and P1; LF and D bank ablations with per-bank sham and the D+INP distant-column control |
| [S9](SUPPLEMENTARY_RESULTS.md#s9-mad-and-paired) | MAD support, deployment ranks and paired differences |
| [S10](SUPPLEMENTARY_RESULTS.md#s10-nomination) | Provenance of the 28 fresh wall sites |
| [S11](SUPPLEMENTARY_RESULTS.md#s11-failure-modes) | Failure modes and calibration alarm concentration |
| [S12](SUPPLEMENTARY_RESULTS.md#s12-model-fits-and-q1) | Three-seed replication, guarded re-fire and repeat-differenced controls |
| [S13](SUPPLEMENTARY_RESULTS.md#s13-design) | Design provenance, overlap and reference training schedules |
| [S14](SUPPLEMENTARY_RESULTS.md#s14-training-free) | Training-free competitors, peer selection and sensitivity |

Representative crops appear in Fig. S1 of the PDF Supplementary Material and are omitted from the public repository due to proprietary-data restrictions.

## Data availability

The production roll scans, the design drawing, crops derived from them and models fitted to them are
proprietary and are not included. The synthetic periodic line-scan generator in `src/dual_queue/synthetic.py`
exercises every algorithmic step end to end (registration, repeat bank, D, LF, allocation, Q1, Q2 and P1).
The strict and guarded production Q1 pipelines and production-roll results require proprietary inputs. Figures 4–7 replot aggregate data. AITEX, LangFabric and MVTec AD are available from their original distributors.

## Citation

If you use this code, please cite the manuscript (volume and pages will be added on publication):

```bibtex
@article{kim2026dualqueue,
  author  = {Kim, Gunhyup and Park, Jihwan and Jeong, Jongpil},
  title   = {Dual-Queue Same-Scan Inspection With Self-Overlap Qualification for Line-Scanned {MLCC} Gravure Rolls},
  journal = {IEEE Access},
  year    = {2026},
  note    = {Manuscript},
  url     = {https://github.com/gam5247/mlcc-roll-dual-queue-inspection}
}
```

## License

MIT, see [LICENSE](LICENSE).

