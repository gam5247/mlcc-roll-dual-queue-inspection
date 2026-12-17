# Same-Column Referencing and Self-Overlap Qualification for Line-Scan Roll Inspection

Reference implementation for the IEEE Access manuscript
**"Same-Column Referencing and Self-Overlap Qualification for Line-Scan Inspection of MLCC Gravure Rolls."**

Gunhyup Kim (Department of Systems Management Engineering) and Jongpil Jeong (Department of Smart Factory Convergence), Sungkyunkwan University, Suwon 16419, Republic of Korea.

An inspection system can repeatedly flag the same cell corner on different blocks of a gravure roll. We compare each block with six aligned repeats imaged by the same sensor columns. Subtracting their median score map suppresses a response shared across the track.

One scan supplies two checks. At a strip seam, two sets of sensor columns see the same surface. In the part of the scan that extends beyond one turn, we can match a detection to the same physical block or to a different block in the same columns. We use disjoint physical reference blocks on the two passes.

The package name `dual_queue` is retained for compatibility with the original implementation. The entry point for the two-pass comparison is `dual_queue.same_column`.

## Reproduce the main comparisons

From this directory, with NumPy installed, run

```bash
python examples/reproduce_table_iv.py
python examples/reproduce_block_rank.py
python examples/reproduce_reader_results.py
python examples/reproduce_candidate_panel.py
```

The first script compares recurrence on original and substitute blocks (Table IV) and reports the exclusion analyses (S2a), simultaneous intervals (S2b) and occupancy check (S2d). The second asks whether unmodified scores from other detectors identify the original block (Fig. 5) along with scaling checks, exclusive-match checks and the predicted-line comparison (Table VII, S2f–j and S3f). The third reproduces the workload and reader results, including the masked-list reading of changed marks (Fig. 4, Tables V(b) and VI, S4c and S4g). The fourth recomputes mean AP and counts among previously reviewed candidates (S4e and S4f) from per-fit aggregates. It reconstructs the weighted matched-minus-C-reader interval from bootstrap frequencies and reads the other reported intervals from stored estimates. No script needs production images or model weights for these calculations.

To analyze another pair of registered scans, start with [the paired test](src/dual_queue/same_column.py) and [the block comparison](src/dual_queue/block_rank.py).

## Supplementary results

[SUPPLEMENTARY_RESULTS.md](SUPPLEMENTARY_RESULTS.md) is the source for the six sections of the PDF supplement. Table and figure numbers refer to the manuscript.

See S2a for the exclusion analyses, S3a for the disjoint-strip check, S4a for reader sampling, S4e for the cross-column controls on graded sites, S4g for the reading of changed marks, and S5b–c for inference timing and streaming.

| Section | Content |
|---|---|
| [S1](SUPPLEMENTARY_RESULTS.md#s1-geometry-reference) | Scan Geometry, Pixel and Feature Controls, and Reference Construction |
| [S2](SUPPLEMENTARY_RESULTS.md#s2-rescan-intervention) | Prespecified Repeat-Scan Comparison on 192 Tracks, Occupancy, and Sensitivity |
| [S3](SUPPLEMENTARY_RESULTS.md#s3-probes-seams) | Seam Optical Disagreement, Signal Probes, and Predicted Scratch Paths |
| [S4](SUPPLEMENTARY_RESULTS.md#s4-reading-protocol) | Human Reading Protocol, Provenance, and Exploratory Ranking Analyses |
| [S5](SUPPLEMENTARY_RESULTS.md#s5-implementation-timing) | Training Schedules, Inference Timing, and Single-Detector Streaming Ring Buffer |
| [S6](SUPPLEMENTARY_RESULTS.md#s6-external-datasets) | External Line-Scan Boundary Condition (AITEX) |

## Results on one production roll

At 747 marks per pass on 1,536 held-out block pairs (first fit per detector), the six-block column-matched reference increased net repeatability over a six-block cross-column reference by 15.8 to 38.3 percentage points across four detectors. For PatchCore, substitute matches numbered 199 of 747 raw marks (A0), 213 under cross-column reassignment (A2), and seven after column-matched subtraction (A4). Original-block matches numbered 540, 489, and 569, respectively. We corrected the sign of the production crop update and repeated inference with the original weights (15.5 to 39.6 pp) and after refitting (S2a).

In a follow-up, two other detectors scored these locations on the second pass using their unmodified maps. For locations from PatchCore, the original block ranked first among eight in 39.8% of comparisons with raw selection, 39.9% with cross-column selection and 65.6% with matched selection. With one position on each of the same 1,536 blocks, the matched gain over reassignment narrowed to 3.2–5.8 pp across detectors (PatchCore, 44.4% to 49.7%), with all four simultaneous intervals excluding zero. The test measures block identity. A stable engraving variation can also be identifiable. Requiring an exclusive original-block match against a fixed raw second-pass list narrowed the A4-minus-A2 gain to 0.3–7.4 pp, with all four intervals including zero (S2j).

We also ranked 1,000 blocks from this roll and checked sites that had already been graded on 124 of them. In the first fit at 243 marks, column-matched PatchCore retained all 13 boundary sites found by its original scores and recovered nine more. For wall spots it retained six and recovered five more. These counts describe the graded sites, not the total number of flaws on the roll. The two site sets overlap and are scored separately.

For the pre-correction first PatchCore fit, one team member graded 100 shuffled marks. The reader knew the aim. The display hid detector identity, list membership, rank, score and prior grades. Among marks without an earlier boundary grade, 32 of 44 entering marks and 15 of 43 leaving marks showed clear contact with an engraved cell or its edge. This comparison covers positions that changed between the raw and matched lists on this roll.

**Retention after correction and refitting.** The corrected lists had 118 entering and 117 leaving marks using the original within-block 8-px exclusion. Maximum one-to-one overlap with the previous lists was 213/243 for raw and 219/243 for matched scores after coordinate adjustment. A prior sampled position may now occur in both lists or neither. The last two columns count original grades among positions retaining their original exclusive status. No sampled mark switched sides. Newly selected marks remain ungraded. These are retention counts, not new samples for a comparison of proportions.

| Earlier sample | Earlier list | Entering only | Leaving only | Both | Neither | Clear retained | No trace retained |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| No prior grade | entering | 29 | 0 | 7 | 8 | 21 | 3 |
| No prior grade | leaving | 0 | 33 | 1 | 9 | 10 | 21 |
| All | entering | 34 | 0 | 7 | 9 | 26 | 3 |
| All | leaving | 0 | 40 | 1 | 9 | 11 | 27 |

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

Choose a list length that all three arms can fill on each pass. The paper used 747 marks for 1,536 pairs. The default suppression and matching distances are 8 and 6 pixels, respectively. The code uses `R_wrong` for the paper’s substitute-block match fraction `R_diff`. `first` and `second` contain score, index into `plan.targets`, row and column. The original detector weights and production scans remain private.

### A minimal example of the three columns in Table IV(a)

Run this from the repository root with the package dependencies installed. The example uses deterministic score maps. Every block has a strong peak at a position shared by its track. Each target also has a weaker peak at its own position. Both passes see the same two signals.

```python
import sys
sys.path.insert(0, "src")
import numpy as np
from dual_queue.same_column import plan_references, inspect_scores

keys = [(0, track, row) for track in range(4) for row in range(24)]
targets = [key for key in keys if 8 <= key[2] < 16]
plan = plan_references(targets, keys)
mask = np.ones((48, 96), dtype=bool)

def scores(side, key):
    _, track, row = key
    field = np.zeros(mask.shape, dtype=np.float32)
    field[6, 6 + 15 * track] = 10
    if key in targets:
        field[32, 6 + 11 * (row - 8)] = 5
    return field

print("Rule    Original (%)   Substitute (%)   Net (pp)")
for rule, result in inspect_scores(plan, scores, mask, k=len(targets)).items():
    a, b = 100 * result["R_same"], 100 * result["R_wrong"]
    print(f"{rule:4s} {a:15.1f} {b:16.1f} {a-b:10.1f}")
```

At one mark per target on average, A0 and A2 select the stronger track peak. All of those marks recur on substitutes. A4 cancels that peak and selects the weaker mark, which recurs only on its original block. This example checks the matching rule on a constructed input. To recover the measured rates, run the next script.

## Reproduce Table IV

Run `python examples/reproduce_table_iv.py` from the repository root with NumPy installed. This takes no image data, trained models or GPU. The script reads `figures/table_iv_counts.csv`. Each row gives a model, reference arm, anonymous strip index, number of first-pass marks, and two match counts. The same mark can match both the original and the substitute block.

For the post hoc occupancy check in S2d, `reproduce_table_iv.py` reads `figures/occupancy_by_strip.csv`. Each anonymous strip row contains the first-pass mark count and the counts `m_same`, `C_same`, `m_diff` and `C_diff` for one detector and arm (A0, A2 or A4). The script verifies the mark and match counts against Table IV, then pools them across strips. C sums the smaller mark count in each block pair, the maximum possible matches before testing location. The fraction m/C reports how many of those pairs coincide within 6 px. For PatchCore A4 this gives 569/601 (94.68%) for original blocks and 7/203 (3.45%) for substitutes (Table IV(c)), whereas Table IV(a) divides both match counts by all 747 first-pass marks.

The script also reconstructs the simultaneous intervals across eight contrasts in S2b using `reference_totals.csv`. It recomputes the three rates for each detector under the raw (A0), roll-wide (A1), other-column (A2), matched (A4) and pooled-track references. It then resamples 21 whole strips jointly across conditions, with replacement, 10,000 times. Rates use the pooled counts within a draw. The paired percentile intervals are conditional on the fitted models and original lists. For example, PatchCore has 569 same-block and 7 different-block matches under A4, versus 489 and 213 under A2. Its net gain is (80 + 206) / 747 = 38.3 percentage points.

For S2a, `figures/table_iv_sensitivity.csv` contains anonymous A2 and A4 counts for four exclusions. The analyses omit the preliminary strips (18 strips retained, 658 marks per pass), strip 18 (20 strips, 712 marks), the 14 tracks with previously cached references (21 strips, 693 marks), or all permutation cycles touching those tracks (15 strips, 459 marks). In the third analysis, A2 rotates the surviving sets within each strip. The fourth retains the original A2 and A4 assignments. The script resamples the retained strips jointly 10,000 times per analysis. Each rate uses the corresponding arm's first-pass count. The resulting intervals condition on the selected lists. Choosing new lists requires the private rankings.

## Reproduce Figure 5 and Table VII

Run `python examples/reproduce_block_rank.py` with NumPy installed. Run `python figures/make_figure_5.py` with Matplotlib to generate the vector plot. The script computes the credit for ranking first, including fractional ties. The two observers are averaged *after* each ranks the eight blocks. In `block_rank.csv`, pass 1 means that the first pass supplies the locations and the second supplies the scores. Columns ending in `_ctrl` use other positions of similar edge strength. Each strip row contains sums of credits and the number of marks. `rank_by_strip.csv` supplies the same test at each list length. The supplementary checks use seed 20261213 except for the comparison against the pooled template, which reuses the Table IV draws. `reference_totals.csv` includes the two pairings of the four fixed lists and the per-track pooled template.

For your own registered test maps, call `dual_queue.block_rank.block_rank(plan.targets, marks, read_second, mask, radius=6)`. Use the first-pass peaks returned by `same_column` and a function mapping a physical block key to a second-pass map from another detector. Each row gives first-place credit and pairwise wins. No personnel, production identifiers or raw score maps are in the examples.

For Table VII the 451 selected paths derive from the visible line ends outside the engraving. `path_histogram.csv` lists the frequencies of joint trajectory totals in half units. For each method and metric the script expands 321 trajectories in file order, resamples complete trajectories together across the three arms, and divides the summed totals by twice the number of sampled segments. The first comparator is a win over a parallel line. At fixed budgets each segment contributes its central hit indicator minus the average of the two parallel indicators. `path_counts.csv` gives the underlying win or line-hit counts. `path_background.csv` gives the reference-only position check. None of the predicted interior lines carries a human defect grade. Table VII uses original trajectory order. The grouped public histogram changes the order of trajectory resampling and moves the endpoints of the win-rate intervals by up to 0.14 pp. S3f reports both sets of endpoints. The point estimates agree exactly.

The same command reports the additional scale check (S2h). In `figures/scale_strips.csv`, A2 shifts entire column groups in the primary test while preserving each target’s slot. The native scale uses the signed difference. The pooled scale (global) is the median absolute deviation at each position across 760 calibration blocks. Mixed uses the root mean square of that scale and the local median absolute deviation of the six references. In `figures/scale_readers.csv`, C-reader shifts banks among individual targets in column order. The reader results cover the first fit on the fixed panels and unrestricted lists. These comparisons test whether changing scale improves the review order.

For the first fit, `examples/reproduce_block_rank.py` checks all 40 rows of `figures/same_density.csv` against the available repeat-scan and reader counts at 16 and 32 marks/MP (373/243 and 747/486 marks, respectively). Scaled repeat-scan counts at 16 and scaled reader counts at 32 come from this file alone.

Figure 5(b) compares three first-pass lists (S2i). The unrestricted list retains 747 marks. The second keeps only the best mark per block before selecting 747. In `distinct_blocks.csv`, `n` and `top` count the restricted positions and first-place credits. The last column counts distinct blocks in the unrestricted list. The third list takes one maximum on **all 1,536 blocks**, fixing block identity across arms. For this series, `figures/all_blocks_by_strip.csv` gives `n` and `top` by anonymous strip, model and arm. The `figure_data()` function in `examples/reproduce_block_rank.py` pools these credits and computes paired strip intervals. `figures/make_figure_5.py` calls the same function to plot the third series as purple diamonds. For EfficientAD-S the gain is +3.2 pp [1.3, 5.1] pointwise, with simultaneous limits [0.51, 5.87].

For the fixed blocks in S2i, `fixed_block_contrasts()` compares the same-column selection (A4) with raw scores (A0), the global median of 760 calibration maps (A1), and a reassignment of the six references (A2). The second pass uses the unmodified scores of the same two evaluating detectors throughout. The function returns pointwise intervals and a simultaneous band for the 12 contrasts using the same 10,000 paired draws over 21 strips. Figure 5(b) shows the pointwise A4 minus A2 contrast.

Section S2j asks how many first-pass positions match their original block without matching any of the seven substitutes. The same script reads `exclusive_by_strip.csv`, verifies the unrestricted counts against Table IV, and compares applying the same rule on both passes against holding the second list fixed at raw detections. The implementation in `qualification.exclusive_matches` removes ambiguous marks before one-to-one matching and does not refill the list.

## Reproduce Figure 4, Table V(b) and Table VI

Run `python examples/reproduce_reader_results.py` with NumPy installed. The script reconstructs the Table V(b) point estimates by averaging three fits. Each fit provides counts at 366 list lengths in `figures/table_v_curves.csv`. For example, all 13 boundary sites on the original PatchCore list at length 243 in fit 1 also appeared on its column-matched list.

The script independently recovers the paired 95% intervals from `figures/table_v_block_histogram.csv`. Each row counts blocks with the same number of graded sites and the same total difference in hits across the 366 list lengths and three fits. For each comparison the script expands the frequencies in lexicographic order, samples whole blocks with replacement 20,000 times (NumPy PCG64, seed 20261212), and takes the 2.5th and 97.5th percentiles. This preserves the three fits together on each block. The script checks the resulting point estimates against the independent list counts. The intervals describe the sites graded by readers, conditional on the fitted models and lists.

For Figure 4, the script adds the change in same-block matches to the reduction in different-block matches at each density. The source file `figures/figure_4_counts.csv` also includes the 3- and 9-pixel checks reported in Supplement S2f. No roll images, coordinates or per-site grades are included.

For the historical pre-correction lists in Table VI and S4g the script reads `figures/changed_marks.csv`. It reports all four grades, then computes the difference in clear-contact proportions from the two samples drawn without replacement. The interval applies to marks unique to the two lists. It conditions on this reader and these lists. For the descriptive block analysis, each block with at least one eligible sampled mark contributes equally.

## Reproduce Table V(a) and the common-panel comparison (S4e and S4f)

Run `python examples/reproduce_candidate_panel.py` with NumPy to display the panel counts, recompute the changes in mean AP and recover the confidence intervals for the weighted matched-minus-cross comparison from bootstrap frequencies.

The same script averages the three pairs of AP estimates on the intersection of all four panels (`common_candidates.csv`, 23 clear sites among 93). The last two fields refer to the original detector-specific panels, where the second reader's judgments replace the first reader's on the cross-read subset. No individual grade, location or production identifier is included.

All 345 previously nominated boundary candidates on the sampled blocks received grades. To score each detector, we required a nomination by a method using neither that detector nor the same-column pixel or local feature controls. Co-nominations were allowed. The resulting sets vary by detector. Each comparison keeps the locations fixed and uses the maximum within a disk of radius 8 pixels. Weighted AP uses the inverse block sampling fractions in S4e. R-precision uses the unweighted number of clear sites as the list length. For example, among 215 PatchCore candidates, 25 had clear boundary contact. The first 25 under the matched reference included 13, 13 and 14 such sites in the three fits. The corresponding counts before subtraction were 8, 9 and 10.

`figures/boundary_metrics.csv` gives per-fit aggregates. The filtered panel is called `other`, the unrestricted panel `full` and the remaining names denote sensitivity checks. Fit 0 ranks by nomination count. The file `slot_changes.csv` summarizes which rating categories entered or left the first R positions under matched subtraction.

`ap_change_histogram.csv` gives the frequencies of the 10,000 paired AP changes per detector for Table V(a) and S4f. The changes are rounded to 0.001 percentage points. The script reconstructs both percentiles, checks the reported precision against the full-precision limits and identifies comparisons for which it reads intervals directly from `boundary_intervals.csv`. This replays the percentile calculation. A new draw from the original sites would require the confidential scores, grades and block assignments.

For another graded panel use `average_precision`, `r_precision` and `paired_ap_draws` in [candidates.py](src/dual_queue/candidates.py). The first two return fractions. The third returns changes in percentage points and accepts the full frame of sampled blocks, including blocks with no eligible candidates.

## Figures

```bash
python figures/make_figure_4.py
python figures/make_figure_5.py
```

Both commands write PDFs to `figures/out/`. Figures 4 and 5 use the strip totals and list counts in S2f, S2g and S2i. Figures 1–3, 6 and 7 contain production images or measurements and are omitted here. In the online repository the historical scripts and tables under `figures/archive/` use the numbering of an earlier draft. They are excluded from the submission ZIP.

## Controls and additional checks

- **Same-column subpixel repeat bank.** Blocks are grouped by strip and sensor column, shifted using
  a translation estimated against the group's median template (Lanczos-4 recrop) and scaled to the group's
  metal level. Six circumferential repeats imaged by the same sensor columns form the reference, which can
  reduce responses shared by blocks on one track. The released `registration.py` routine uses phase
  correlation followed by `findTransformECC` refinement (`BORDER_REFLECT_101`, 4-px limit) to illustrate
  the preprocessing interface (synthetic RMS 17.800 to 0.406). Production used a single linearized
  translation update (`BORDER_REFLECT`, 1.5-px limit), now using `cy0 - dy, cx0 - dx`.
  Sections S1b and S2a document the sign correction and the mask sensitivity.
- **Pixel residual D.** Point and optical-equivalent area branches of the signed residual,
  per-site MAD scaling, and empirical tail calibration (T_1/2 and T_1).
- **Local feature reference LF.** Frozen Wide-ResNet-50-2 features (layers 2–3, threefold
  input, 256-D random projection) compared only with the same six repeats, with a ±1-token search.
- **Single-detector storage (S5c).** For PatchCore, nine slots per group plus shared scratch use 22.402 MiB on the largest 42-group strip. The index check covered 179,927 queries. An archival pre-correction replay compared 304,280 FP32 values on 20 queries and matched the cached results byte for byte.
- **Signal checks (S3).** P1 compares transplanted wall spots with unscaled sham profiles. P2 traces each scratch in one view and measures it in the other. S3d also reports the subset traced on the first turn and measured on the second.
- **External check (S6a).** At r = 8, AITEX column-restricted and multidirectional repeats hit 55 and 46 of 94 components at different workloads (21,939 vs 5,344 marks). At K = 2,012 marks (16 marks/MP) they hit 27 and 42 (+16.0 pp [3.4, 28.3]), and at K = 4,024 marks (32 marks/MP) they hit 39 and 45 (+6.4 pp [−5.5, 17.8]).

## Synthetic example

```bash
python examples/demo_synthetic_roll.py            # synthetic roll, lightweight LF encoder, CPU, a few seconds
python examples/demo_synthetic_roll.py --use-wrn  # LF with the frozen ImageNet Wide-ResNet-50-2 of the paper
pytest -q
```

The demo simulates one strip with eight sensor-column groups and eight re-scanned surfaces per group. It illustrates registration, D, LF, the repeat-scan comparison and the transplant ladder. The default encoder is a lightweight stand-in. The production test uses separate per-pass MAD pools and guarded calibration. Additional demo outputs are described under [Archived earlier allocation modules](#archived-earlier-allocation-modules).

## Evaluation sets and operators (quick reference)

| Set | Content |
|---|---|
| Seams | 20 seams, 17 with edge references, 438 windows at 16 seams, 297 four-reference windows in strips 6, 14, and 21, plus 297 disjoint-strip check windows in strips 5, 11, and 18 |
| Development | 1,000 random re-scan pairs in 573 column groups, including 707 pairs in 280 groups with a different-block partner |
| Confirmatory | 1,536 re-scan pairs, 8 in each of the other 192 column groups across 21 strips, with 760 middle-zone guarded calibration blocks |
| Calibration | 1,024 random unlabeled blocks, 15.58 MP |
| Historical boundary sites (Touch-28) | 28 clear contacts (55 clear or faint) among 175 candidates sampled from 1,166 on 284 blocks |
| Wall-85 | 85 reader-confirmed wall spots among 94 historical candidates on 79 of the 284 blocks |
| Fresh-31 | 31 clear contacts (92 clear or faint) among 345 candidates on 124 blocks sampled by stratum from 1,000 random blocks (15.21 MP) |
| Fresh-28 | 28 reader-confirmed wall spots from two enriched samples of 30 sites each, drawn from 373 nominations on those 124 blocks |
| P1 transplanted spots | Each Wall-85 profile was extracted against other-column repeats and placed on two blocks on other strips (170 placements, four contrasts and a sham control). |
| P2 natural scratches | 473 segments of 336 scratch trajectories anchored on outer metal, including 40 segments (33 trajectories) rechecked in the wrap-around zone |

| Term | Meaning |
|---|---|
| r = 8 | Suppress further peaks within 8 px on the same block. Fixed cuts receive no refill. Equal workloads keep the first K accepted marks. |
| r = 0 | Merge exact duplicates only (S4d and S6a). |
| R_same, R_diff | One-to-one matches within 6 px on the original or substitute blocks, divided by the number of first-pass marks. |
| ΔR | Original minus substitute match rate in percentage points. |
| P1 | Transplanted contrast ladder with archival pre-correction isotonic half-recovery contrast α50 (κ50 in code API) |
| P2 | Outer-metal-anchored natural scratches |

Table III(b) distinguishes four cross-column controls. Each selects references within a strip.

| Control | How references are reassigned |
|---|---|
| A2 | Shift by half the number of column groups in the repeat-scan test, keeping each target's slot within its group. |
| C-reader | Shift whole banks by half the number of reader-study targets in column order. |
| C-trans | Shift by half the number of transplant placements in column order, reusing the pre-transplant banks across contrasts. |
| C-pixel | For D and LF, choose the other track nearest to `(x + 1,948) mod 3,896` and take its six nearest rows. |

The first three shifts are cyclic and round down to a whole number of groups, targets or placements.

## Repository layout

```
SUPPLEMENTARY_RESULTS.md   Sections S1–S6 of the manuscript supplement
src/dual_queue/
  candidates.py        AP and precision conditional on a fixed candidate set
  block_rank.py            score marks at corresponding locations across a track
  registration.py      subpixel registration, level scaling, same-column six-repeat bank
  same_column.py       Algorithm 1, including both reference controls and the substitute-block test
  pixel_residual.py    residual branches, per-site MAD, empirical tail calibration, score D
  local_feature.py     LF with Wide-ResNet-50-2 (and a fast seeded stand-in for tests)
  allocation.py        9x9 peak extraction, suppression and matching
  qualification.py     map subtraction, repeat-scan matching, P1 ladder and half-recovery contrast
  public_eval.py       D_pub, DoG, component hits, calibrated cuts, and realized-rate caps
  synthetic.py         synthetic periodic line-scan roll (no production data)
examples/
  demo_synthetic_roll.py     pixel and feature branches and overlap checks on a synthetic roll
  public_tail_summation.py   archived pixel-score combination example
  reproduce_reader_results.py  Fig. 4, Table V(b) and the follow-up in Table VI
  reproduce_candidate_panel.py  S4e–f fit means and counts on the fixed panels
  reproduce_block_rank.py     Fig. 5, Table VII and shared-reference sensitivity
  reproduce_table_iv.py       paired strip bootstrap from public counts
figures/
  table_iv_counts.csv, table_iv_sensitivity.csv, occupancy_by_strip.csv, exclusive_by_strip.csv
  table_v_curves.csv, table_v_block_histogram.csv
  figure_4_counts.csv, make_figure_4.py
  block_rank.csv, rank_by_strip.csv, reference_totals.csv, make_figure_5.py
  distinct_blocks.csv, all_blocks_by_strip.csv, common_candidates.csv, ap_change_histogram.csv
  workload_rows.csv, boundary_metrics.csv, boundary_intervals.csv, slot_changes.csv
  changed_marks.csv
  scale_strips.csv, scale_readers.csv, same_density.csv
  path_histogram.csv, path_counts.csv, path_background.csv
  archive/                 historical plots and tables (online repository only)
tests/
  test_dual_queue.py, test_block_rank.py, test_candidate_rank.py, test_same_column.py
```

## Grading instructions in the original language

Supplement S4a gives the English rubrics and the English prompts for screener B. The Korean excerpts below preserve the instructions used to judge the images. They omit file paths, job scheduling, and project instructions. The screeners helped select wall candidates. Human readers assigned the grades. The separate reading in Table VI used no model screen.

<details>
<summary>Wall candidate screening (S4a, November 27–28)</summary>

**Single crops, both screeners.** The description and examples of normal patterns were the same for A and B.

> 조각: 원본 41×41화소를 5배로 키움. 가장자리의 노란 눈금 네 개가 가리키는 가운데(약 ±8원화소, 확대 그림에서 ±40화소)만 본다. 검은 육각형이 셀, 셀 사이 밝은 선이 벽, 넓은 밝은 회색이 금속면, 긴 검은 막대는 블록 아래 막대다.
>
> 정상 무늬(자국 아님): 셀 바닥 가운데의 희미한 가로 줄, 조각 전체를 위아래로 관통하는 가는 세로 줄무늬(센서), 셀·벽·막대의 정상 모양.

**Recording rule, A.** The final parenthesis was absent in B.

> 기록: 가운데에 보이는 자국의 뚜렷함 0(없음)·1(희미하지만 있음)·2(분명)과 종류 s(긁힘·선), p(어두운 파인 점), w(밝은 점·밝은 얼룩), b(블록 테두리나 막대의 돌기·덩어리·이 빠짐), c(셀 막힘·벽 끊김·셀 모양 이상). 가운데 자국이 블록(셀·벽·막대)에 닿으면 종류 뒤에 +를 붙인다(금속면에만 있으면 없음).

**Paired crops, B.**

> 각 쌍은 같은 자리를 왼쪽·오른쪽 두 조각으로 보여 준다. 한쪽은 검사 대상, 다른 쪽은 같은 롤의 이웃 반복 블록들로 만든 정상 기준이며 어느 쪽인지는 무작위다.
>
> 쌍마다: 두 조각 사이에 셀·벽·테두리·막대 모양이나 밝기의 실제 차이가 있는가? 0(차이 없음), 1(희미한 차이), 2(분명한 차이). 차이가 있으면 '이상해 보이는 쪽'(L 또는 R)과 종류(c 셀·벽 모양, s 선, p 어두운 점, w 밝은 점, b 테두리 돌기·이 빠짐). 정상 기준은 여러 블록의 중앙값이라 약간 매끈하고 잡음이 적다는 점만으로는 차이로 보지 마라. 가는 세로 줄무늬(센서)도 차이가 아니다.

**Seven crops, A.** The first assignment included this question within the panel design instructions. The second assignment specified the same seven-crop task. Both assignments described candidate selection. There is no separately logged image-only prompt for A.

> 각 후보 자리에 대해 검사 블록과 같은 열의 실제 이웃 반복 6개(참고에 쓴 것들, 중앙값 아님)를 같은 자리 41×41(또는 적절한 크기) 조각 일곱 개로 잘라 무작위 순서로 한 줄에 놓고, 판독자에게 '이 자리에서 다른 여섯과 다른 결함이 있는 조각이 있으면 번호와 종류, 없으면 없음'을 묻는다. 검사 블록의 위치는 가린다.

</details>

<details>
<summary>Human follow-up on changed marks (Table VI and S4g)</summary>

**On-screen instruction.** The reader judged the right-hand circle. The wider image on the left helped establish the direction of the trace. The numbers are response keys.

> 오른쪽 원 안만 판독하세요. 왼쪽 사진은 자국의 방향을 볼 때 참고하세요.
>
> 원 안에 보이는 자국이 검은 셀이나 그 테두리에 닿으면 1, 닿는지 애매하면 2, 금속면에만 있으면 3, 자국이 없으면 0을 누르세요.

</details>

## Data availability

The production roll scans, the design drawing, crops derived from them and models fitted to them are
proprietary and omitted. The four reproduction scripts use anonymous aggregates. The synthetic example uses generated scans. AITEX is available from its [original distributor](https://www.aitex.es/afid/).

## Citation

If you use this code, please cite the manuscript. Volume and page numbers will be added on publication.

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

## Archived earlier allocation modules

The repository and Python package retain the name `dual_queue` for compatibility with earlier experiments. `src/dual_queue/allocation.py` implements the archived review-budget allocation rules, and `examples/public_tail_summation.py` illustrates a separate pixel-score combination experiment. The synthetic demo retains optional allocation and column-balance outputs for compatibility. These outputs fall outside the single-detector reference comparisons reported in the article. The original allocation experiments used the pre-correction cache.
