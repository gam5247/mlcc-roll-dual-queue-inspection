# Same-Column Referencing and Self-Overlap Qualification for Line-Scan Roll Inspection

Reference implementation for the IEEE Access manuscript
**"Same-Column Referencing and Self-Overlap Qualification for Line-Scan Inspection of MLCC Gravure Rolls."**

Gunhyup Kim (Department of Systems Management Engineering) and Jongpil Jeong (Department of Smart Factory Convergence), Sungkyunkwan University, Suwon 16419, Republic of Korea.

An inspection system can repeatedly flag the same cell corner on different blocks of a gravure roll. We compare each block with six aligned repeats imaged by the same sensor columns. Subtracting their median score map suppresses a response shared across the track.

One scan supplies two checks. At a strip seam, two sets of sensor columns see the same surface. In the part of the scan that extends beyond one turn, we can match a detection to the same physical block or to a different block in the same columns. We use disjoint physical reference blocks on the two passes.

## Reproduce the main comparisons

From this directory, with NumPy installed, run

```bash
python examples/reproduce_table_iv.py
python examples/reproduce_block_rank.py
python examples/reproduce_reader_results.py
python examples/reproduce_candidate_panel.py
```

The first script compares recurrence on original and substitute blocks (Table IV). The second asks whether unmodified scores from another detector identify the original block (Fig. 5) and recomputes the predicted-line comparison (Table VI). The third reproduces the workload and reader-site results (Fig. 4 and Table V(b)). The fourth recomputes mean AP and counts among previously reviewed candidates (S4g) from per-fit aggregates. They do not download weights or read production images.

To analyze another pair of registered scans, start with [the paired test](src/dual_queue/same_column.py) and [the block comparison](src/dual_queue/block_rank.py). The repository name refers to the earlier two-queue experiment now documented in Supplement S5.

## Results on one production roll

At 747 marks per pass on 1,536 held-out block pairs, the six-block column-matched reference increased net repeatability over a six-block cross-column reference by 13.3 to 34.4 percentage points across four detectors. For PatchCore, 205 of the 747 raw marks also matched a different block. After subtraction, eight did.

In a follow-up, two other detectors scored these locations on the second pass using their unmodified maps. For locations from PatchCore, the original block ranked first among eight in 39.6% of comparisons with raw selection, 39.3% with cross-column selection and 66.4% with matched selection. The test measures block identity. A stable engraving variation can also be identifiable.

We also ranked 1,000 blocks from this roll and checked sites that had already been graded on 124 of them. In the first fit at 243 marks, column-matched PatchCore retained all 13 boundary sites found by its original scores and recovered ten more. For wall spots it retained four and recovered seven more. These counts describe the graded sites, not the total number of flaws on the roll. The two site sets overlap and are scored separately.

## Installation

Python 3.10 or newer.

```bash
pip install -r requirements.txt
pip install -e .        # optional; the examples and tests also run from the source tree
```

## Run the comparison on registered score maps

For a single target, `dual_queue.qualification.difference_maps(query, bank)` subtracts the pixelwise median of six aligned score maps. For two passes, `dual_queue.same_column` implements Algorithm 1 and the two Table IV controls. It takes fixed, registered score maps. It does not require a particular detector or any defect labels.

```python
from dual_queue.same_column import plan_references, inspect_scores

# The same physical block has the same key on passes 0 and 1.
# keys are (strip, column_group, original_row_ordinal) tuples.
plan = plan_references(targets=target_keys, eligible=eligible_keys)
result = inspect_scores(plan, lambda side, key: scores[side, key], mask=inner, k=747)
for arm, row in result.items():
    print(arm, row["R_same"], row["R_wrong"], row["delta_R"])
```

Assign row ordinals before filtering. Use a distinct key for each physical block. Include only blocks observed on both passes. Provide at least two groups per strip, an equal number of targets per group (at least two), and at least six eligible non-targets of each parity per group. The planner excludes all targets. The first pass draws from odd rows and the second from even rows. For A2 it shifts whole banks by half the group count within a strip. A4 retains the bank from the original track. A0 uses raw scores.

Choose a list length that all three arms can fill on each pass. The paper used 747 marks for 1,536 pairs. The default suppression and matching distances are 8 and 6 pixels, respectively. `R_wrong` is the different-block match fraction. `first` and `second` contain score, index into `plan.targets`, row and column. The original detector weights and production scans remain private.

## Reproduce Table IV

Run `python examples/reproduce_table_iv.py` from the repository root with NumPy installed. This takes no image data, trained models or GPU. The script reads `figures/table_iv_counts.csv`. Each row gives a model, reference arm, anonymous strip index, number of first-pass marks, and two match counts. The same mark can match both the original and the substitute block.

The script also reconstructs the simultaneous intervals across eight contrasts in S2b using `reference_totals.csv`. It recomputes the three rates for each detector under the raw (A0), roll-wide (A1), other-column (A2), matched (A4) and pooled-track references. It then resamples 21 whole strips jointly across conditions, with replacement, 10,000 times. Rates use the pooled counts within a draw. The paired percentile intervals are conditional on the fitted models and original lists. For example, PatchCore has 552 same-block and 8 different-block matches under A4, versus 494 and 207 under A2. Its net gain is (58 + 199) / 747 = 34.4 percentage points.

## Reproduce Figure 5 and Table VI

Run `python examples/reproduce_block_rank.py` with NumPy installed. Run `python figures/make_figure_5.py` with Matplotlib to generate the vector plot. The script computes the credit for ranking first, including fractional ties. The two observers are averaged *after* each ranks the eight blocks. In `block_rank.csv`, pass 1 means that the first pass supplies the locations and the second supplies the scores. Columns ending in `_ctrl` use other positions of similar edge strength. Each strip row contains sums of credits and the number of marks. `rank_by_strip.csv` supplies the same test at each list length. The supplementary checks use seed 20261213 except for the comparison against the pooled template, which reuses the Table IV draws. `reference_totals.csv` includes the two pairings of the four fixed lists and the per-track pooled template.

For your own registered test maps, call `dual_queue.block_rank.block_rank(plan.targets, marks, read_second, mask, radius=6)`. Use the first-pass peaks returned by `same_column` and a function mapping a physical block key to a second-pass map from another detector. Each row gives first-place credit and pairwise wins. No personnel, production identifiers or raw score maps are in the examples.

For Table VI the 451 selected paths derive from the visible line ends outside the engraving. `path_histogram.csv` lists the frequencies of joint trajectory totals in half units. For each method and metric the script expands 321 trajectories in file order, resamples complete trajectories together across the three arms, and divides the summed totals by twice the number of sampled segments. The first comparator is a win over a parallel line. At fixed budgets each segment contributes its central hit indicator minus the average of the two parallel indicators. `path_counts.csv` gives the underlying win or line-hit counts. `path_background.csv` gives the reference-only position check. None of the predicted interior lines carries a human defect grade.

The same command reports the additional scale check (S2h). In `scale_strips.csv`, native is the signed difference. The pooled scale (global) is the median absolute deviation at each position across 760 calibration blocks. Mixed uses the root mean square of that scale and the local median absolute deviation of the six references. `scale_readers.csv` provides first-fit results on the fixed panels and unrestricted lists. These comparisons test whether changing scale improves the review order.

The right panel of Fig. 5 also limits each block to one first-pass location before selecting 747. In `distinct_blocks.csv`, `n` and `top` count the restricted positions and their first-place credits. The last column counts distinct blocks in the unrestricted list. These are anonymous strip totals. S2i also reports a separate all-block check with 1,536 locations.

Section S2j asks how many first-pass positions match their original block without matching any of the seven substitutes. The same script reads `exclusive_by_strip.csv`, verifies the unrestricted counts against Table IV and compares using the same rule on both passes with keeping the second list unmodified. The implementation in `qualification.exclusive_matches` removes ambiguous marks before one-to-one matching and does not refill the list.

## Reproduce Table V(b) and Figure 4

Run `python examples/reproduce_reader_results.py` with NumPy installed. The script reconstructs the Table V(b) point estimates by averaging three fits. Each fit provides counts at 366 list lengths in `figures/table_v_curves.csv`. For example, all 13 boundary sites on the original PatchCore list at length 243 in fit 1 also appeared on its column-matched list.

The script independently recovers the paired 95% intervals from `figures/table_v_block_histogram.csv`. Each row counts blocks with the same number of graded sites and the same total difference in hits across the 366 list lengths and three fits. For each comparison the script expands the frequencies in lexicographic order, samples whole blocks with replacement 20,000 times (NumPy PCG64, seed 20261212), and takes the 2.5th and 97.5th percentiles. This preserves the three fits together on each block. The script checks the resulting point estimates against the independent list counts. The intervals describe the sites graded by readers, conditional on the fitted models and lists.

For Figure 4, the script adds the change in same-block matches to the reduction in different-block matches at each density. The source file `figures/figure_4_counts.csv` also includes the 3- and 9-pixel checks reported in Supplement S2f. No roll images, coordinates or per-site grades are included.

## Reproduce Table V(a) and the common-panel comparison (S4g and S4h)

Run `python examples/reproduce_candidate_panel.py` with NumPy to display the panel counts, recompute the changes in mean AP and recover the confidence intervals for the weighted matched-minus-cross comparison from bootstrap frequencies.

The same script averages the three pairs of AP estimates on the intersection of all four panels (`common_candidates.csv`, 23 clear sites among 93). The last two fields refer to the original detector-specific panels, where the second reader's judgments replace the first reader's on the cross-read subset. No individual grade, location or production identifier is included.

All 345 previously nominated boundary candidates on the sampled blocks received grades. To score each detector, we required a nomination by a method using neither that detector nor the same-column pixel or local feature controls. Co-nominations were allowed. The resulting sets vary by detector. Each comparison keeps the locations fixed and uses the maximum within a disk of radius 8 pixels. Weighted AP uses the inverse block sampling fractions in S4g. R-precision uses the unweighted number of clear sites as the list length. For example, among 215 PatchCore candidates, 25 had clear boundary contact. The first 25 under the matched reference included 14, 13 and 15 such sites in the three fits. The corresponding counts before subtraction were 8, 10 and 10.

`figures/boundary_metrics.csv` gives per-fit aggregates. The filtered panel is called `other`, the unrestricted panel `full` and the remaining names denote sensitivity checks. Fit 0 ranks by nomination count. The file `slot_changes.csv` summarizes which rating categories entered or left the first R positions under matched subtraction.

`ap_change_histogram.csv` gives the frequencies of the 10,000 paired AP changes per detector for Table V(a) and S4h. The changes are rounded to 0.001 percentage points. The script reconstructs both percentiles, checks the reported precision against the full-precision limits and identifies comparisons for which it reads intervals directly from `boundary_intervals.csv`. This replays the percentile calculation. A new draw from the original sites would require the confidential scores, grades and block assignments.

For another graded panel use `average_precision`, `r_precision` and `paired_ap_draws` in [candidates.py](src/dual_queue/candidates.py). The first two return fractions. The third returns changes in percentage points and accepts the full frame of sampled blocks, including blocks with no eligible candidates.

## Figures

```bash
python figures/make_figure_4.py
python figures/make_figure_5.py
```

Figures 4 and 5 use the strip totals and list counts in Sections S2f–g. Figures 1–3, 6 and 7 contain production images or measurements and are omitted here. In the online repository the historical scripts and tables under `figures/archive/` use the numbering of an earlier draft. They are excluded from the submission ZIP.

## Other experiments and controls

- **Same-column subpixel repeat bank.** Blocks are grouped by strip and sensor column, registered to
  the group's median template by a subpixel translation (Lanczos-4 recrop) and scaled to the group's metal
  level. Six circumferential repeats imaged by the same sensor columns form the reference, which can reduce responses shared by blocks on one track.
- **Pixel residual D.** Point and optical-equivalent area branches of the signed residual,
  per-site MAD scaling, and empirical tail calibration (T_1/2 and T_1).
- **Local feature reference LF.** Frozen Wide-ResNet-50-2 features (layers 2–3, threefold
  input, 256-D random projection) compared only with the same six repeats, with a ±1-token search.
- **Same-column score differencing for learned detectors.** Subtracts the pixelwise median of the six same-column donor anomaly maps, reducing responses shared across a track; implementable in 44.8 MiB per strip with a nine-slot streaming ring buffer.
- **Review-budget allocation (U, S, B, R, Q).** Pixel-scale scores (U = D+INP or D+Di) and feature-scale scores (F from LF) are compared under pixel summation (U), unweighted summation (S = U+LF), scale-balanced summation (B = U/2+LF), recalibrated summation (R = T_1(U)+LF), and parallel quota splitting (Q = U ‖ LF), merged with pooled 8-px suppression (r = 8) in fixed-cut (deployment) and exact-budget (equal workload) modes.
- **Repeat scans and independent signal checks.** Q1 compares same-block and different-block matches on repeat scans. Q2 compares the number of marks per unit area across the field of view. P1 tests weak transplanted signals against sham placements. P2 follows natural scratches across the pattern.

- **External periodic-texture boundary check (Section VII-B, Supplement S7).** Column-restricted (dx = 0) vs multidirectional repeats on AITEX, plus archived pixel-scale tail-summation checks (D_pub+INP) on AITEX, LangFabric, and MVTec AD grid.

D and LF need no roll-specific network training: D is built from the scan's own same-column repeats with
per-site MAD scaling and empirical tail calibration, and LF compares frozen ImageNet features with the same
repeats. The optional pixel complements (INP-Former and Dinomaly) train on unlabeled blocks.

## Synthetic example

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

## Public-dataset check (Section VII-B, Supplement S7)

This check covers pixel-scale tail summation (Supplement S5a, D_pub+INP) only. AITEX, LangFabric and MVTec AD grid have
no sensor-column bank, LF or two-regime site lists, so they do not test the dual-queue split.

Download the data from the original distributors and keep their licenses:
[MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad) (category `grid`),
[AITEX fabric](https://www.aitex.es/afid/) and LangFabric (Y.-Q. Ni et al., *Sci. Data*, 2026,
doi: [10.1038/s41597-026-08651-9](https://doi.org/10.1038/s41597-026-08651-9)).
MVTec AD already has the expected layout; convert AITEX and LangFabric tiles to the same layout
(`train/good`, `test/<defect>`, `ground_truth/<defect>/<name>_mask.png`).

```bash
python examples/public_tail_summation.py --root /data/mvtec_ad --category grid --n-cal 5
# add a learned pixel score (e.g. INP-Former maps) to test the pixel sum in Supplement S5a:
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
within-stratum image bootstrap (1,000 resamples by default, as in Supplement S7; `--boot` changes it).
The example computes D_pub and DoG directly. Given native-size external INP maps, it also evaluates INP, D_pub+INP and DoG+INP, including their common-cap counts and the D_pub+INP minus DoG+INP contrast. PatchCore training, the P_4x columns, and the P_4x+INP cap and paired comparison require additional code and maps. The executable layout targets MVTec-style images. With five recorded grid calibrators, it recovers the published D_pub and DoG component counts (154 and 79 of 170); its realized normal rates are 146.50 and 90.64 marks/MP (Supplement S7: 146.4 and 91.1). The DoG+INP path has been checked on synthetic external maps. Its published component counts have not been independently reproduced with this example. External maps and manifests for reproducing all published configurations are not bundled.

## Supplement S5. Allocating slots across two spatial scales

The allocation experiment uses D and LF with the original learned maps. It is separate from the comparison of reference subtraction above.

Across review-budget rules (three-fit means where applicable, unified r = 8; Sections S5–S6 of the supplement), parallel quotas (Q) bring clear touching marks into short lists, scale-balanced summation (B = U/2+LF) matches Q closely in mean touching recall over K = 121–486 while leading at larger budgets, and pixel summation (U) preserves the deepest ranking for weak wall signals. Resident times are medians of three warm runs on 20 prelocalized blocks (48 GB L40S, batch 1; RTX 5060 staging controls appear in Section S6), extrapolated to 179,927 blocks.

| Tier / Rule | Pixel / Feature setup | L40S ms/block (h/roll) | Boundary hits at K=243 (mean recall over K=121–486) | Wall-113 fix / K=624 | Q1 A4 ΔR (1,536 pairs) |
|---|---|---:|---:|---:|---:|
| D ‖ LF (cold start) | D and LF, no roll-specific fitting | 77.1 (3.86) | 21 (70.0%) | 80 / 58 | 47.4 pp |
| INP Q (D+INP ‖ LF) | D+INP and LF, 1:1 split | 102.7 (5.13) | 26.0 (83.8%) | 94.0 / 68.0 | 59.2 pp |
| INP B (U/2+LF) | Scale-balanced sum | — | 24.0 (82.4%) | 95.0 / 71.0 | 57.3 pp |
| Di Q (D+Di ‖ LF) | D+Di and LF, 1:1 split | 178.5 (8.92) | 26.0 (81.4%) | 96.0 / 66.0 | 64.9 pp |
| Di B (U/2+LF) | Scale-balanced sum | — | 24.7 (81.6%) | 94.7 / 68.3 | 65.5 pp |
| INP+E ‖ P+Di | Four-model ensemble | 194.3 (9.71) | 23.0 (76.0%) | 87.7 / 69.3 | — (exploratory sample only) |

On an 8 GB RTX 5060, resident median full-pipeline times were 81.7 ms/block (4.1 h) for D ‖ LF, 159.1 ms/block (8.0 h) for D+INP ‖ LF, and 256.4 ms/block (12.8 h) for D+Di ‖ LF, versus 663.0 ms/block staged for the four-model ensemble (Section S6). With a nine-slot streaming ring buffer per column group, same-column differencing of two float32 learned maps requires 44.8 MiB for the largest 42-group strip (vs 20.40 GiB full-roll cache), matching the full cache bit for bit on both archived 20-query series.

## Evaluation sets and operators (quick reference)

Table III summarizes the main samples. The list below also includes the earlier allocation experiments in Supplement S5.

| Set | Content |
|---|---|
| Seams | 20 seams; 17 with edge references; 438 windows at 16 seams; 2,452 partial blocks at 11 seams; 297 four-reference windows in strips 6, 14, and 21 |
| Q1, exploratory | 1,000 random re-scan pairs in 573 column groups; 707 pairs in 280 groups with a different-block partner |
| Q1, confirmatory | 1,536 re-scan pairs, 8 in each of the other 192 column groups across 21 strips; 760 middle-zone guarded calibration blocks |
| Calibration | 1,024 random unlabeled blocks, 15.58 MP |
| Touch-28 | 28 clear block-touching defects (55 clear or faint) among 175 candidate centers sampled from 1,166 on 284 read blocks |
| Wall-85 | 85 wall defects confirmed among 94 historical wall candidates, in 79 of the 284 blocks |
| Holdout | 3 folds of 7 test strips; cuts from 716, 670, and 662 calibration blocks of the other 14 strips |
| Fresh-31 | 31 clear block-touching defects (92 clear or faint) among all 345 candidate centers on 124 stratified read blocks of 1,000 fresh random blocks (15.21 MP) |
| Fresh-28 | 28 wall defects confirmed in two blinded 30-item draws over 373 wall candidates on the same 124 fresh blocks (enriched stratified sample, not a random census) |
| Wall-113 | Holdout Wall-85 and Fresh-28 (Wall-85 scored in strip holdout, Fresh-28 with full-roll cuts) |
| Ladder-170 | Wall-85 signals extracted against other-column repeats and transplanted into two other strips each at four contrasts, with a sham control |
| Scratch-473 | 473 segments of 336 outer-metal-anchored scratch trajectories; 40 segments (33 trajectories) re-checked in the wrap-around zone |

| Term | Meaning |
|---|---|
| `U`, `S`, `B`, `R`, `Q` | Review-budget rules: U = pixel sum (D+INP or D+Di), S = unweighted sum (U+LF), B = scale-balanced sum (U/2+LF), R = recalibrated sum (T_1(U)+LF), Q = parallel quota split (U ‖ LF) |
| `A+B` | Tail-score sum: calibrated scores are added per pixel and form one queue |
| `A \|\| B` (‖) | Dual queue: one review budget split between two separate queues and merged in global quota order |
| r = 8 | Unified deployment merge: every method keeps its frozen peak threshold, then pooled 8-px suppression (closed Euclidean ball) across the merged list, with no refill at a fixed cut; used throughout the manuscript and Supplement Sections S1–S8 |
| r = 0 | Exact-coordinate merging; archived in Supplement Sections S1, S5, and S7 for comparison |
| Q1 | Same-block minus different-block match rates, with disjoint reference sets on the two passes |
| Q2 | Sharp/soft sensor-column quintile mark-density ratio (ρ_sharp) |
| P1 | Transplanted contrast ladder (Ladder-170) with isotonic half-recovery contrast α50 (κ50 in code API) |
| P2 | Outer-metal-anchored natural scratches (Scratch-473) |

## Repository layout

```
SUPPLEMENTARY_RESULTS.md   Sections S1–S8 of the manuscript supplement
src/dual_queue/
  candidates.py        AP and precision conditional on a fixed candidate set
  block_rank.py            score marks at corresponding locations across a track
  registration.py      subpixel registration, level scaling, same-column six-repeat bank
  same_column.py       Algorithm 1, including both reference controls and the substitute-block test
  pixel_residual.py    residual branches, per-site MAD, empirical tail calibration, score D
  local_feature.py     LF with Wide-ResNet-50-2 (and a fast seeded stand-in for tests)
  allocation.py        tail sum, 9x9 peaks, quota-ordered merge, fixed-cut/exact-budget, matching
  qualification.py     Q1 matching and different-block control, Q2 ratio, P1 ladder and half-recovery contrast
  public_eval.py       D_pub, DoG, component hits, calibrated cuts, and realized-rate caps
  synthetic.py         synthetic periodic line-scan roll (no production data)
examples/
  demo_synthetic_roll.py     pixel and feature branches and overlap checks on a synthetic roll
  reproduce_reader_results.py  Table V(b) estimates and paired intervals, plus Fig. 4
  reproduce_candidate_panel.py  S4g fit means and counts on the fixed panels
  reproduce_block_rank.py     Fig. 5, Table VI and shared-reference sensitivity
  reproduce_table_iv.py       paired strip bootstrap from public counts
  public_tail_summation.py   external dataset check on an MVTec-AD-style folder
figures/
  table_iv_counts.csv, table_v_curves.csv, table_v_block_histogram.csv
  figure_4_counts.csv, make_figure_4.py
  block_rank.csv, rank_by_strip.csv, reference_totals.csv, make_figure_5.py
  distinct_blocks.csv, common_candidates.csv, ap_change_histogram.csv
  workload_rows.csv, boundary_metrics.csv, boundary_intervals.csv, slot_changes.csv
  scale_strips.csv, scale_readers.csv
  path_histogram.csv, path_counts.csv, path_background.csv
  archive/                 historical plots and tables (online repository only)
tests/
  test_dual_queue.py, test_block_rank.py, test_candidate_rank.py
```

## Supplementary results

[SUPPLEMENTARY_RESULTS.md](SUPPLEMENTARY_RESULTS.md) holds the eight supplementary sections (Sections S1–S8) mirrored in the IEEE Access PDF Supplementary Material.

| Section | Content |
|---|---|
| [S1](SUPPLEMENTARY_RESULTS.md#s1-geometry-reference) | Scan geometry, design provenance, MAD leave-out support, and archived Eq. (10) tail-extrapolation equivalence |
| [S2](SUPPLEMENTARY_RESULTS.md#s2-rescan-intervention) | Confirmatory 192-group re-scan intervention (A0–A5), natural controls, exploratory replay, training-free peers, and extended training (Experiment B) |
| [S3](SUPPLEMENTARY_RESULTS.md#s3-probes-seams) | Paired 17-seam optical disagreement, P1 transplanted contrast ladder and bank ablations, and P2 natural scratch pairs |
| [S4](SUPPLEMENTARY_RESULTS.md#s4-reading-protocol) | Human reading protocol, inter-rater and substitution sensitivity, Fresh-28 provenance, and inverse-probability stratum weighting |
| [S5](SUPPLEMENTARY_RESULTS.md#s5-operating-points) | Four-rule allocation operating points and contrasts, complete 16-method tables, three-seed paired intervals, and unified r = 8 Q2 mark balance |
| [S6](SUPPLEMENTARY_RESULTS.md#s6-implementation-timing) | Training schedules, L40S numerical stability, RTX 5060 and L40S staging controls, and nine-slot streaming ring buffer verification |
| [S7](SUPPLEMENTARY_RESULTS.md#s7-external-datasets) | External periodic-texture datasets: AITEX column-restricted boundary condition and pixel-tail summation on AITEX, LangFabric, and MVTec AD grid |
| [S8](SUPPLEMENTARY_RESULTS.md#s8-failure-modes) | Failure modes, calibration burst concentration, and representative crops (Fig. S1) |

Representative crops appear in Fig. S1 of the PDF Supplementary Material and are omitted from the public repository due to proprietary-data restrictions.

## Data availability

The production roll scans, the design drawing, crops derived from them and models fitted to them are
proprietary and are not included. The synthetic periodic line-scan generator in `src/dual_queue/synthetic.py`
demonstrates the two-queue workflow (registration, repeat bank, D, LF, allocation, Q1, Q2 and P1).
The strict and guarded production Q1 pipelines and production-roll results require proprietary inputs. AITEX, LangFabric and MVTec AD are available from their original distributors.

## Citation

If you use this code, please cite the manuscript (volume and pages will be added on publication):

```bibtex
@article{kim2026samecolumn,
  author  = {Kim, Gunhyup and Jeong, Jongpil},
  title   = {Same-Column Referencing and Self-Overlap Qualification for Line-Scan Inspection of {MLCC} Gravure Rolls},
  journal = {IEEE Access},
  year    = {2026},
  note    = {Manuscript},
  url     = {https://github.com/gam5247/mlcc-roll-dual-queue-inspection}
}
```

## License

MIT, see [LICENSE](LICENSE).

The MIT copyright notice covers the software. The author list for the article appears in the manuscript.

