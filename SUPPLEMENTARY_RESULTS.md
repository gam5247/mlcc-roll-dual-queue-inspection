# Supplementary Material (Sections S1–S8)

Companion tables and verification details for the IEEE Access manuscript *Same-Column Referencing and Self-Overlap Qualification for Line-Scan Inspection of MLCC Gravure Rolls* (Gunhyup Kim and Jongpil Jeong). The main repeat-scan test was specified before scoring the held-out groups. Sections S2f–h, S3e–f and S4e–g report follow-up analyses, including previously graded sites on the same roll. Production scans are proprietary and are not part of this repository.

Method keys: D pixel residual, LF local feature reference, INP INP-Former, P PatchCore (threefold input), E EfficientAD-S, Di Dinomaly. In review-budget allocation, U denotes the pixel-scale sum (D+INP or D+Di, Section S5a), S the unweighted sum (U+LF), B the scale-balanced sum (U/2+LF), R the recalibrated sum (T_1(U)+LF), and Q the parallel quota split (U ‖ LF, default 1:1). Unless r = 0 (exact-coordinate merge) is stated, every method uses unified pooled 8-px suppression (r = 8). Fixed cuts are not refilled; equal-workload lists refill from the full ranked stream. Table III in the article summarizes the main samples (see the quick reference in [README.md](README.md)).

| Section | Content |
|---|---|
| [S1](#s1-geometry-reference) | Scan geometry, design provenance, MAD leave-out support, and archived Eq. (10) tail-extrapolation equivalence |
| [S2](#s2-rescan-intervention) | Confirmatory 192-group re-scan intervention (A0–A5), natural controls, exploratory replay, training-free peers, and extended training (Experiment B) |
| [S3](#s3-probes-seams) | Paired 17-seam optical disagreement, P1 transplanted contrast ladder and bank ablations, and P2 natural scratch pairs |
| [S4](#s4-reading-protocol) | Human reading protocol, inter-rater and substitution sensitivity, Fresh-28 provenance, and inverse-probability stratum weighting |
| [S5](#s5-operating-points) | Four-rule allocation operating points and contrasts, complete 16-method tables, three-seed paired intervals, and unified r = 8 Q2 mark balance |
| [S6](#s6-implementation-timing) | Training schedules, L40S numerical stability, RTX 5060 and L40S staging controls, and nine-slot streaming ring buffer verification |
| [S7](#s7-external-datasets) | External periodic-texture datasets: AITEX column-restricted boundary condition and pixel-tail summation on AITEX, LangFabric, and MVTec AD grid |
| [S8](#s8-failure-modes) | Failure modes, calibration burst concentration, and representative crops (Fig. S1) |

<a id="s1-geometry-reference"></a>

## Section S1. Scan Geometry, Reference Construction, and Archived Calibration Equivalence

### S1a. Design provenance and preliminary scan footprint

Locked algorithmic constants were fixed prior to the final evaluation campaigns. The three-strip preliminary scan covered portions of strips 6, 14, and 21; the footprint table counts evaluation sites whose rounded physical block center fell inside that preliminary acquisition footprint (Wall-85: 2/85, Fresh-28: 0/28, Fresh-31: 1/31, exploratory Q1 first/second capture: 102/1,000 and 97/1,000, guarded calibration: 0/760, P1 donor/target: 4/170 and 1/170). Counts describe acquisition overlap rather than parameter optimization.

| Setting | First recorded use | Selection basis and sensitivity |
|---|---|---|
| Six vertical neighbors | Three-strip scan (strips 6, 14, and 21) | Three repeats per side; 3 / 6 / 12 comparisons gave 50 / 60 / 57 half-contrast P1 hits (Section S3). |
| Gaussian width, σ = 3 px | Optical integration on strips 6, 14, and 21 | Area-branch integration scale. Registration is assessed separately in S3c. |
| MAD floors, ε_e = 0.6, ε_a = 0.02 | Initial 21-strip pass (179,927 eligible blocks) | Native gray-level residual and gain-scaled optical-equivalent area; no separate optimization split was recorded. |
| Merge radius, r = 8 px | After Fresh-28 grading, before Fresh-31 export | Matches the 8-px site-matching radius; Section S5 compares r = 0 and r = 8. |

### S1b. Per-site MAD support and leave-out sensitivity

Across the 720 column groups holding calibration or evaluation blocks, full-strip MAD support spans 238–267 valid residual blocks per group (median 266.0). Direct overlap with read blocks (408 blocks) or all evaluation blocks (1,284 blocks) accounts for at most 1.9% or 3.4% of a group, respectively. Under leave-out exclusions (`strict_read` and `strict_all`), a block remains in the MAD pool only if both the block and all six of its repeat inputs lie outside the excluded set. Fast 128-anchor preparation draws 128 guarded centers per group across three draws (22.56–22.76 s vs 48.19 s full-strip; median column arc 0.63–0.66 of one revolution; union arc 0.90–0.97).

| MAD condition | Eligible groups | Min / median / max blocks | Preparation (s) |
|---|---:|---:|---:|
| Full support (`full`) | 720 | 238 / 266.0 / 267 | 48.19 |
| Read blocks + inputs excluded (`strict_read`) | 720 | 198 / 266.0 / 267 | — |
| All eval blocks + inputs excluded (`strict_all`) | 720 | 161 / 241.0 / 267 | — |
| 128 guarded anchors (3 draws, r1–r3) | 720 | 128 / 128.0 / 128 | 22.56–22.76 |

Removing all 1,284 evaluation blocks and their repeat inputs changed Wall-113 recall by at most two sites and Fresh-31 clear recall (K = 243) by at most one site across all nine D-based configurations (r = 8). First-sample leaders and Fresh-31 leaders (D+INP ‖ LF and D+Di ‖ LF) were unchanged under both leave-out rules.

| Method | Full Hold. T / W | strict_all Hold. T / W | strict_read Hold. T / W | Fresh clear (full / all / read) | Wall-113 (full / all / read) | 128-anchor Fresh / W113 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| D | 13 / 68 | 13 / 67 | 13 / 68 | 11 / 10 / 11 | 83 / 82 / 83 | 10–11 / 82–84 |
| D+INP | 17 / 80 | 17 / 80 | 17 / 80 | 16 / 16 / 16 | 97 / 97 / 97 | 16–17 / 98–100 |
| D+Di | 19 / 80 | 20 / 80 | 20 / 80 | 20 / 20 / 20 | 101 / 101 / 101 | 19 / 100–101 |
| D+INP+LF | 23 / 80 | 24 / 80 | 23 / 80 | 21 / 21 / 21 | 96 / 96 / 96 | 21–23 / 96–97 |
| D ‖ LF | 22 / 65 | 22 / 64 | 22 / 65 | 21 / 20 / 20 | 80 / 78 / 79 | 21 / 81–83 |
| D+INP ‖ LF | 23 / 77 | 23 / 77 | 23 / 77 | 26 / 26 / 26 | 94 / 95 / 95 | 26 / 95–96 |
| D+Di ‖ LF | 26 / 77 | 25 / 78 | 26 / 78 | 26 / 26 / 26 | 96 / 97 / 97 | 26 / 96–99 |
| D+Di+LF | 23 / 77 | 23 / 77 | 23 / 77 | 24 / 23 / 23 | 98 / 98 / 98 | 24 / 98–100 |
| D+LF | 21 / 75 | 21 / 74 | 22 / 74 | 19 / 18 / 18 | 93 / 91 / 92 | 18–19 / 89–91 |

### S1c. Archived Eq. (10) above-maximum tail-extrapolation equivalence

An archived implementation of the pixel residual score D applied a logarithmic extrapolation above the calibration maximum m = max(C) to each branch before taking the branch maximum: T*(v; C) = T_1/2(v; C) + log(1 + (v − m) / max(m − m', 1e−6)) for v > m, and T*(v; C) = T_1/2(v; C) for v ≤ m, where m' is the next distinct value in C below m. Replacing T* with unextrapolated T_1/2 leaves the final score S_D = T_1(V; C_V), its local maxima, its calibration cutoffs, and every downstream ranking identically unchanged.

Let N = |C_pt| = |C_ar| = 15,579,136 be the number of calibration inner-mask pixels, with branch maxima m_pt = max(C_pt) and m_ar = max(C_ar) occurring with multiplicities k_pt ≥ 1 and k_ar ≥ 1, respectively.

1. **Calibration multiset identity.** Every calibration pixel u satisfies R_pt(u) ≤ m_pt and R_ar(u) ≤ m_ar, so the condition v > m never triggers on calibration pixels. Hence T*(R_pt(u); C_pt) = T_1/2(R_pt(u); C_pt) and T*(R_ar(u); C_ar) = T_1/2(R_ar(u); C_ar) at every calibration pixel, so the combined calibration multiset C_V of V = max(T*(R_pt), T*(R_ar)) is element-for-element identical to that of V_0 = max(T_1/2(R_pt), T_1/2(R_ar)). Because k_pt ≥ 1 and k_ar ≥ 1, its maximum satisfies m_V = max(C_V) = max(−log((k_pt + 0.5)/(N + 1)), −log((k_ar + 0.5)/(N + 1))) ≤ −log(1.5 / (N + 1)).

2. **Interior query pixels.** For any query pixel u with R_pt(u) ≤ m_pt and R_ar(u) ≤ m_ar, neither branch triggers the extrapolation term, so V(u) = V_0(u) and T_1(V(u); C_V) = T_1(V_0(u); C_V).

3. **Exceedance query pixels.** For any query pixel u where at least one branch strictly exceeds its calibration maximum (R_pt(u) > m_pt or R_ar(u) > m_ar), that branch has zero calibration entries greater than or equal to it, giving unextrapolated tail −log(0.5 / (N + 1)) > −log(1.5 / (N + 1)) ≥ m_V. Because log(1 + (v − m) / gap) > 0 for v > m, we have V(u) > V_0(u) > m_V. Both V(u) and V_0(u) therefore exceed every element of C_V, yield count zero in Eq. (9), and map under the outer transform to the exact same ceiling T_1(V(u); C_V) = T_1(V_0(u); C_V) = log(N + 1).

Thus S_D(u) is mathematically identical at every pixel under T* and T_1/2. The public reference implementation retains `TailCalibration.tstar` for compatibility with archived unit tests.

<a id="s2-rescan-intervention"></a>

## Section S2. Confirmatory 192-Group Re-Scan Intervention, Natural Controls, and Extended Training

### S2a. Locked 192-group protocol and donor geometry

The confirmatory re-scan test was locked prior to inference (2026-12-12 UTC, NumPy seed `20261212`). It uses all 192 column groups that contributed no pair to the 573-group exploratory Q1 sample, spanning all 21 strips (3–14 groups per strip). Within each group, four even and four odd eligible ordinal rows were drawn without replacement (1,536 re-scan pairs, 768 per first-pass parity) and held out from all donor pools. Every query is absent from prior training, validation, reading, probe, and exploratory Q1 sets, and no query or donor appears among the 760 middle-zone guarded calibration blocks (zero overlap across all 20,238 model inputs). Physical donors are strictly disjoint between passes (0 shared) and between near (A4) and far (A5) banks within each pass (0 shared). Within-column bank permutation A3 shares a mean of 5.05 of six donors (84.1%) with A4 (54.9% share all six, 99.7% share at least one). Paired intervals use 10,000 cluster resamples (seed `20261212`) shared across arms, clustered by the 192 column groups or by the 21 strips.

| Arm | Bank definition | Median pitches | Row abs Δy (px), p50 (p10–p90) | Col abs Δx (px), p50 (p10–p90) |
| --- | --- | ---: | ---: | ---: |
| A2 | Other-column bank (~half strip away) | 5.54 | 1913 (345–4636) | 1726 (999–2362) |
| A3 | Within-column next-target bank (shares 5.05/6 with A4) | 6.00 | 2070 (689–5518) | 0.06 (0.01–0.16) |
| A4 | Operating nearest six same-column donors | 5.00 | 1725 (345–4139) | 0.05 (0.01–0.15) |
| A5 | Farthest six same-column donors (disjoint within pass) | 13.99 | 4828 (2415–7932) | 0.08 (0.02–0.21) |

### S2b. Learned detectors across arms A0–A5 (matched K = 747 and fixed cuts)

**Matched workload (K = 747 marks/pass, 32 marks/MP, r = 8).** Primary different-block rate uses the next of eight ordered targets per group; the last column averages all seven nonidentity rotations (10,752 directed pairs).

| Detector | Arm | Same (%) | Other (%) | ΔR (pp) | 192-group 95% CI | 21-strip 95% CI | 7-rot. ΔR (pp) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | A0 | 377 (50.47) | 175 (23.43) | 27.04 | [22.70, 31.57] | [22.92, 31.45] | 27.10 |
| INP-Former | A1 | 403 (53.95) | 147 (19.68) | 34.27 | [29.04, 40.42] | [27.98, 41.19] | 34.58 |
| INP-Former | A2 | 397 (53.15) | 152 (20.35) | 32.80 | [27.61, 39.07] | [26.32, 39.50] | 32.93 |
| INP-Former | A3 | 412 (55.15) | 21 (2.81) | 52.34 | [48.67, 55.89] | [47.59, 56.42] | 52.23 |
| INP-Former | A4 | 412 (55.15) | 22 (2.95) | 52.21 | [48.52, 55.82] | [47.20, 56.52] | 52.34 |
| INP-Former | A5 | 405 (54.22) | 20 (2.68) | 51.54 | [47.89, 55.20] | [46.10, 56.48] | 51.41 |
| PatchCore | A0 | 546 (73.09) | 205 (27.44) | 45.65 | [37.64, 55.80] | [38.93, 55.83] | 44.92 |
| PatchCore | A1 | 540 (72.29) | 212 (28.38) | 43.91 | [36.40, 55.16] | [36.81, 56.33] | 43.22 |
| PatchCore | A2 | 494 (66.13) | 207 (27.71) | 38.42 | [31.04, 49.71] | [31.13, 50.70] | 38.59 |
| PatchCore | A3 | 552 (73.90) | 7 (0.94) | 72.96 | [69.81, 76.00] | [69.25, 76.48] | 72.81 |
| PatchCore | A4 | 552 (73.90) | 8 (1.07) | 72.82 | [69.71, 75.95] | [69.15, 76.31] | 72.88 |
| PatchCore | A5 | 555 (74.30) | 6 (0.80) | 73.49 | [70.54, 76.36] | [71.05, 76.11] | 73.42 |
| EfficientAD-S | A0 | 405 (54.22) | 154 (20.62) | 33.60 | [28.84, 38.40] | [27.49, 40.59] | 34.27 |
| EfficientAD-S | A1 | 469 (62.78) | 70 (9.37) | 53.41 | [43.97, 64.20] | [42.57, 66.07] | 53.57 |
| EfficientAD-S | A2 | 444 (59.44) | 71 (9.50) | 49.93 | [40.84, 60.53] | [39.64, 61.56] | 49.74 |
| EfficientAD-S | A3 | 516 (69.08) | 5 (0.67) | 68.41 | [64.71, 71.98] | [64.30, 72.73] | 68.41 |
| EfficientAD-S | A4 | 511 (68.41) | 5 (0.67) | 67.74 | [64.08, 71.39] | [64.02, 71.59] | 67.70 |
| EfficientAD-S | A5 | 512 (68.54) | 4 (0.54) | 68.01 | [64.48, 71.58] | [64.20, 71.78] | 67.81 |
| Dinomaly | A0 | 526 (70.41) | 133 (17.80) | 52.61 | [46.09, 60.00] | [45.73, 59.66] | 52.86 |
| Dinomaly | A1 | 551 (73.76) | 69 (9.24) | 64.52 | [57.64, 71.93] | [56.36, 72.26] | 65.16 |
| Dinomaly | A2 | 547 (73.23) | 72 (9.64) | 63.59 | [56.50, 71.38] | [56.08, 71.25] | 63.49 |
| Dinomaly | A3 | 585 (78.31) | 6 (0.80) | 77.51 | [74.56, 80.41] | [74.21, 80.89] | 77.76 |
| Dinomaly | A4 | 581 (77.78) | 7 (0.94) | 76.84 | [73.99, 79.74] | [73.58, 79.94] | 77.17 |
| Dinomaly | A5 | 593 (79.38) | 7 (0.94) | 78.45 | [75.69, 81.23] | [75.60, 81.57] | 78.87 |

**Decomposition of Table IV.** Changes from other-column to same-column referencing (A4 minus A2), in percentage points. Each interval uses the same 10,000 paired draws of 21 strips as Table IV. The two match rates are computed separately on each draw. Subtracting the change in different-block matches from the change in same-block matches gives the net change, up to rounding. These component intervals are pointwise. The counts used here are available in the companion code.

| Detector | Same block [95% CI] | Different block [95% CI] | Net change [95% CI] |
| --- | ---: | ---: | ---: |
| INP-Former | +2.01 [−2.19, 6.61] | −17.40 [−21.95, −12.14] | +19.41 [13.39, 24.48] |
| PatchCore | +7.76 [2.69, 12.89] | −26.64 [−32.76, −16.38] | +34.40 [23.19, 40.90] |
| EfficientAD-S | +8.97 [3.96, 13.70] | −8.84 [−14.18, −2.22] | +17.80 [6.93, 27.22] |
| Dinomaly | +4.55 [0.36, 8.27] | −8.70 [−15.22, −3.28] | +13.25 [6.36, 19.38] |

**Paired reference effects.** Symmetric parity effects average the original and parity-swapped assignments without doubling effective sample size. The last column reports the leave-one-strip-out range across the 21 strips and the count of strips with positive contrast. As a sensitivity check, we computed simultaneous 95% intervals for eight contrasts (A4 and A5 versus A2 for each of four detectors). We centered each strip draw at its observed contrast and divided by its bootstrap standard deviation. The 95th percentile of the maximum absolute standardized difference was 2.624. The intervals use the observed estimate plus or minus this factor times its bootstrap standard deviation. For A4 minus A2 they were INP-Former [12.07, 26.75], PatchCore [22.64, 46.17], EfficientAD-S [4.28, 31.33], and Dinomaly [4.52, 21.99] pp.

| Detector | Contrast | ΔR (pp) | 192-group 95% CI | 21-strip 95% CI | 7-rot. ΔR [strip CI] | Leave-1-strip range (pos.) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | A4 − A2 (primary) | +19.41 | [13.49, 24.49] | [13.39, 24.48] | +19.41 [13.65, 23.99] | [17.6, 20.4] (16/21) |
| INP-Former | A5 − A2 (distant) | +18.74 | [12.74, 23.94] | [12.93, 23.55] | +18.47 [13.11, 22.58] | [16.8, 19.7] (17/21) |
| INP-Former | A4 − A5 (distance) | +0.67 | [−1.35, 2.70] | [−0.90, 2.35] | +0.94 [−0.66, 2.62] | [0.3, 1.0] (10/21) |
| INP-Former | A4 − A0 (vs raw) | +25.17 | [20.81, 29.52] | [20.71, 28.68] | +25.24 [21.11, 28.61] | [24.0, 26.1] (18/21) |
| INP-Former | A4 − A1 (vs global med.) | +17.94 | [12.07, 22.98] | [11.29, 23.19] | +17.77 [11.51, 22.47] | — |
| INP-Former | A4_sym − A2_sym | +19.08 | [13.15, 24.09] | [13.04, 24.24] | +18.80 [12.90, 23.48] | — |
| INP-Former | A5_sym − A2_sym | +19.01 | [13.11, 23.88] | [13.02, 24.04] | +18.77 [13.02, 23.33] | — |
| INP-Former | A4 − A2c (fixed recal.) | +19.27 | [13.38, 24.32] | [13.56, 24.05] | +19.84 [14.28, 24.08] | — |
| PatchCore | A4 − A2 (primary) | +34.40 | [22.88, 42.37] | [23.19, 40.90] | +34.29 [22.52, 40.74] | [31.8, 35.7] (16/21) |
| PatchCore | A5 − A2 (distant) | +35.07 | [23.57, 42.71] | [22.44, 42.87] | +34.83 [21.86, 42.53] | [32.1, 36.9] (14/21) |
| PatchCore | A4 − A5 (distance) | −0.67 | [−3.86, 2.48] | [−4.37, 2.84] | −0.54 [−4.11, 2.87] | [−1.6, 0.1] (10/21) |
| PatchCore | A4 − A0 (vs raw) | +27.18 | [16.80, 35.59] | [18.68, 32.26] | +27.96 [19.24, 33.33] | [24.3, 28.3] (19/21) |
| PatchCore | A4 − A1 (vs global med.) | +28.92 | [17.27, 37.20] | [17.96, 34.68] | +29.66 [18.33, 35.67] | — |
| PatchCore | A4_sym − A2_sym | +34.67 | [22.87, 42.50] | [22.65, 41.92] | +34.54 [22.26, 41.65] | — |
| PatchCore | A5_sym − A2_sym | +34.74 | [23.12, 42.37] | [22.07, 42.71] | +34.75 [21.96, 42.39] | — |
| PatchCore | A4 − A2c (fixed recal.) | +36.64 | [24.44, 45.19] | [22.54, 45.45] | +35.32 [20.63, 44.70] | — |
| EfficientAD-S | A4 − A2 (primary) | +17.80 | [7.32, 26.93] | [6.93, 27.22] | +17.96 [7.02, 27.85] | [13.4, 19.4] (16/21) |
| EfficientAD-S | A5 − A2 (distant) | +18.07 | [7.76, 26.91] | [6.54, 28.39] | +18.07 [6.42, 28.70] | [13.3, 19.7] (16/21) |
| EfficientAD-S | A4 − A5 (distance) | −0.27 | [−2.97, 2.39] | [−2.60, 2.21] | −0.11 [−2.53, 2.53] | [−0.8, 0.2] (11/21) |
| EfficientAD-S | A4 − A0 (vs raw) | +34.14 | [28.77, 39.61] | [27.05, 40.93] | +33.43 [27.55, 39.07] | [32.8, 35.6] (20/21) |
| EfficientAD-S | A4 − A1 (vs global med.) | +14.32 | [3.76, 23.81] | [1.87, 24.35] | +14.13 [1.69, 24.45] | — |
| EfficientAD-S | A4_sym − A2_sym | +18.07 | [7.43, 27.41] | [5.89, 27.93] | +17.97 [5.77, 28.11] | — |
| EfficientAD-S | A5_sym − A2_sym | +18.47 | [7.98, 27.50] | [6.11, 28.68] | +18.36 [6.02, 28.83] | — |
| EfficientAD-S | A4 − A2c (fixed recal.) | +18.87 | [8.39, 27.83] | [7.58, 29.05] | +18.59 [7.03, 28.89] | — |
| Dinomaly | A4 − A2 (primary) | +13.25 | [5.62, 20.21] | [6.36, 19.38] | +13.67 [6.49, 20.19] | [10.9, 14.3] (15/21) |
| Dinomaly | A5 − A2 (distant) | +14.86 | [7.37, 21.66] | [8.66, 20.61] | +15.38 [8.86, 21.40] | [12.4, 15.6] (17/21) |
| Dinomaly | A4 − A5 (distance) | −1.61 | [−3.93, 0.68] | [−3.71, 0.46] | −1.70 [−3.72, 0.20] | [−2.2, −1.2] (6/21) |
| Dinomaly | A4 − A0 (vs raw) | +24.23 | [16.97, 30.71] | [17.10, 30.67] | +24.31 [17.21, 30.92] | [22.9, 26.4] (19/21) |
| Dinomaly | A4 − A1 (vs global med.) | +12.32 | [4.96, 19.13] | [5.57, 19.44] | +12.01 [5.25, 19.09] | — |
| Dinomaly | A4_sym − A2_sym | +12.72 | [5.03, 19.82] | [6.43, 18.68] | +12.73 [6.39, 18.60] | — |
| Dinomaly | A5_sym − A2_sym | +13.65 | [5.98, 20.68] | [7.56, 19.62] | +13.84 [7.61, 19.83] | — |
| Dinomaly | A4 − A2c (fixed recal.) | +12.37 | [4.44, 19.94] | [3.67, 21.01] | +12.46 [3.80, 21.24] | — |

**Fixed-cut workloads across arms (r = 8).** Carrying the A4 threshold to A2 inflates first-pass workload to 1,079–3,199 marks across detectors; recalibrating A2 on its own other-column calibration banks (A2c) restores 545–735 marks while retaining 12.37–36.64 pp A4 − A2c gains. Omitted intermediate arms A1 / A3 gave fixed-cut ΔR of 33.29 / 53.74 (INP-Former, 721 / 709 marks), 45.31 / 73.57 (PatchCore, 554 / 647), 52.32 / 70.33 (EfficientAD-S, 776 / 765), and 68.72 / 80.84 pp (Dinomaly, 633 / 642).

| Detector | Arm | Marks (1st / 2nd) | Same (%) | Other (%) | ΔR (pp) | 21-strip 95% CI |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | A0 (raw) | 704 / 711 | 49.86 | 23.15 | 26.70 | [22.58, 31.23] |
| INP-Former | A2 (carried cut) | 3199 / 3264 | 61.93 | 39.36 | 22.57 | [20.13, 25.52] |
| INP-Former | A2c (recal. cut) | 695 / 676 | 53.81 | 19.28 | 34.53 | [28.36, 41.05] |
| INP-Former | A4 (near same-col.) | 710 / 749 | 56.90 | 3.10 | 53.80 | [49.06, 57.99] |
| INP-Former | A5 (far disjoint) | 737 / 741 | 54.68 | 2.71 | 51.97 | [46.50, 56.82] |
| PatchCore | A0 (raw) | 516 / 528 | 72.29 | 25.39 | 46.90 | [37.72, 60.71] |
| PatchCore | A2 (carried cut) | 1942 / 1948 | 66.63 | 34.04 | 32.60 | [26.28, 43.01] |
| PatchCore | A2c (recal. cut) | 545 / 537 | 65.14 | 27.71 | 37.43 | [28.53, 52.27] |
| PatchCore | A4 (near same-col.) | 644 / 649 | 75.00 | 0.93 | 74.07 | [70.66, 77.39] |
| PatchCore | A5 (far disjoint) | 652 / 654 | 72.70 | 0.77 | 71.93 | [68.91, 74.92] |
| EfficientAD-S | A0 (raw) | 778 / 795 | 55.66 | 21.47 | 34.19 | [28.59, 40.55] |
| EfficientAD-S | A2 (carried cut) | 1595 / 1579 | 64.89 | 20.94 | 43.95 | [34.05, 57.10] |
| EfficientAD-S | A2c (recal. cut) | 735 / 774 | 60.82 | 10.34 | 50.48 | [39.42, 62.64] |
| EfficientAD-S | A4 (near same-col.) | 770 / 813 | 70.00 | 0.65 | 69.35 | [65.70, 73.19] |
| EfficientAD-S | A5 (far disjoint) | 773 / 802 | 69.86 | 0.65 | 69.21 | [65.12, 73.01] |
| Dinomaly | A0 (raw) | 624 / 656 | 71.47 | 16.19 | 55.29 | [46.71, 64.19] |
| Dinomaly | A2 (carried cut) | 1079 / 1089 | 69.05 | 13.16 | 55.89 | [49.79, 62.09] |
| Dinomaly | A2c (recal. cut) | 608 / 654 | 76.15 | 9.05 | 67.11 | [58.82, 75.09] |
| Dinomaly | A4 (near same-col.) | 643 / 669 | 80.40 | 0.93 | 79.47 | [76.12, 82.92] |
| Dinomaly | A5 (far disjoint) | 634 / 680 | 82.02 | 0.95 | 81.07 | [77.69, 84.52] |

### S2c. Reselection bootstrap and empirical-rank sensitivity

A secondary reselection bootstrap (3,000 paired draws per cluster unit) expanded ordered cluster copies and re-truncated both pass lists to 747 marks inside every draw; every A4 − A2, A5 − A2, and A4 − A0 21-strip interval remained strictly positive. Separately, applying empirical upper-tail ranking before peak extraction rather than native signed scores changed ΔR by at most 0.40 pp across all 32 detector × arm × workload cells (last column).

| Detector | Resel. A4 − A2 [strip CI] | Resel. A5 − A2 [strip CI] | Resel. A4 − A5 [strip CI] | Resel. A4 − A0 [strip CI] | Max abs(rank−native) (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | +19.41 [12.58, 22.62] | +18.74 [12.45, 22.22] | +0.67 [−2.14, 2.14] | +25.17 [20.35, 30.25] | 0.13 |
| PatchCore | +34.40 [25.57, 43.37] | +35.07 [23.56, 43.24] | −0.67 [−2.54, 4.02] | +27.18 [21.29, 34.67] | 0.40 |
| EfficientAD-S | +17.80 [6.69, 25.70] | +18.07 [6.69, 26.24] | −0.27 [−2.14, 2.14] | +34.14 [28.65, 40.83] | 0.27 |
| Dinomaly | +13.25 [8.70, 20.21] | +14.86 [9.64, 21.02] | −1.61 [−3.08, 0.94] | +24.23 [18.07, 30.25] | 0.40 |

### S2d. Natural configurations under donor-identity swap (1,536 pairs)

Changing only donor identity (A2 other-column, A4 near same-column, A5 far disjoint same-column) raised matched-workload ΔR for D (+24.6 pp), LF (+36.5 pp), D ‖ LF (+32.3 pp), and every learned-plus-repeat allocation rule (+20.0 to +36.8 pp, every 21-strip 95% CI strictly positive). For D and D ‖ LF, near donors also exceeded distant disjoint donors (+11.9 and +8.4 pp); for the learned sums S, B, and R, A4 − A5 intervals included zero.

| Configuration | Matched ΔR (A2 / A4 / A5) | A4 − A2 [strip CI] | A5 − A2 [strip CI] | A4 − A5 [strip CI] | Fixed A4 marks (ΔR) | Carried A2 marks |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| D | 6.8 / 31.5 / 19.5 | +24.6 [17.1, 32.0] | +12.7 [7.1, 18.4] | +11.9 [3.3, 21.8] | 728 (30.9) | 14,895 |
| LF | 22.6 / 59.2 / 57.8 | +36.5 [25.3, 42.6] | +35.2 [24.4, 41.0] | +1.3 [−1.9, 4.9] | 616 (61.5) | 9,462 |
| D ‖ LF | 15.1 / 47.4 / 39.0 | +32.3 [26.5, 37.6] | +23.8 [18.1, 30.0] | +8.4 [3.1, 13.7] | 607 (46.3) | 12,079 |
| INP U (D+INP) | 24.4 / 46.7 / 42.2 | +22.4 [17.3, 27.1] | +17.8 [11.3, 24.2] | +4.6 [−1.1, 10.3] | 682 (52.5) | 5,488 |
| INP S (D+INP+LF) | 23.8 / 54.5 / 54.9 | +30.7 [15.0, 38.8] | +31.1 [15.9, 38.1] | −0.4 [−6.0, 5.0] | 656 (59.9) | 12,067 |
| INP B (U/2+LF) | 20.5 / 57.3 / 58.4 | +36.8 [21.5, 44.0] | +37.9 [22.4, 45.4] | −1.1 [−6.9, 4.2] | 653 (59.9) | 13,327 |
| INP R (T_1(U)+LF) | 18.5 / 53.0 / 56.0 | +34.5 [19.7, 41.7] | +37.5 [22.6, 43.9] | −2.9 [−8.0, 2.3] | 647 (57.7) | 13,643 |
| INP Q (D+INP ‖ LF) | 28.2 / 59.2 / 55.0 | +30.9 [21.9, 38.5] | +26.8 [17.5, 34.8] | +4.1 [0.6, 7.7] | 567 (61.9) | 6,363 |
| Di U (D+Di) | 35.6 / 55.6 / 54.6 | +19.9 [12.5, 27.0] | +19.0 [11.6, 25.3] | +0.9 [−2.4, 4.9] | 666 (61.1) | 3,615 |
| Di S (D+Di+LF) | 33.9 / 62.9 / 63.5 | +29.0 [13.6, 38.9] | +29.6 [15.4, 38.4] | −0.5 [−5.9, 4.7] | 649 (68.4) | 7,577 |
| Di B (U/2+LF) | 29.3 / 65.5 / 67.3 | +36.1 [18.4, 45.6] | +38.0 [21.2, 46.3] | −1.9 [−6.8, 3.2] | 625 (68.8) | 8,966 |
| Di R (T_1(U)+LF) | 28.2 / 62.9 / 65.1 | +34.7 [18.2, 44.0] | +36.8 [20.8, 44.5] | −2.1 [−7.8, 3.8] | 650 (66.2) | 9,600 |
| Di Q (D+Di ‖ LF) | 35.5 / 64.9 / 61.3 | +29.5 [19.1, 37.1] | +25.8 [15.1, 34.3] | +3.6 [−1.0, 7.7] | 547 (68.9) | 5,482 |

### S2e. Exploratory 707-pair controls and training-free competitors

**Exploratory 707-pair replay (280 rotation groups, r = 8).** Replaying A0–A4 on the earlier 707 pairs at matched K = 344 marks/pass gave A4 − A2 gains of 11.3–33.1 pp.

| Detector | A0 W% / ΔR | A1 W% / ΔR | A2 W% / ΔR | A4 W% / ΔR | Matched A4−A2 | Fixed A4 marks (W% / ΔR) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 22.4 / 30.2 | 20.9 / 34.0 | 21.2 / 33.4 | 2.0 / 46.5 | +13.1 | 303 (2.0 / 48.5) |
| PatchCore | 27.0 / 49.7 | 27.9 / 46.8 | 27.0 / 43.0 | 0.3 / 76.2 | +33.1 | 302 (0.3 / 77.5) |
| EfficientAD-S | 18.9 / 36.9 | 8.1 / 60.8 | 7.6 / 62.2 | 0.0 / 73.5 | +11.3 | 402 (0.2 / 74.4) |
| Dinomaly | 19.5 / 50.0 | 9.9 / 63.7 | 10.2 / 63.1 | 0.0 / 75.6 | +12.5 | 304 (0.0 / 74.3) |

**Repeat-differenced learned detectors on exploratory Q1 (707 pairs, 760 guarded calibration blocks, r = 8).** Subtracting the six-repeat pixelwise median raw score field lowered different-block matching from 13.0–27.1% to 0.0–2.0% across all eight learned configurations. Pairing differenced learned sums with LF gave 74.22 pp for diff(E+Di) ‖ LF (256 marks, 75.39% same, 1.17% on a different block, +9.25 [4.63, 14.63] vs D+INP ‖ LF and +5.24 [1.33, 9.72] pp vs D+Di ‖ LF) and 72.64 pp for diff(P+Di) ‖ LF (201 marks, 74.13% same, 1.49% on a different block, +7.67 [1.71, 14.08] vs D+INP ‖ LF and +3.66 [−1.75, 9.18] pp vs D+Di ‖ LF, 280-group bootstrap).

| Learned detector | Diff. marks | Diff. same (%) | Diff. other (%) | Diff. corrected pp | Undiff. marks | Undiff. other (%) | Undiff. corrected pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| INP | 303 | 153 (50.5) | 6 (2.0) | 48.5 [42.7, 54.4] | 306 | 60 (19.6) | 33.7 [26.6, 40.6] |
| P | 302 | 235 (77.8) | 1 (0.3) | 77.5 [72.4, 82.5] | 251 | 68 (27.1) | 49.8 [41.8, 58.7] |
| E | 401 | 299 (74.6) | 1 (0.2) | 74.3 [65.9, 80.4] | 393 | 81 (20.6) | 36.4 [28.6, 44.3] |
| Di | 304 | 226 (74.3) | 0 (0.0) | 74.3 [68.9, 79.5] | 301 | 56 (18.6) | 52.5 [45.5, 59.7] |
| INP+E | 331 | 248 (74.9) | 2 (0.6) | 74.3 [69.6, 79.1] | 318 | 63 (19.8) | 43.4 [35.9, 51.1] |
| P+Di | 306 | 254 (83.0) | 1 (0.3) | 82.7 [78.4, 87.0] | 294 | 72 (24.5) | 54.4 [47.6, 62.0] |
| E+Di | 311 | 255 (82.0) | 0 (0.0) | 82.0 [77.1, 86.8] | 317 | 43 (13.6) | 61.5 [54.7, 68.6] |
| INP+E ‖ P+Di | 238 | 181 (76.1) | 0 (0.0) | 76.1 [70.3, 81.3] | 246 | 32 (13.0) | 63.8 [56.7, 71.0] |

**Donor-schedule × MAD-support factorial for D (r = 8) and archived roll-wide standardization control (r = 0).** Crossing shared vs separated donor parity with full-strip vs pass-specific MAD pools on the 760 guarded calibration blocks shows that pass-specific MAD estimation accounts for ~30 pp of D's strict-Q1 reduction (76.6% → 46.4% or 74.5% → 44.2%), whereas donor separation accounts for ~2 pp. Separately, per-position roll-wide standardization of raw learned scores (archived r = 0 protocol, where 1,024 calibration blocks touch only 563 of 765 groups) worsened different-block matching for INP-Former, PatchCore, and Dinomaly.

| D schedule / MAD (r = 8) | 1,000-pair marks (Same %) | 707 marks | 707 Same (%) | 707 Other (%) | 707 ΔR (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Historical shared/full (1,024) | 301 (84.72%) | 236 | 208 (88.14%) | 0 (0.00%) | 88.14 |
| Strict separated/pass (760) | 462 (36.80%) | 310 | 137 (44.19%) | 0 (0.00%) | 44.19 |
| Shared/full | 472 (73.31%) | 329 | 252 (76.60%) | 0 (0.00%) | 76.60 |
| Shared/pass | 479 (39.04%) | 321 | 149 (46.42%) | 0 (0.00%) | 46.42 |
| Separated/full | 473 (68.29%) | 329 | 245 (74.47%) | 0 (0.00%) | 74.47 |
| Separated/pass | 462 (36.80%) | 310 | 137 (44.19%) | 0 (0.00%) | 44.19 |

| Method | Other (%) | ΔR pp |
|---|---:|---:|
| INP | 19.7 → 44.4 | 31.3 → 25.8 |
| P | 28.1 → 40.5 | 46.7 → 19.7 |
| E | 19.8 → 19.8 | 36.6 → 55.7 |
| Di | 18.5 → 32.1 | 49.4 → 43.6 |
| P+Di | 23.7 → 39.7 | 53.9 → 35.6 |
| E+Di | 14.8 → 17.2 | 61.6 → 62.6 |
| INP+E | 19.0 → 32.6 | 40.8 → 41.4 |
| INP+E ‖ P+Di | 14.9 → 18.1 | 58.7 → 49.2 |

**Training-free competitors (AnomalyDINO-S and MuSc).** AnomalyDINO-S used frozen DINOv2-S/14 with exact cosine search over 2,244,608 patch features from 512 unlabeled blocks; MuSc used ViT-L/14 (518-square input, layers 6/12/18/24, local radii 1/3/5, closest 5 of 19 unlabeled peers). Under guarded fixed cuts, same-column MuSc peers lowered different-block matching from 62.1% to 14.0% (372 vs 914 marks); at equal workload (K = 344/pass), same-column minus random MuSc raised ΔR by +21.80 pp [13.52, 30.30]. Excluding all historically surveyed blocks from random MuSc peers changed different-block matching by −0.34 pp [−1.44, 0.95] (ΔR 8.47 vs 8.06 pp; K = 344: 237/211, ΔR 7.56 pp). In a post hoc sensitivity check holding AnomalyDINO-S features and neighbors fixed, smoothing at resized coordinates gave 20/14 P1 half/sham hits and removing smoothing gave 23/15 (vs 3/3 under authors' native 4-px smoothing). On 20 prelocalized blocks (L40S), AnomalyDINO-S took 327.63 ms/block (16.37 h/roll) and MuSc 137.50 ms/block (6.87 h/roll, amortized over a 20-image mutual batch). The final column reports diagnostic hits inside the previously graded frame (not strip-held-out fits; ungraded detections outside the frame are excluded).

| Competitor | Guarded Q1 S/W/M (W%) | Guarded ΔR [95%] | K=344 S/W (ΔR) | P1 H/S | P2 AUROC [95%] | Q2 rand./pool | Diag. Fr31 / W28 / W113 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| AnomalyDINO-S | 210/73/316 (23.1%) | 43.4 [32.2, 58.2] | 237 / 82 (45.1) | 3 / 3 | 0.538 [0.52, 0.57] | 1.42 / 1.30 | 11 / 1 / 18 |
| MuSc (random) | 262/231/372 (62.1%) | 8.3 [−0.8, 17.9] | 236 / 211 (7.3) | 0 / 0 | 0.593 [0.54, 0.66] | 3.23 / 4.76 | 0 / 1 / 4 |
| MuSc (same-col.) | 361/128/914 (14.0%) | 25.5 [21.0, 30.7] | 128 / 28 (29.1) | 1 / 3 | 0.561 [0.49, 0.64] | 1.88 / 1.75 | 8 / 2 / 22 |

### Extended training control (Experiment B)

To test whether shortened global training schedules limit the learned baselines or alter the same-column referencing effect, the global fits (512 training blocks, 64 validation blocks, zero overlap with any evaluation, calibration, Q1, or P1 block) are continued with their original seeds (631 for INP-Former, 647 for Dinomaly and EfficientAD-S) to fixed endpoints of 8,192, 5,000, and 17,500 updates, without early stopping or outcome-based checkpoint selection. Short and extended heads are scored on the same L40S inference device to separate schedule effects from hardware drift. Global Wall-85 + Fresh-28 uses a single global fit and is an internal schedule check distinct from strip-holdout Wall-113.

**Completed extended global fits (INP-Former 8,192; Dinomaly 5,000; EfficientAD-S 17,500).** All three extended global schedules ran on the same 512 training blocks and fixed seeds on L40S (fit times 960.4 s for INP-Former, 248.3 s for Dinomaly, and 571.3 s for EfficientAD-S; zero FP32 retries). Same-device short re-inference matched archived maps closely, isolating schedule effects from hardware drift. Across all three extended models on the 1,536 confirmatory pairs (K = 747 marks/pass, r = 8), raw different-block matching under A0 remained substantial (20.62%, 16.73%, and 10.04%), while same-column differencing (A4) suppressed different-block matching to 1.07%, 0.80%, and 0.80% and retained strictly positive 21-strip paired gains over other-column banks (A2), with distant disjoint A5 matching A4 within 0.7 pp. Re-scoring the exploratory single-head fusion policies (U, S, B, R, Q) with extended INP-Former and Dinomaly left the rule ordering unchanged: D+INP ‖ LF held Fresh-31 K = 243 at 26 → 26 (mean recall 83.4% → 83.3%), D+Di ‖ LF held 26 → 26 (81.5% → 81.0%), and scale-balanced B held 23 → 24 (INP) and 24 → 24 (Di, K = 486 at 30 → 30).

| Extended global fit | A0 W% / ΔR | A2 W% / ΔR | A4 W% / ΔR | A5 W% / ΔR | A4 − A2 [strip CI] | A5 − A2 [strip CI] | Long−short A4−A2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former (8,192) | 20.62 / 36.55 | 15.93 / 39.22 | 1.07 / 62.92 | 0.94 / 63.32 | +23.69 [17.03, 29.38] | +24.10 [17.26, 30.18] | +4.28 [−1.49, 10.21] |
| Dinomaly (5,000) | 16.73 / 53.68 | 9.37 / 62.78 | 0.80 / 77.24 | 1.07 / 77.91 | +14.46 [7.85, 20.03] | +15.13 [8.51, 20.45] | +1.20 [−1.43, 4.02] |
| EfficientAD-S (17,500) | 10.04 / 60.37 | 4.28 / 65.60 | 0.80 / 75.37 | 0.94 / 75.50 | +9.77 [5.10, 14.10] | +9.91 [5.31, 14.10] | −8.03 [−14.80, 0.58] |

| Global head (same L40S device) | Fresh-31 K=243 (avg %) | Broad K=243 (avg %) | Global Wall fix / K=624 | P1 K=82 H/S (net) | Long − short highlights [95% CI] |
| --- | ---: | ---: | ---: | ---: | --- |
| INP-Former, short (1,024, L40S) | 11 (33.9) | 26 (29.6) | 78 / 65 | 21 / 11 (10) | +0.00 pp drift vs archive |
| INP-Former, extended (8,192, L40S) | 14 (47.2) | 28 (33.1) | 87 / 79 | 33 / 11 (22) | Clear avg +13.4 [4.2, 24.5]; Wall K=624 +12.4 [5.2, 20.0] |
| Dinomaly, short (4,096, L40S) | 20 (72.6) | 53 (60.4) | 92 / 72 | 31 / 15 (16) | -0.01 pp drift vs archive |
| Dinomaly, extended (5,000, L40S) | 21 (73.7) | 54 (60.9) | 93 / 72 | 35 / 14 (21) | Clear avg +1.0 [−0.9, 3.3]; Wall K=624 0.0 [−3.6, 3.6] |
| EfficientAD-S, short (4,096, L40S) | 11 (37.2) | 29 (34.0) | 84 / 73 | 22 / 13 (9) | +0.00 pp drift vs archive |
| EfficientAD-S, extended (17,500, L40S) | 15 (52.7) | 42 (46.6) | 93 / 79 | 43 / 23 (20) | Clear avg +15.5 [5.6, 27.4]; Wall K=624 +5.3 [0.9, 10.4] |

### S2f. List length and matching radius (Fig. 4)

We varied the number of accepted marks after 8-px suppression. For each list length, we recomputed maximum one-to-one matches at 3, 6 and 9 px, using the same 1,536 block pairs. The two count columns give same-block / different-block matches at 6 px. The last three columns give the column-matched minus cross-column change in net repeatability (pp). The 32 marks/MP, 6-px setting reproduces the original comparison. The other settings are exploratory.

| Detector | Marks/MP | K | A2 counts | A4 counts | 3 px | 6 px | 9 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 8 | 186 | 93 / 10 | 106 / 0 | +12.9 | +12.4 | +12.4 |
| INP-Former | 16 | 373 | 197 / 40 | 221 / 3 | +16.9 | +16.4 | +16.9 |
| INP-Former | 32 | 747 | 397 / 152 | 412 / 22 | +17.9 | +19.4 | +19.8 |
| INP-Former | 64 | 1495 | 858 / 452 | 738 / 57 | +15.0 | +18.4 | +19.5 |
| PatchCore | 8 | 186 | 117 / 24 | 136 / 0 | +23.1 | +23.1 | +25.3 |
| PatchCore | 16 | 373 | 249 / 91 | 276 / 2 | +30.6 | +31.1 | +31.6 |
| PatchCore | 32 | 747 | 494 / 207 | 552 / 8 | +32.1 | +34.4 | +34.1 |
| PatchCore | 64 | 1495 | 999 / 473 | 1085 / 20 | +31.6 | +36.1 | +35.7 |
| EfficientAD-S | 8 | 186 | 136 / 2 | 139 / 1 | +2.7 | +2.2 | +2.2 |
| EfficientAD-S | 16 | 373 | 239 / 9 | 258 / 1 | +5.6 | +7.2 | +6.7 |
| EfficientAD-S | 32 | 747 | 444 / 71 | 511 / 5 | +16.2 | +17.8 | +17.9 |
| EfficientAD-S | 64 | 1495 | 959 / 301 | 929 / 21 | +14.2 | +16.7 | +17.8 |
| Dinomaly | 8 | 186 | 142 / 7 | 152 / 2 | +8.1 | +8.1 | +8.6 |
| Dinomaly | 16 | 373 | 283 / 22 | 299 / 2 | +7.5 | +9.7 | +10.5 |
| Dinomaly | 32 | 747 | 547 / 72 | 581 / 7 | +11.6 | +13.3 | +13.7 |
| Dinomaly | 64 | 1495 | 989 / 246 | 1087 / 19 | +18.7 | +21.7 | +23.5 |

At 64 marks/MP, INP-Former lost 120 same-block matches and 395 different-block matches, gaining 275 net matches. EfficientAD-S also lost same-block matches at this workload. Changing the tolerance does not change which marks enter either list.

**Same-block changes at 64 marks/MP (Fig. 4).** We resampled the 21 strips in 10,000 draws (seed 20261213). The table separates the two reference comparisons at 1,495 marks. Intervals condition on the lists.

| Detector | A4 minus A0 (pp) | A4 minus A2 (pp) |
| --- | ---: | ---: |
| INP-Former | -7.0 [-10.8, -3.2] | -8.0 [-11.7, -3.1] |
| PatchCore | -0.3 [-3.9, 4.5] | +5.8 [2.7, 9.0] |
| EfficientAD-S | +3.1 [-0.6, 6.7] | -2.0 [-5.0, 0.5] |
| Dinomaly | +1.9 [-1.7, 5.3] | +6.6 [3.3, 9.7] |

### S2g. Identifying the block on the other pass and testing reference reuse

These follow-up checks use the same 192 groups as Table IV. We resampled the same 21 strips jointly across conditions 10,000 times with seed 20261213, except that the comparison with the pooled reference uses the original Table IV draws. We kept the ranked lists fixed and formed ratios from the totals in each draw. Intervals below are pointwise percentile intervals. Each selecting detector contributes 747 marks unless specified otherwise.

**Unmodified second-pass maps (Fig. 5).** For each first-pass mark, we kept the track and within-block location fixed. A second detector supplied the maximum raw score within the intersection of the inner mask and a closed 6-px disk on each of the eight second-pass targets. Each target compared with seven alternatives. A first-place tie across t blocks earns 1/t credit. Pairwise wins count ties as one half. For INP-Former and Dinomaly selections the two scoring detectors were PatchCore and EfficientAD-S. For PatchCore and EfficientAD-S selections they were INP-Former and Dinomaly. We averaged credits after ranking with each detector separately. They share training data, and the two transformer models also share a backbone family.

| Selecting detector | First, A0 (%) | A2 (%) | A4 (%) | A4 minus A2 (pp) | Reverse (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 29.4 | 34.2 | 52.9 | +18.7 [14.2, 22.9] | +15.1 [9.1, 20.4] |
| PatchCore | 39.6 | 39.3 | 66.4 | +27.1 [15.4, 33.2] | +26.0 [14.3, 32.4] |
| EfficientAD-S | 40.4 | 55.8 | 74.4 | +18.7 [7.0, 27.7] | +18.2 [5.5, 28.3] |
| Dinomaly | 52.7 | 62.6 | 77.6 | +15.0 [8.3, 20.9] | +13.9 [7.2, 20.2] |

Reverse exchanges the roles of the two passes. For the spatial control, we drew 16 other positions without replacement on each selected block, more than 12 px from the mark and in the same decile of edge strength. We used the gradient magnitude of the mean of 760 calibration crops. Control positions matched the local edge strength, without undergoing peak selection. The last column subtracts the change at control positions from the change at selected positions.

| Selecting detector | Control A2 (%) | Control A4 (%) | Difference of changes (pp) |
| --- | ---: | ---: | ---: |
| INP-Former | 12.9 | 14.3 | +17.3 [13.2, 21.1] |
| PatchCore | 13.9 | 14.6 | +26.5 [15.6, 32.0] |
| EfficientAD-S | 14.6 | 15.5 | +17.8 [6.6, 26.6] |
| Dinomaly | 14.2 | 14.7 | +14.6 [8.2, 20.0] |

Pairwise columns compare the original block with each alternative. The last column restricts each comparison to the alternative with the closest sampling phase. Distance is Euclidean on the two fractional center coordinates, wrapping each at one pixel.

| Selecting detector | Pair A2 (%) | Pair A4 (%) | A4 minus A2 (pp) | Closest phase (pp) |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 65.8 | 78.4 | +12.6 [9.4, 15.4] | +11.6 [8.8, 14.1] |
| PatchCore | 68.2 | 87.1 | +18.8 [11.0, 23.1] | +18.1 [9.3, 23.4] |
| EfficientAD-S | 77.7 | 91.3 | +13.6 [5.5, 19.8] | +13.7 [6.1, 19.5] |
| Dinomaly | 83.5 | 92.6 | +9.1 [4.9, 13.0] | +7.6 [3.2, 11.8] |

**Scoring detectors separately.** Each row uses one detector to select locations and a different one to score the second image. The two directions exchange the same views.

| Selected by | Scored by | First, A2 (%) | First, A4 (%) | Change (pp) | Reverse (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Dinomaly | EfficientAD-S | 60.2 | 74.6 | 14.3 | 12.2 |
| Dinomaly | PatchCore | 64.9 | 80.6 | 15.7 | 15.7 |
| EfficientAD-S | Dinomaly | 59.4 | 79.0 | 19.5 | 19.4 |
| EfficientAD-S | INP-Former | 52.1 | 69.9 | 17.8 | 17.0 |
| INP-Former | EfficientAD-S | 34.0 | 53.3 | 19.3 | 16.3 |
| INP-Former | PatchCore | 34.4 | 52.6 | 18.2 | 13.9 |
| PatchCore | Dinomaly | 47.8 | 84.3 | 36.5 | 36.0 |
| PatchCore | INP-Former | 30.8 | 48.5 | 17.7 | 15.9 |

**List length.** First-place percentages for A2 / A4 at the four budgets in Fig. 4. Each list is a prefix of the ranking for its own condition.

| Selecting detector | 186 | 373 | 747 | 1,495 |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 55.1 / 66.4 | 45.0 / 58.7 | 34.2 / 52.9 | 27.5 / 45.2 |
| PatchCore | 54.0 / 77.7 | 45.2 / 72.9 | 39.3 / 66.4 | 34.8 / 59.2 |
| EfficientAD-S | 85.5 / 90.9 | 71.7 / 83.5 | 55.8 / 74.4 | 45.1 / 61.0 |
| Dinomaly | 85.8 / 89.2 | 76.4 / 85.3 | 62.6 / 77.6 | 49.0 / 66.5 |

**Holding the four lists fixed.** Each pass produced one list with odd reference ordinals and one with even ordinals. Pairing odd with odd and even with even reused the same physical references. Odd with even and even with odd kept the references disjoint. The first three columns combine both pairings per condition, giving 1,494 marks. For PatchCore the disjoint count is 552 matches from the assignment in Table IV plus 558 from the reverse assignment. The final column uses only the Table IV assignment and compares six references with one median of all 7–12 eligible blocks per track and pass.

| Detector | Shared same (%) | Disjoint same (%) | Same change (pp) | Six minus pooled, ΔR (pp) |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 55.2 | 54.6 | +0.7 [0.2, 1.2] | -0.1 [-1.9, 1.4] |
| PatchCore | 76.3 | 74.3 | +2.0 [1.0, 2.9] | -1.2 [-3.8, 1.4] |
| EfficientAD-S | 69.6 | 68.5 | +1.1 [0.2, 1.9] | -2.0 [-4.4, 0.6] |
| Dinomaly | 78.3 | 77.9 | +0.4 [0.1, 0.7] | +0.0 [-1.2, 1.3] |

The released strip totals reproduce these estimates. Block identity can reflect ordinary differences in engraving, position or illumination as well as damage.

### S2h. Does scaling the residual change the result?

We used the same 1,536 pairs and first fits as Table IV, with 747 positions per pass. In the pooled condition, we divided the signed difference in Eq. (2) by the median absolute deviation of the 760 calibration scores at that position. Each scale was positive. In the mixed condition, we used the root mean square of the pooled scale and the median absolute deviation of the six reference scores. This gives both scales equal weight. Neither condition uses the target to estimate the scale.

We report net repeatability in percentage points and resample the same 21 strips jointly in 10,000 draws (seed 20261213) with fixed lists. The last column compares the scaled matched map with the unscaled matched map. The other contrast compares matched and cross-column maps scaled by the same rule.

| Detector | Scale | Cross | Matched | Matched minus cross | Change from unscaled matched |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | Pooled | 43.2 | 65.9 | +22.6 [11.9, 32.3] | +13.7 [10.4, 17.6] |
| INP-Former | Mixed | 40.0 | 67.2 | +27.2 [16.9, 36.7] | +15.0 [10.6, 20.3] |
| PatchCore | Pooled | 35.5 | 76.3 | +40.8 [24.7, 48.8] | +3.5 [-0.5, 7.2] |
| PatchCore | Mixed | 24.8 | 67.1 | +42.3 [28.3, 48.6] | -5.8 [-9.2, -2.2] |
| EfficientAD-S | Pooled | 53.5 | 76.2 | +22.6 [-0.1, 36.9] | +8.4 [3.6, 12.8] |
| EfficientAD-S | Mixed | 51.8 | 72.4 | +20.6 [-1.9, 35.4] | +4.7 [-0.7, 9.7] |
| Dinomaly | Pooled | 68.8 | 85.1 | +16.3 [4.5, 26.4] | +8.3 [4.4, 12.3] |
| Dinomaly | Mixed | 59.0 | 81.7 | +22.6 [8.7, 33.6] | +4.8 [-0.2, 9.7] |

For comparison, subtracting the global positional median (A1) and dividing by the pooled scale gave net repeatability of 44.8 pp for INP-Former, 37.3 pp for PatchCore, 56.4 pp for EfficientAD-S, 69.6 pp for Dinomaly.

**Reader checks, first fit only.** Each entry gives clear boundary sites / wall spots among 243 marks on the 1,000 blocks, followed by weighted AP (%) on the fixed candidates of S4g. Only the pooled scale was carried into this follow-up after net repeatability increased for all four models with matched references. The same scale applies across all reference arms for a detector.

| Detector | A1 pooled | A2 pooled | A4 unscaled | A4 pooled |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 14 / 12 / 21.2 | 14 / 11 / 22.0 | 13 / 11 / 28.1 | 14 / 16 / 26.6 |
| PatchCore | 16 / 8 / 27.2 | 15 / 7 / 26.7 | 23 / 11 / 45.6 | 26 / 13 / 47.6 |
| EfficientAD-S | 14 / 17 / 20.7 | 14 / 17 / 19.8 | 15 / 18 / 23.9 | 14 / 20 / 23.4 |
| Dinomaly | 17 / 19 / 28.2 | 17 / 19 / 29.9 | 24 / 20 / 32.8 | 18 / 21 / 31.3 |

With matched references, scaling increased the wall count in all four first fits. It increased the boundary count for INP-Former and PatchCore and reduced it for EfficientAD-S and Dinomaly. These are exploratory comparisons on the same roll.

### S2i. How the first-pass list distributes marks across blocks (Fig. 5b)

We kept the highest peak per block, then the 747 highest of these peaks per method. The first column of counts gives the number of distinct blocks in each unrestricted list. First-place rates (%) use the restricted lists, the same two observers, search radius, fractional tie credit and 10,000 paired strip draws as in S2g. Changes use unrounded rates.

| Selector | Blocks, cross / matched | Raw (%) | Cross (%) | Matched (%) | Matched minus cross (pp) [95% CI] |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 478 / 574 | 29.7 | 39.0 | 48.7 | +9.8 [6.9, 12.2] |
| PatchCore | 355 / 537 | 48.2 | 53.9 | 63.5 | +9.5 [5.8, 13.1] |
| EfficientAD-S | 440 / 548 | 35.7 | 62.7 | 69.8 | +7.2 [3.9, 10.2] |
| Dinomaly | 504 / 558 | 51.3 | 63.7 | 73.4 | +9.7 [6.2, 13.4] |

**Holding block identity fixed.** The two 747-block lists need not contain the same blocks. We therefore took one maximum on each of the 1,536 paired blocks under each method, with no score cutoff. This comparison holds block identity fixed at a higher workload.

| Selector | All blocks, cross (%) | All blocks, matched (%) | Change (pp) [95% CI] |
| --- | ---: | ---: | ---: |
| INP-Former | 33.9 | 40.7 | +6.7 [5.1, 8.5] |
| PatchCore | 43.6 | 49.3 | +5.6 [3.7, 7.6] |
| EfficientAD-S | 48.7 | 50.3 | +1.6 [-0.2, 3.6] |
| Dinomaly | 49.3 | 54.9 | +5.6 [3.8, 7.3] |

**Counting blocks versus positions.** In Fig. 4, at 1,495 marks per pass, INP-Former matched 858 positions on 461 blocks with cross-column references and 738 positions on 550 blocks with matched references. For EfficientAD-S the corresponding figures were 959 on 509 blocks and 929 on 656. Here a block counts once if it contains at least one original-block match. This calculation uses the unrestricted two-pass lists and does not involve the other detectors.

### S2j. Original matches with no counterpart on any of seven substitutes

This post hoc check uses the same 747 marks per pass as Table IV. A first-pass mark is ineligible if any mark on the second-pass list lies within 6 pixels on any of the seven other blocks in its track. A substitute mark can exclude more than one first-pass mark. We then count maximum one-to-one matches on the original block. We do not replace excluded marks. This counts positions with an unambiguous match among the eight sampled blocks, without assuming that those positions are defects.

The first four numerical columns use the indicated rule on both passes. In the last two columns only the first-pass rule changes. The second-pass list stays fixed at the 747 raw detections, including for the exclusion step.

| Detector | Raw | Global | Cross | Matched | Cross then raw | Matched then raw |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 157 | 217 | 209 | 370 | 167 | 186 |
| PatchCore | 278 | 275 | 259 | 516 | 231 | 293 |
| EfficientAD-S | 224 | 366 | 344 | 491 | 238 | 246 |
| Dinomaly | 335 | 449 | 431 | 558 | 335 | 352 |

Changes in percentage points use the original denominator of 747. We resampled the same 21 strips as in S2g. Each entry gives the difference and the pointwise 95% interval.

| Detector | Matched minus raw | Matched minus cross | Matched minus raw, pass 2 fixed | Matched minus cross, pass 2 fixed |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | +28.5 [24.2, 32.1] | +21.6 [16.3, 25.5] | +3.9 [0.3, 7.0] | +2.5 [-1.7, 5.6] |
| PatchCore | +31.9 [20.6, 38.7] | +34.4 [20.9, 41.6] | +2.0 [-9.0, 9.0] | +8.3 [-4.8, 15.3] |
| EfficientAD-S | +35.7 [30.9, 40.8] | +19.7 [8.4, 29.1] | +2.9 [-0.3, 5.8] | +1.1 [-7.7, 7.7] |
| Dinomaly | +29.9 [23.9, 35.5] | +17.0 [9.8, 22.9] | +2.3 [-3.0, 7.0] | +2.3 [-3.8, 7.6] |

The larger gains require changing both lists. With the second list fixed, a distinctive location that falls below its cutoff cannot match. The ranking test in Fig. 5 reads the unmodified score at that location whether or not the second detector listed it.

<a id="s3-probes-seams"></a>

## Section S3. Signal Probes, Contrast Ladder, and Natural Scratch Pairs

### S3a. Optical disagreement in paired windows and at strip seams

**Before subtraction, 438 windows on 16 seams.** We compared the same surface across neighboring strips and across successive turns. Each 192 × 48 window had to register in both comparisons and contain at least 80 block-border pixels, 120 internal edge pixels and 120 flat-metal pixels. We centered each difference by its median, clipped it at three times the larger of one gray level and 1.4826 times the median absolute deviation, and computed the root mean square. Entries are medians over windows, in gray levels.

| Region | Same columns, next turn | Different columns, adjacent strip |
| --- | ---: | ---: |
| Block border | 2.24 | 6.13 |
| Flat metal | 1.33 | 1.73 |

Taking the median border discrepancy separately at each of the 16 seams also gave higher values across strips than across turns at every seam. The differences between these seam-specific medians ranged from 1.70 to 6.06 gray levels.

**Reference comparison, 17 seams.** This analysis used all seams with an engraved edge and six usable reference blocks. It did not require the windows above to contain both internal edges and flat metal. With the same clipping rule, subtraction reduced edge disagreement on all 17 seams and gave lower disagreement than the fitted blur and gain on 15. Disagreement on flat metal rose slightly on every seam. The final column gives the discrepancies after subtraction on the wrap-around rows, with medians of 2.71 and 2.65 gray levels. Adjacent seams can share a strip.

| Seam | Edge px | Edge: direct / blur / own-6 | Edge Δ | Metal: direct / blur / own-6 | Metal Δ | Wrap: other / same |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 561,823 | 7.96 / 6.29 / 2.78 | −5.18 | 1.75 / 1.53 / 1.91 | +0.15 | 2.91 / 2.33 |
| 2 | 314,697 | 4.40 / 2.53 / 2.54 | −1.86 | 1.68 / 1.49 / 1.79 | +0.11 | 2.53 / 2.97 |
| 3 | 329,185 | 7.23 / 5.55 / 2.88 | −4.34 | 1.86 / 1.64 / 1.99 | +0.13 | 2.71 / 2.66 |
| 4 | 341,365 | 8.13 / 5.63 / 2.77 | −5.36 | 1.89 / 1.69 / 1.99 | +0.10 | 2.74 / 2.83 |
| 5 | 327,119 | 5.41 / 3.22 / 2.74 | −2.67 | 1.75 / 1.56 / 1.77 | +0.02 | 2.35 / 2.19 |
| 6 | 554,120 | 7.66 / 5.21 / 2.74 | −4.91 | 1.78 / 1.51 / 1.91 | +0.13 | 2.62 / 2.47 |
| 7 | 324,826 | 6.78 / 4.64 / 3.07 | −3.71 | 1.83 / 1.68 / 1.93 | +0.10 | 2.66 / 2.67 |
| 8 | 364,204 | 4.79 / 2.80 / 2.52 | −2.27 | 1.61 / 1.47 / 1.71 | +0.10 | 2.83 / 2.64 |
| 9 | 361,760 | 7.32 / 5.68 / 2.92 | −4.41 | 1.88 / 1.70 / 1.96 | +0.07 | 3.06 / 2.67 |
| 10 | 363,493 | 6.97 / 4.72 / 2.76 | −4.21 | 1.82 / 1.64 / 1.94 | +0.12 | 2.63 / 2.56 |
| 11 | 349,659 | 5.72 / 3.67 / 2.88 | −2.84 | 1.67 / 1.51 / 1.76 | +0.09 | 3.00 / 3.09 |
| 12 | 297,375 | 7.25 / 4.41 / 2.88 | −4.37 | 1.85 / 1.65 / 1.95 | +0.10 | 2.76 / 2.61 |
| 13 | 79,798 | 4.13 / 2.27 / 2.62 | −1.51 | 1.80 / 1.60 / 1.90 | +0.11 | 2.62 / 2.65 |
| 14 | 371,237 | 4.97 / 2.94 / 2.82 | −2.15 | 1.65 / 1.49 / 1.75 | +0.10 | 2.34 / 2.86 |
| 15 | 338,802 | 6.08 / 4.59 / 2.83 | −3.25 | 1.85 / 1.63 / 1.99 | +0.14 | 2.80 / 2.92 |
| 16 | 351,283 | 5.09 / 3.53 / 2.79 | −2.30 | 1.67 / 1.50 / 1.77 | +0.10 | 2.81 / 2.59 |
| 17 | 361,483 | 5.56 / 3.75 / 2.70 | −2.85 | 1.75 / 1.57 / 1.84 | +0.09 | 2.63 / 2.59 |
| **Median** | **349,659** | **6.08 / 4.41 / 2.78** | **−3.25** | **1.78 / 1.57 / 1.91** | **+0.10** | **2.71 / 2.65** |

### S3b. P1 transplanted contrast ladder (Ladder-170, 32 marks/MP, r = 8)

The 85 Wall-85 donors supply two placements into other strips each (170 targets from 79 source blocks), extracted against other-column repeats. For each sham we extracted the profile at the same position on the first neighboring repeat and added it at its original amplitude. Net hits compare the half-contrast wall spot with that unscaled neighboring profile on the same target. α50 is the contrast at which an isotonic fit reaches 85/170 targets (95% source-block bootstrap CI). Hit columns use r = 8; r = 0 differed only at full contrast for Di (156) and D+INP ‖ LF (160).

| Method | α=0 | 0.25 | 0.5 | 1 | Sham r0/r8 | α50 r0→r8 | α50 r8 95% CI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| D | 0 | 1 | 60 | 145 | 15 / 15 | 0.647 → 0.647 | [0.558, 0.717] |
| LF | 1 | 1 | 10 | 115 | 14 / 13 | 0.857 → 0.857 | [0.807, 0.921] |
| INP | 2 | 2 | 18 | 133 | 11 / 11 | 0.791 → 0.791 | [0.752, 0.837] |
| P | 1 | 2 | 5 | 91 | 7 / 5 | 0.965 → 0.965 | [0.887, unreached] |
| E | 0 | 0 | 24 | 152 | 13 / 13 | 0.738 → 0.738 | [0.704, 0.770] |
| Di | 1 | 3 | 43 | 155 | 21 / 21 | 0.686 → 0.688 | [0.637, 0.728] |
| INP+E | 2 | 2 | 36 | 163 | 16 / 16 | 0.693 → 0.693 | [0.655, 0.723] |
| P+Di | 0 | 2 | 19 | 143 | 13 / 13 | 0.766 → 0.766 | [0.733, 0.803] |
| E+Di | 0 | 1 | 53 | 164 | 19 / 19 | 0.644 → 0.644 | [0.588, 0.685] |
| D+INP | 0 | 1 | 73 | 164 | 18 / 18 | 0.566 → 0.566 | [0.486, 0.633] |
| D+Di | 0 | 2 | 92 | 161 | 20 / 20 | 0.481 → 0.481 | [0.443, 0.558] |
| D+INP+LF | 1 | 2 | 71 | 164 | 26 / 26 | 0.575 → 0.575 | [0.494, 0.638] |
| INP+E ‖ P+Di | 1 | 2 | 32 | 161 | 16 / 15 | 0.705 → 0.705 | [0.671, 0.734] |
| D ‖ LF | 1 | 1 | 40 | 140 | 13 / 12 | 0.725 → 0.725 | [0.669, 0.781] |
| D+INP ‖ LF | 1 | 1 | 52 | 159 | 17 / 16 | 0.653 → 0.654 | [0.592, 0.701] |
| D+Di ‖ LF | 1 | 1 | 65 | 159 | 18 / 16 | 0.606 → 0.606 | [0.525, 0.665] |

### S3c. Reference-bank ablations on P1 and LF, and repeat-differenced P1 controls

Each pixel-bank variant refits its own empirical tails and 32 marks/MP cutoff on the same 1,024 calibration blocks (r = 8). Paired differences are default same-column minus variant in percentage points (20,000 resamples of the 79 source blocks).

| Pixel score and reference bank | Cut | Full | Half | Sham | Net | Default − var. half (pp) | Default − var. net (pp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| D, same column, six (default) | 8.55 | 145 | 60 | 15 | 45 | ref. | ref. |
| D, same column, three | 8.72 | 141 | 50 | 13 | 37 | +5.9 [1.8, 10.2] | +4.7 [0.0, 9.6] |
| D, same column, twelve | 8.46 | 143 | 57 | 12 | 45 | +1.8 [−1.7, 5.4] | +0.0 [−4.0, 4.1] |
| D, same strip, ~1,950 px away | 8.67 | 92 | 19 | 6 | 13 | +24.1 [16.5, 32.5] | +18.8 [9.7, 28.0] |
| D, other strip, nearest column | 8.65 | 94 | 12 | 6 | 6 | +28.2 [20.0, 37.2] | +22.9 [12.6, 33.5] |
| D, other strip, ~1,950 px away | 8.43 | 94 | 11 | 2 | 9 | +28.8 [20.1, 38.1] | +21.2 [10.9, 31.9] |
| D, global scale (no per-site MAD) | 8.39 | 93 | 3 | 2 | 1 | +33.5 [24.4, 43.2] | +25.9 [14.1, 37.6] |
| D, integer-pixel crops | 9.63 | 24 | 0 | 0 | 0 | +35.3 [26.2, 44.9] | +26.5 [14.7, 38.2] |
| D+INP, same column, six (default) | 12.35 | 164 | 73 | 18 | 55 | ref. | ref. |
| D+INP, same strip, ~1,950 px away | 12.38 | 160 | 46 | 12 | 34 | +15.9 [9.3, 22.8] | +12.4 [4.6, 20.2] |

**LF feature-bank ablation (r = 8).** Touch-28 and Fresh-31 cells show clear hits (realized marks); Q1 uses the 707 exploratory pairs with 760 guarded calibration blocks.

| Bank | Repeats | Touch-28 @32 | Touch-28 Exact 138 | Fresh-31 @32 | Fresh-31 K=243 | Q1 marks | Same | Other | Corrected pp |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| base | six same-column repeats, ±1-token search (default) | 21 (332) | 15 (138) | 21 (420) | 15 (243) | 291 | 195 | 6 | 64.9 [59.4, 70.2] |
| noshift | the same six repeats, no search | 21 (315) | 15 (138) | 19 (364) | 15 (243) | 291 | 195 | 6 | 64.9 [59.4, 70.1] |
| k3 | three of the same-column repeats, ±1-token search | 21 (328) | 15 (138) | 18 (411) | 15 (243) | 300 | 173 | 6 | 55.7 [49.5, 61.5] |
| same_other | six repeats about 1,950 px away, same strip | 12 (241) | 8 (138) | 10 (318) | 7 (243) | 202 | 133 | 77 | 27.7 [20.5, 36.3] |
| cross_other | six repeats about 1,950 px away, other strip | 15 (273) | 9 (138) | 7 (303) | 6 (243) | 251 | 145 | 92 | 21.1 [13.4, 29.5] |

**Repeat-differenced learned detectors on Ladder-170 (matched 256-block calibration, r = 8).** Half-contrast and sham counts both rose at the fitted thresholds. The number of submitted marks also changed. See S3e for a comparison with list length held fixed.

| Configuration (256-block P1 refit) | Half /170 | Full /170 | Sham /170 | Notes / paired half Δ vs D+Di ‖ LF |
| --- | ---: | ---: | ---: | --- |
| diff(INP) / undiff. | 58 / 16 | 162 / 133 | 16 / 8 | Standalone (256-block refit) |
| diff(P) / undiff. | 22 / 5 | 147 / 90 | 21 / 5 | Standalone (256-block refit) |
| diff(E) / undiff. | 72 / 24 | 160 / 150 | 27 / 13 | Standalone (256-block refit) |
| diff(Di) / undiff. | 83 / 43 | 165 / 153 | 29 / 20 | Standalone (256-block refit) |
| diff(INP+E) / undiff. | 80 / 34 | 166 / 162 | 25 / 16 | Standalone (256-block refit) |
| diff(P+Di) / undiff. | 54 / 18 | 163 / 143 | 24 / 12 | Standalone (256-block refit) |
| diff(E+Di) / undiff. | 99 / 55 | 165 / 165 | 35 / 20 | Standalone (256-block refit) |
| diff(INP+E ‖ P+Di) / undiff. | 55 / 33 | 166 / 162 | 27 / 16 | Standalone (256-block refit) |
| D (256 / 1,024 cal) | 70 / 60 | 147 / 145 | 19 / 15 | Pixel comparator |
| D+INP (256 / 1,024 cal) | 83 / 73 | 164 / 164 | 17 / 18 | Pixel comparator |
| D+Di (256 / 1,024 cal) | 95 / 92 | 161 / 161 | 21 / 20 | Pixel comparator |
| D+Di ‖ LF (256 cal) | 70 | 159 | 18 | Dual-queue comparator |
| diff(E+Di) ‖ LF | 50 | 163 | 21 | Half −11.8 [−19.9, −3.8] pp vs D+Di ‖ LF |
| diff(P+Di) ‖ LF | 20 | 153 | 15 | Half −29.4 [−38.1, −21.2] pp vs D+Di ‖ LF |

### S3d. P2 outer-metal-anchored natural scratches (Scratch-473)

Forty scratch segments from 33 trajectories lie in the wrap-around zone and all 40 met the 0.80 cross-capture registration criterion (median correlation 0.998). Wall-minus-floor darkening along the predicted interior path in the other capture was +2.57 gray levels [1.43, 3.65] across all 40 segments (33 trajectories) and +2.31 [1.10, 3.42] on the 29 chronological segments discovered on the earlier capture (24 trajectories). Thirty-seven segments (30 trajectories; 28/23 chronological) have inner-mask path records for line-darkening AUROC against ±14-px shifted parallels (2,000 paired trajectory-bootstrap draws, seed `20261204`). Including the three segments lacking inner-mask records as ties gave 40-segment AUROCs of 0.693 [0.608, 0.769] raw, 0.613 [0.570, 0.668] unsigned D same-column, and 0.490 [0.437, 0.546] unsigned D other-column.

| Scratch readout | All 37 segments (30 traj.), AUROC [95% CI] | Strict chronological 28 (23 traj.), AUROC [95% CI] |
| --- | ---: | ---: |
| Signed same-column residual | 0.850 [0.779, 0.917] | 0.845 [0.755, 0.923] |
| Signed other-column residual | 0.721 [0.661, 0.793] | 0.713 [0.630, 0.800] |
| Raw darkness (negative intensity) | 0.717 [0.636, 0.788] | 0.710 [0.601, 0.808] |
| Unsigned D, same-column | 0.633 [0.588, 0.692] | 0.621 [0.565, 0.686] |
| Unsigned D, other-column | 0.489 [0.424, 0.555] | 0.496 [0.415, 0.569] |

| Paired AUROC contrast | All 37 segments, Δ [95% CI] | Strict chronological 28, Δ [95% CI] |
| --- | ---: | ---: |
| Signed same-column − signed other-column | +0.129 [0.033, 0.214] | +0.132 [0.007, 0.243] |
| Signed same-column − raw darkness | +0.133 [0.024, 0.250] | +0.135 [0.000, 0.278] |
| Unsigned D same-column − unsigned D other-column | +0.144 [0.078, 0.226] | +0.125 [0.044, 0.227] |
| Unsigned D same-column − raw darkness | −0.085 [−0.170, 0.018] | −0.090 [−0.205, 0.045] |

### S3e. Fixed-length lists on transplanted signals

The 256-block calibration in S3c permits different list lengths. At half contrast the number of raw and column-matched marks was 71 and 130 for INP-Former, 50 and 87 for PatchCore, 98 and 160 for EfficientAD-S, and 119 and 158 for Dinomaly. We replayed these cutoffs and verified the selected site indices before fixing the list length at 82 for every method and each condition.

This analysis uses native score maps from the first global fit. For each of 170 placements, Matched subtracts the median of the six neighboring maps from the scan before transplantation. Cross reassigns these same medians by a cyclic shift of half the number of targets in each strip, rounded down, after sorting by column. Median lateral separation was 1,408 px. Reverse changes the sign of that shift. The same permutation applies at all contrasts. We count a hit within 8 px of a placement after 8-px suppression. Net is half minus sham. The final column divides the difference in net counts by 170 and reports percentage points with paired 95% intervals from 20,000 resamples of the 79 source blocks, keeping both placements of each source spot together.

| Detector | Reference | Full | Half | Sham | Net | Matched minus row (pp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | Raw | 73 | 20 | 11 | 9 | +8.8 [2.4, 15.8] |
| INP-Former | Cross | 75 | 35 | 12 | 23 | +0.6 [-3.0, 4.7] |
| INP-Former | Matched | 75 | 37 | 13 | 24 | Reference |
| INP-Former | Reverse | 75 | 34 | 10 | 24 | +0.0 [-4.5, 4.1] |
| PatchCore | Raw | 64 | 9 | 8 | 1 | +0.6 [-5.7, 6.7] |
| PatchCore | Cross | 73 | 16 | 14 | 2 | +0.0 [-4.5, 4.8] |
| PatchCore | Matched | 71 | 20 | 18 | 2 | Reference |
| PatchCore | Reverse | 72 | 12 | 16 | -4 | +3.5 [-1.2, 8.8] |
| EfficientAD-S | Raw | 80 | 22 | 13 | 9 | +9.4 [3.5, 16.1] |
| EfficientAD-S | Cross | 80 | 34 | 15 | 19 | +3.5 [0.0, 7.8] |
| EfficientAD-S | Matched | 80 | 41 | 16 | 25 | Reference |
| EfficientAD-S | Reverse | 80 | 31 | 15 | 16 | +5.3 [1.7, 9.6] |
| Dinomaly | Raw | 77 | 31 | 15 | 16 | +4.1 [-1.8, 10.7] |
| Dinomaly | Cross | 78 | 40 | 19 | 21 | +1.2 [-1.9, 4.6] |
| Dinomaly | Matched | 78 | 43 | 20 | 23 | Reference |
| Dinomaly | Reverse | 78 | 39 | 18 | 21 | +1.2 [-1.9, 4.6] |

The primary cross-column comparison and its reverse agreed on the direction of the EfficientAD-S difference. The lower interval endpoint was zero in the primary assignment and positive for the reverse assignment. The two shifts coincide in strips with an even number of targets. Applying the archived empirical score transform to the raw and matched maps at 82 marks left half-contrast and sham counts unchanged. It changed some full-contrast counts through ties. The separate extended-training comparison in S2 uses its own calibration and score ordering.

### S3f. Predicted interior paths and review peaks (Table VI)

This exploratory test starts from the same 473 paths as S3d. The end points on bare metal determine a straight segment. We sampled that segment and its two parallels at offsets of 14 px on either side at one-pixel intervals in the mosaic, converting each point to registered block coordinates. We retained the longest common run of at least 12 positions with room for a disk of radius 6 px at all three positions. Twenty-one segments had no common support. One more lacked a matched comparison. The remaining 451 segments in 451 blocks from 20 strips covered 321 trajectories. The median usable length was 26 positions (range 23–41). These segments include part of the S3d sample.

The four learned detectors used the first fit. To compare signed darkness we negated the intensity, so that large scores indicate darker lines. The matched reference for each block used its six closest eligible repeats within six pitches. Training and validation blocks, path targets and their known second views were excluded from the reference pool. For the cross-column comparison we rotated the same sets of six by half the number of targets in the strip, rounded down, in order of lateral position. Every reassigned set came from a different track.

We took the mean of bilinearly interpolated scores along each line. Each central line was compared with both parallels on the same block (902 comparisons, half credit for ties). The last two columns show exploratory differences in two strata of the absolute line angle, each in percentage points. The angle split uses the original path coordinates.

| Score | Raw wins | Cross wins | Matched wins | Matched minus cross (pp) | <22.5 deg (163) | >=22.5 deg (288) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 204 | 486 | 515 | +3.2 [-1.3, 7.8] | 1.8 | 4.0 |
| PatchCore | 99 | 514 | 545 | +3.4 [-0.5, 7.4] | 3.1 | 3.6 |
| EfficientAD-S | 546 | 493 | 504 | +1.2 [-3.7, 6.2] | 1.5 | 1.0 |
| Dinomaly | 231 | 560 | 587 | +3.0 [-0.6, 6.6] | 3.7 | 2.6 |
| Darkness | 206 | 584 | 655 | +7.9 [4.0, 11.7] | 9.8 | 6.8 |

**Reference-only check.** Several raw scores favored the parallels. To check the role of position, we repeated the comparison on the median of the six matched reference maps at exactly the same three lines, excluding the target. The predicted position won 13.1% for INP-Former, 6.0% for PatchCore, 56.8% for EfficientAD-S, 7.6% for Dinomaly, 22.8% for Darkness. The strongly uneven raw response therefore also occurs at the same positions on other blocks.

**Peaks near each line.** Counts give central / first parallel / second parallel. Each line receives at most one hit if a selected peak falls within 6 px of a sampled point. Lists cover these 451 blocks only. For each segment we subtracted the mean of the two parallel indicators from the central indicator. The last column compares that difference for matched versus cross-column references in percentage points. Intervals here and in Table VI resample 321 complete trajectories in 10,000 draws (seed 20261213) using the released frequency table in file order.

| Score | Marks | Raw | Cross | Matched | Net change (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 54 | 2 / 0 / 0 | 5 / 0 / 0 | 4 / 1 / 0 | -0.3 [-1.2, 0.5] |
| INP-Former | 109 | 5 / 0 / 0 | 8 / 2 / 0 | 6 / 2 / 1 | -0.6 [-1.3, 0.0] |
| INP-Former | 219 | 7 / 2 / 0 | 10 / 4 / 3 | 11 / 6 / 5 | -0.2 [-1.5, 1.0] |
| PatchCore | 54 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0 (constant) |
| PatchCore | 109 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0.0 (constant) |
| PatchCore | 219 | 1 / 0 / 0 | 3 / 0 / 1 | 0 / 1 / 1 | -0.8 [-1.7, 0.0] |
| EfficientAD-S | 54 | 2 / 0 / 0 | 3 / 0 / 1 | 3 / 0 / 1 | +0.0 [0.0, 0.0] |
| EfficientAD-S | 109 | 3 / 0 / 1 | 6 / 1 / 4 | 7 / 1 / 2 | +0.4 [-0.6, 1.5] |
| EfficientAD-S | 219 | 6 / 0 / 2 | 9 / 2 / 7 | 11 / 2 / 5 | +0.7 [-0.3, 1.8] |
| Dinomaly | 54 | 2 / 1 / 0 | 2 / 1 / 0 | 2 / 1 / 0 | +0.0 [0.0, 0.0] |
| Dinomaly | 109 | 2 / 1 / 1 | 4 / 1 / 1 | 4 / 1 / 1 | +0.0 [0.0, 0.0] |
| Dinomaly | 219 | 4 / 1 / 1 | 8 / 3 / 1 | 8 / 4 / 1 | -0.1 [-0.5, 0.2] |
| Darkness | 54 | 3 / 0 / 0 | 4 / 0 / 2 | 2 / 0 / 1 | -0.3 [-1.1, 0.4] |
| Darkness | 109 | 11 / 0 / 0 | 5 / 1 / 3 | 6 / 1 / 2 | +0.3 [-0.5, 1.3] |
| Darkness | 219 | 19 / 0 / 0 | 8 / 3 / 3 | 9 / 4 / 4 | +0.0 [-1.4, 1.5] |

These are geometric comparisons conditional on the endpoint search. The local win fraction differs from the pooled AUROC in S3d, which compares line scores across segments in a second image. A peak on an ungraded path does not establish a defect.

<a id="s4-reading-protocol"></a>

## Section S4. Human Reading Protocol, Candidate Strata, and Selection Sensitivity

### S4a. Candidate frames, sampling strata, and reading sessions

Two blinded human-reading campaigns supply all natural-defect labels. Readers used the visual criteria below. The display withheld detector identities, scores and sampling strata. Touching candidates appeared as a context crop beside a magnified target crop (codes: 0 normal, 1 clear block-touching defect, 2 faint or ambiguous touching mark, 3 bare metal only). Wall candidates appeared as seven-crop odd-one-out panels shuffling the inspected crop among its six same-column repeats; a positive required both identifying the inspected crop and locating the defect on a wall.

**First sample (284 blocks).** Blocks were stratified by the block scores of five selection detectors. Touching candidates pooled the 32 marks/MP marks of all 16 methods clustered within 8 px (1,166 centers), from which stratified sampling drew 175 centers, yielding Touch-28 (28 clear, 55 clear or faint). Wall-85 confirmed 85 wall defects among 94 historical dark-wall candidates in 79 of those 284 blocks (1 nominated by the prototype residual alone, 68 jointly, and 16 by non-prototype sources only: 9 another detector, 5 rule-only, 2 random-only).

**Fresh sample (1,000 random blocks, 15.21 MP).** Drawn outside training, calibration, and prior reading, the 1,000 blocks were ranked by each block's best rank across seven detector scores (D, LF, P, INP, Di, D+INP, D+Di). Stratified reading covered all 24 blocks of the top stratum (weight 1.000), 40 of 147 in the middle stratum (weight 3.675), and 60 of 829 in the remaining stratum (weight 13.817), totaling 124 read blocks. All 345 touching centers pooled from the 16-detector frame on these 124 blocks were read, yielding Fresh-31 (31 clear, 92 clear or faint). For Fresh-28 walls, four initial methods nominated 207 centers and expansion to 18 methods added 166 centers (373 total after 8-px merging); two seeded 30-item blinded draws (enriched by preliminary odd-one-out screening) confirmed 20 and 8 wall sites (28 total).

**How the 60 wall candidates were sampled.** The preliminary screens used GPT-6.2 (A) and Claude Opus 5.5 (B), identified by their execution records. Each panel contained the inspected crop and six physical repeats in shuffled order, with a 41 × 41 px view and a 23 × 23 px central enlargement. The target index was hidden in each panel. The following summarizes the visual instructions.

*Compare the seven crops within 8 px of the center. If one crop shows a distinct local mark, give its column (1 to 7) and classify the mark as a wall spot or notch (w), or another local difference (o). Return 0 if no crop stands out. Ignore overall brightness changes, shifts and features shared by several repeats.*

After restoring the hidden order, a screen counted as positive only if it selected the inspected crop and returned w. The initial B instructions permitted a dark or bright wall spot. For the additional candidates, B was asked to look for a dark spot or notch. A human wall call required a dark local mark. The strata were both screens positive, A alone positive and all remaining cases (including B alone). This asymmetric selection rule affects the composition of the wall sample. The boundary sample used every nomination on the 124 blocks.

Within each pool we drew up to ten candidates per stratum without replacement and filled spare slots from the remaining candidates (seed 65803). The reader saw the shuffled panels in a new order (seed 65804), with the screening results hidden. The last column gives the expected number selected under a simple random draw of 30 from that pool.

| Pool | Screen | Eligible | Read | Human positives | Expected reads |
| --- | ---: | ---: | ---: | ---: | ---: |
| Initial | Both | 17 | 10 | 8 | 2.46 |
| Initial | A only | 34 | 10 | 10 | 4.93 |
| Initial | Remaining | 156 | 10 | 2 | 22.61 |
| Additional | Both | 1 | 1 | 1 | 0.18 |
| Additional | A only | 7 | 7 | 7 | 1.27 |
| Additional | Remaining | 158 | 22 | 0 | 28.55 |

**Sensitivity to screening.** We held the 124 blocks fixed and assigned each mark in score order to the nearest unclaimed center within 8 px among all 373 nominations before consulting grades. This gave the same recovery rates on the 28 graded positives as matching directly to those sites. We then weighted each graded positive by the number eligible divided by the number read in its pool and stratum. The table reports mean recovery across 121–486 marks and three fits, first with equal site weights and then with these sampling weights (%).

| Detector | Raw | Cross | Matched |
| --- | ---: | ---: | ---: |
| INP-Former | 31.2 / 30.3 | 37.3 / 46.2 | 45.3 / 48.8 |
| PatchCore | 20.3 / 12.4 | 24.2 / 20.6 | 40.8 / 30.8 |
| EfficientAD-S | 53.7 / 55.3 | 59.9 / 62.7 | 66.3 / 66.3 |
| Dinomaly | 58.7 / 60.1 | 69.7 / 79.1 | 76.0 / 70.7 |

Two confirmed spots among the 156 remaining initial candidates each carry weight 15.6. Together they account for 35.9% of the weighted positive count. Matching columns still ranked the graded spots ahead of raw scores on average for all four detectors. For Dinomaly the comparison against other columns reversed. These ratios address the second draw within the 124 sampled blocks. They cannot estimate the prevalence of wall damage on the roll.

### S4b. Inter-rater agreement and second-reader substitution sensitivity

The second reader (R2) blindly cross-read 50 touching and 50 wall items sampled for disagreement and control coverage (code 3 was unused). Pooling touch and wall mixes unequal base rates (16% clear touch vs 60% wall for R1), so per-task κ is primary. Intra-rater checks on hidden duplicates gave touch four-class κ = 0.863, touch clear κ = 0.889 (n = 30), and wall κ = 1.000 (n = 10).

| Cross-read task (R1 vs R2) | Confusion cell counts | Agreement | Cohen's κ |
| --- | --- | ---: | ---: |
| Touch 4-class (n = 50) | R1=0: 31 / 0 / 1; R1=1: 1 / 6 / 1; R1=2: 1 / 3 / 6 (R2 = 0/1/2) | 86.0% | 0.729 |
| Touch clear vs not (n = 50) | TN = 39, FP(R2) = 3, FN(R2) = 2, TP = 6 | 90.0% | 0.646 |
| Wall positive vs not (n = 50) | TN = 18, FP(R2) = 2, FN(R2) = 6, TP = 24 | 84.0% | 0.677 |
| Combined binary (n = 100; mixed prevalence) | TN = 57, FP(R2) = 5, FN(R2) = 8, TP = 30 | 87.0% | 0.720 |

**Substitution sensitivity (r = 8).** Replacing R1's labels with R2's on the cross-read overlap and rescoring the full panels left D+INP ‖ LF first on Fresh clear at 32 marks/MP (30/34) and Holdout clear at 138 marks (17/26), and tied with D+Di ‖ LF at K = 243 (29/34). Scoring the 50-item cross-read alone at 32 marks/MP likewise placed D+INP ‖ LF (R1 6/8, R2 9/9 touch; R1 26/30, R2 24/26 wall) and D+Di ‖ LF (R1 7/8, R2 9/9 touch; R1 24/30, R2 22/26 wall) at or near the panel maxima.

| Panel (population, operating point, radius, label) | Overlap | Positives | D+INP ‖ LF | D+Di ‖ LF | Methods at the maximum |
|---|---:|---:|---:|---:|---:|
| roll, cal32, r8, clear | 18 | 26 | 23 | 25 | D+Di ‖ LF |
| roll, cal32, r8, clear_faint | 18 | 54 | 37 | 38 | D+Di ‖ LF |
| hold, cal32, r8, clear | 18 | 26 | 23 | 25 | D+Di ‖ LF |
| hold, cal32, r8, clear_faint | 18 | 54 | 36 | 38 | D+Di ‖ LF |
| fresh, cal32, r8, clear | 24 | 34 | 30 | 29 | D+INP ‖ LF |
| fresh, cal32, r8, clear_faint | 24 | 92 | 61 | 60 | Di, P+Di, D+INP ‖ LF |
| roll, exact, r8, clear | 18 | 26 | 15 | 14 | LF, P+Di, D+INP ‖ LF |
| roll, exact, r8, clear_faint | 18 | 54 | 20 | 20 | LF, D+INP ‖ LF, D+Di ‖ LF |
| hold, exact, r8, clear | 18 | 26 | 17 | 15 | D+INP ‖ LF |
| hold, exact, r8, clear_faint | 18 | 54 | 20 | 20 | INP+E, D+INP ‖ LF, D+Di ‖ LF |
| fresh, exact, r8, clear | 24 | 34 | 29 | 29 | D+INP ‖ LF, D+Di ‖ LF |
| fresh, exact, r8, clear_faint | 24 | 92 | 57 | 56 | D+INP ‖ LF |

### S4c. Provenance of Fresh-28 and historical Wall-85 nominations

Cells partition the 28 confirmed fresh wall sites by nominating source (Joint / D-only / Non-D-only) under exact originating coordinates, the same-stage 8-px suppression neighborhood, and the expanded 18-method neighborhood, together with Original (/20) and Expansion (/8) draws.

| Method | Exact (7 / 13 / 8) | Same-stage 8 px (17 / 7 / 4) | Expanded 18-method (20 / 6 / 2) | Orig. /20 and Exp. /8 |
| --- | ---: | ---: | ---: | ---: |
| D | 7 / 5 / 3 | 12 / 3 / 0 | 13 / 2 / 0 | 15 / 0 |
| LF | 3 / 3 / 5 | 8 / 0 / 3 | 10 / 0 / 1 | 10 / 1 |
| INP | 5 / 3 / 2 | 10 / 0 / 0 | 10 / 0 / 0 | 10 / 0 |
| P | 3 / 1 / 3 | 5 / 0 / 2 | 6 / 0 / 1 | 6 / 1 |
| E | 6 / 5 / 5 | 13 / 1 / 2 | 16 / 0 / 0 | 16 / 0 |
| Di | 6 / 5 / 8 | 14 / 1 / 4 | 17 / 0 / 2 | 16 / 3 |
| INP+E | 7 / 4 / 5 | 14 / 0 / 2 | 16 / 0 / 0 | 16 / 0 |
| P+Di | 4 / 4 / 5 | 10 / 0 / 3 | 12 / 0 / 1 | 12 / 1 |
| E+Di | 7 / 6 / 6 | 15 / 1 / 3 | 18 / 0 / 1 | 17 / 2 |
| D+INP | 7 / 7 / 3 | 15 / 2 / 0 | 16 / 1 / 0 | 17 / 0 |
| D+Di | 7 / 10 / 4 | 15 / 6 / 0 | 16 / 5 / 0 | 17 / 4 |
| D+INP+LF | 7 / 5 / 4 | 14 / 1 / 1 | 16 / 0 / 0 | 16 / 0 |
| INP+E ‖ P+Di | 6 / 4 / 5 | 12 / 0 / 3 | 14 / 0 / 1 | 14 / 1 |
| D ‖ LF | 4 / 6 / 5 | 11 / 2 / 2 | 14 / 1 / 0 | 15 / 0 |
| D+INP ‖ LF | 7 / 5 / 5 | 14 / 1 / 2 | 17 / 0 / 0 | 17 / 0 |
| D+Di ‖ LF | 7 / 7 / 5 | 14 / 3 / 2 | 17 / 2 / 0 | 19 / 0 |
| D+Di+LF | 7 / 8 / 6 | 14 / 4 / 3 | 17 / 3 / 1 | 18 / 3 |
| P+INP | 5 / 3 / 1 | 9 / 0 / 0 | 9 / 0 / 0 | 9 / 0 |
| D+LF | 6 / 7 / 5 | 13 / 3 / 2 | 16 / 2 / 0 | 16 / 2 |
| P+INP+Di+E | 6 / 5 / 6 | 13 / 1 / 3 | 16 / 0 / 1 | 16 / 1 |

**Three-fit recovery by nomination source at 32 marks/MP (r = 8).** Entries list Triplets 1 / 2 / 3. Against INP+E ‖ P+Di on the eight non-D-only fresh wall sites, either hybrid had paired differences of 0.0 [−40.0, 40.0], +12.5 [−33.3, 60.0], and 0.0 [−40.0, 40.0] pp across fits (discordances 1:1, 2:1, 1:1); with eight sites, these data do not establish equivalence.

| Method | Fresh, non-D only /8 | Fresh, D-proposed /20 | Fresh, all /28 | Historical, no prototype /16 |
|---|---:|---:|---:|---:|
| D+INP ‖ LF | 5/5/5 | 12/12/13 | 17/17/18 | 10/12/8 |
| D+Di ‖ LF | 5/5/5 | 14/13/14 | 19/18/19 | 9/10/9 |
| INP+E ‖ P+Di | 5/4/5 | 10/11/10 | 15/15/15 | 11/11/8 |

### S4d. Inverse-probability stratum weighting sensitivity

Across the three fresh-block strata (24/24 weight 1.000, 40/147 weight 3.675, 60/829 weight 13.817), the 31 confirmed clear sites distribute as 18 (top), 11 (middle), and 2 (lowest stratum; sum of weights 86.06, so the two lowest-stratum sites carry 32.1% of the Horvitz-Thompson weight; for the 92 clear-or-faint sites the stratum counts are 37, 35, and 20, total weight 441.96). Weighting clear-site outcomes by inverse block inclusion probability leaves INP-Former Q − S positive (+15.1 → +12.9 pp at K = 243) but reverses Dinomaly Q − S (+6.5 → −6.4 pp at K = 243) because Dinomaly S, B, and R recover one of the two heavily weighted lowest-stratum sites in all three fits whereas Q does not recover it by K = 243. The unweighted counts in Section S5a therefore describe recovery on the surveyed sites rather than a roll-wide census.

| Family and rule (3-fit mean) | K=243 unwt. (%) | K=243 IPW (%) | Mean unwt. (%) | Mean IPW (%) | Lowest-stratum hits (K=243) |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former U | 50.5 | 38.9 | 50.3 | 38.3 | 0.00 / 2 |
| INP-Former S | 68.8 | 51.5 | 72.0 | 55.7 | 0.33 / 2 |
| INP-Former B | 77.4 | 60.8 | 82.4 | 72.3 | 0.33 / 2 |
| INP-Former R | 75.3 | 58.0 | 77.3 | 63.9 | 0.33 / 2 |
| INP-Former Q | 83.9 | 64.4 | 83.8 | 63.1 | 0.00 / 2 |
| INP-Former Q − S (pp) | +15.1 | +12.9 | +11.8 | +7.4 | — |
| INP-Former Q − B (pp) | +6.5 | +3.6 | +1.4 | −9.2 | — |
| INP-Former B − S (pp) | +8.6 | +9.3 | +10.4 | +16.6 | — |
| Dinomaly U | 62.4 | 44.2 | 62.1 | 45.7 | 0.00 / 2 |
| Dinomaly S | 77.4 | 67.6 | 78.6 | 65.5 | 1.00 / 2 |
| Dinomaly B | 79.6 | 70.5 | 81.6 | 75.0 | 1.00 / 2 |
| Dinomaly R | 77.4 | 67.6 | 79.1 | 73.2 | 1.00 / 2 |
| Dinomaly Q | 83.9 | 61.3 | 81.4 | 61.3 | 0.00 / 2 |
| Dinomaly Q − S (pp) | +6.5 | −6.4 | +2.8 | −4.1 | — |
| Dinomaly Q − B (pp) | +4.3 | −9.2 | −0.3 | −13.7 | — |
| Dinomaly B − S (pp) | +2.2 | +2.8 | +3.1 | +9.5 | — |

**Holdout site-weighted (Horvitz-Thompson) recall at 32 marks/MP (r = 8).** On the 284 first-sample blocks (1,166 pooled touching candidates, 175 read), inverse site-inclusion weighting estimates recovery across the 16-detector candidate frame alongside pooled Wall-113 hits.

| Method | Clear (%) | Clear or faint (%) | Wall-113 /113 |
|---|---:|---:|---:|
| D | 45.55 | 28.87 | 83 |
| LF | 68.39 | 57.95 | 60 |
| INP | 41.75 | 42.37 | 77 |
| P | 57.01 | 46.23 | 39 |
| E | 49.34 | 40.67 | 85 |
| Di | 75.90 | 59.95 | 92 |
| INP+E | 60.72 | 54.38 | 93 |
| P+Di | 68.39 | 54.18 | 76 |
| E+Di | 61.21 | 58.68 | 95 |
| D+INP | 53.14 | 50.58 | 97 |
| D+Di | 58.16 | 49.24 | 101 |
| D+INP+LF | 68.81 | 56.32 | 96 |
| INP+E ‖ P+Di | 79.78 | 63.55 | 90 |
| D ‖ LF | 75.99 | 55.86 | 80 |
| D+INP ‖ LF | 75.98 | 61.63 | 94 |
| D+Di ‖ LF | 84.81 | 62.51 | 96 |

### S4e. Reference subtraction on reader-graded sites (Table V(b))

We ranked all 1,000 targets for each model, fit and reference. Only the 124 blocks selected for reading contribute graded sites. A peak can claim only the nearest unclaimed site within 8 px in its block. We match separately to the 31 clear boundary sites and the 28 confirmed wall spots. Broad denotes the 92 clear or faint boundary sites. The later allocation experiment in S5 uses the original learned maps with D and LF.

We removed all 1,000 targets, training and validation blocks and known repeat captures of these blocks from the reference pool. We then chose six eligible repeats along each track in order of distance, preferring the forward position in a tie. Exclusion changed 60 of the 1,000 reference sets. Cross shifts entire reference sets by half the number of targets in a strip, rounded down, after sorting by column. Median lateral separation was 1,817 px. Global subtracts the pointwise median of the 760 calibration maps used in A1. None of these 760 blocks was a target.

We used the existing global fits in the order given in S5c. Seeds for INP-Former, PatchCore, EfficientAD-S and Dinomaly were (631, 11, 647, 647), (632, 12, 648, 648) and (633, 13, 649, 649). The PatchCore seed controls memory selection. We recomputed scores on the same L40S configuration for all fits and references. A pilot on 32 targets showed small differences from archived RTX 5060 scores. For EfficientAD-S, replay of both additional fits on the CPU agreed with the L40S to within 0.11% of a score standard deviation in mean absolute error. Scores for INP-Former and Dinomaly matched the archived maps on the 32 targets exactly. For PatchCore the correlation exceeded 0.9998 in both additional fits. All reference comparisons here use the L40S rankings.

**Sites found in the first 243 marks.** Each entry gives fit 1 / fit 2 / fit 3. Added and lost count sites found only by the matched or only by the raw list, respectively. Figure 6 uses PatchCore fit 1. In (a) and (b), we chose the lower median rank among sites recovered by Matched but missed by Raw and Cross at 243 marks.

| Detector | Set | Raw | Global | Cross | Matched | Added | Lost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | Boundary | 11 / 13 / 11 | 12 / 14 / 14 | 12 / 14 / 14 | 13 / 14 / 14 | 2 / 1 / 3 | 0 / 0 / 0 |
| PatchCore | Boundary | 13 / 14 / 14 | 17 / 18 / 20 | 16 / 16 / 17 | 23 / 20 / 21 | 10 / 7 / 7 | 0 / 1 / 0 |
| EfficientAD-S | Boundary | 11 / 11 / 10 | 14 / 14 / 15 | 14 / 13 / 15 | 15 / 15 / 16 | 4 / 4 / 6 | 0 / 0 / 0 |
| Dinomaly | Boundary | 20 / 22 / 21 | 22 / 22 / 22 | 23 / 23 / 23 | 24 / 24 / 24 | 4 / 2 / 3 | 0 / 0 / 0 |
| INP-Former | Wall | 9 / 8 / 8 | 10 / 10 / 10 | 10 / 11 / 10 | 11 / 12 / 10 | 2 / 4 / 3 | 0 / 0 / 1 |
| PatchCore | Wall | 4 / 5 / 5 | 6 / 6 / 7 | 6 / 5 / 7 | 11 / 10 / 11 | 7 / 5 / 6 | 0 / 0 / 0 |
| EfficientAD-S | Wall | 14 / 15 / 15 | 16 / 16 / 18 | 16 / 15 / 17 | 18 / 17 / 18 | 4 / 2 / 3 | 0 / 0 / 0 |
| Dinomaly | Wall | 15 / 17 / 15 | 20 / 19 / 19 | 18 / 18 / 18 | 20 / 20 / 19 | 5 / 3 / 4 | 0 / 0 / 0 |
| INP-Former | Broad | 26 / 26 / 21 | 29 / 30 / 28 | 28 / 31 / 27 | 29 / 32 / 29 | 5 / 8 / 11 | 2 / 2 / 3 |
| PatchCore | Broad | 29 / 30 / 30 | 35 / 38 / 38 | 35 / 35 / 33 | 49 / 46 / 45 | 23 / 20 / 19 | 3 / 4 / 4 |
| EfficientAD-S | Broad | 29 / 30 / 29 | 36 / 34 / 37 | 35 / 33 / 35 | 36 / 36 / 37 | 8 / 7 / 9 | 1 / 1 / 1 |
| Dinomaly | Broad | 53 / 55 / 53 | 56 / 55 / 54 | 56 / 55 / 56 | 58 / 59 / 56 | 10 / 8 / 8 | 5 / 4 / 5 |

**Mean recovery across 121–486 marks.** The three fit-specific gains compare Matched with Cross. Remaining columns give mean gains (pp) and pointwise 95% intervals. We averaged over fits within site and resampled whole blocks 20,000 times, preserving the pairing (25 boundary, 26 wall or 63 broad blocks). Intervals condition on the fitted models, observed sites and lists.

**Reproducing the intervals.** For each block we count graded sites and sum the difference in hits over all three fits and 366 list lengths. The public histogram gives the frequency of each pair of counts. We expand these pairs in lexicographic order and resample blocks with replacement (NumPy PCG64, seed 20261212 per contrast). In each draw we divide the net count by the number of sampled sites times 1,098, multiply by 100 and take the 2.5th and 97.5th percentiles across draws.

| Detector | Set | vs. Cross by fit | vs. Raw | vs. Global | vs. Cross |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | Boundary | +6.1 / +1.7 / +1.6 | +8.1 [3.7, 12.6] | +3.3 [0.5, 7.0] | +3.1 [0.5, 6.7] |
| PatchCore | Boundary | +22.3 / +22.2 / +18.7 | +25.5 [14.5, 37.6] | +13.4 [5.9, 22.0] | +21.1 [11.7, 32.1] |
| EfficientAD-S | Boundary | +4.3 / +4.0 / +3.0 | +12.9 [4.7, 21.1] | +3.1 [0.8, 5.4] | +3.7 [0.6, 6.5] |
| Dinomaly | Boundary | +5.8 / +5.4 / +5.9 | +4.9 [0.7, 9.7] | +5.9 [2.1, 10.9] | +5.7 [1.3, 12.2] |
| INP-Former | Wall | +12.3 / +9.3 / +2.4 | +14.1 [7.6, 21.1] | +8.6 [0.7, 16.1] | +8.0 [0.2, 15.5] |
| PatchCore | Wall | +18.8 / +16.8 / +14.2 | +20.5 [9.6, 32.4] | +15.9 [5.8, 27.4] | +16.6 [6.0, 27.9] |
| EfficientAD-S | Wall | +7.7 / +5.4 / +6.2 | +12.6 [5.0, 22.4] | +6.1 [2.6, 10.2] | +6.4 [2.6, 11.1] |
| Dinomaly | Wall | +5.3 / +5.7 / +8.0 | +17.3 [8.3, 26.8] | +4.3 [-2.7, 10.9] | +6.4 [-2.1, 14.5] |
| INP-Former | Broad | +3.1 / +3.1 / +2.7 | +6.1 [0.3, 11.5] | +2.3 [-1.1, 5.6] | +2.9 [0.2, 5.7] |
| PatchCore | Broad | +15.8 / +15.8 / +18.2 | +20.3 [12.9, 28.3] | +13.5 [6.1, 21.3] | +16.6 [9.4, 24.4] |
| EfficientAD-S | Broad | +0.9 / +2.8 / +1.7 | +7.8 [3.2, 12.5] | +0.2 [-5.1, 3.8] | +1.8 [-2.4, 5.4] |
| Dinomaly | Broad | +2.6 / +1.7 / +1.3 | +3.7 [-2.6, 9.3] | +1.3 [-2.8, 4.7] | +1.9 [-2.4, 5.8] |

**Longer lists.** The first numeric column gives mean counts at 486 marks (Raw / Global / Cross / Matched). Subsequent columns give mean recovery percentages across list lengths for Cross / Matched. Peak suppression remains at 8 px. The final column excludes from both sets the five pairs of sites that coincide within 8 px, leaving 26 boundary marks and 23 wall spots. The scores and lists are unchanged.

| Detector | Set | Mean hits at 486 | 4 px | 8 px | 12 px | Separate sites, 8 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | Boundary | 13.0 / 13.7 / 13.7 / 15.3 | 36.9 / 40.6 | 43.4 / 46.5 | 43.4 / 46.5 | 36.3 / 38.2 |
| PatchCore | Boundary | 17.3 / 20.3 / 19.3 / 27.0 | 46.4 / 64.7 | 51.8 / 72.9 | 51.8 / 72.9 | 58.3 / 79.5 |
| EfficientAD-S | Boundary | 13.7 / 16.3 / 16.3 / 17.3 | 46.2 / 49.9 | 46.2 / 49.9 | 46.2 / 51.2 | 38.6 / 41.7 |
| Dinomaly | Boundary | 26.0 / 24.0 / 23.7 / 27.0 | 68.0 / 76.6 | 72.3 / 78.0 | 74.4 / 79.0 | 67.0 / 73.8 |
| INP-Former | Wall | 10.3 / 11.0 / 11.0 / 15.7 | 37.3 / 45.3 | 37.3 / 45.3 | 37.3 / 45.5 | 28.0 / 35.6 |
| PatchCore | Wall | 8.0 / 8.7 / 8.7 / 14.0 | 23.9 / 39.6 | 24.2 / 40.8 | 24.2 / 40.8 | 25.5 / 41.2 |
| EfficientAD-S | Wall | 16.3 / 18.0 / 18.3 / 22.3 | 58.7 / 65.1 | 59.9 / 66.3 | 59.9 / 66.3 | 54.3 / 60.6 |
| Dinomaly | Wall | 19.0 / 24.7 / 24.7 / 24.0 | 69.7 / 76.0 | 69.7 / 76.0 | 69.7 / 76.0 | 63.1 / 70.8 |

**Sampling.** We repeated the boundary comparison with inverse block-inclusion weights (S4d). Only two clear sites fall in the lowest sampling stratum. S4a examines the separate second-stage draw for wall spots. Entries give mean recovery (%) for Cross / Matched over 121–486 marks. The original pool includes the raw detectors and combinations using them. Only two to five clear sites per detector were nominated exclusively by methods outside that detector's family.

| Detector | Clear | Clear, weighted | Broad | Broad, weighted |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 43.4 / 46.5 | 34.3 / 35.4 | 31.7 / 34.6 | 21.4 / 21.1 |
| PatchCore | 51.8 / 72.9 | 44.1 / 74.0 | 39.9 / 56.5 | 25.7 / 40.6 |
| EfficientAD-S | 46.2 / 49.9 | 34.7 / 36.6 | 39.5 / 41.3 | 25.6 / 25.3 |
| Dinomaly | 72.3 / 78.0 | 63.3 / 68.6 | 62.4 / 64.3 | 45.2 / 46.3 |

**Reference selection, first fit.** Reversing the shift changed mean recovery by at most 3.45 pp. Restoring ordinary neighbors changed it by at most 0.66 pp.

### S4f. Longer training and suppression of nearby peaks

**Longer training.** We rescored all 1,000 targets and their reference blocks with the extended weights from Table VII. Short and Long share the first fit's seed, training blocks and evaluation geometry. The update counts were 1,024 and 8,192 for INP-Former, 4,096 and 17,500 for EfficientAD-S, and 4,096 and 5,000 for Dinomaly. PatchCore selects a memory bank and has no corresponding update schedule. We retained the same reference assignments, 8-px suppression and human grades.

In both tables each cell gives hits at 243 marks / mean recovery (%) across 121–486 marks. Boundary and Wall have 31 and 28 graded sites, respectively. Each row in the first table refers to one fitted model.

| Detector | Sites | Fit | Raw | Global | Cross | Matched |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | Boundary | Short | 11 / 33.9 | 12 / 39.9 | 12 / 40.3 | 13 / 46.4 |
| INP-Former | Boundary | Long | 14 / 47.2 | 15 / 47.5 | 15 / 47.4 | 17 / 54.6 |
| INP-Former | Wall | Short | 9 / 30.7 | 10 / 36.9 | 10 / 37.1 | 11 / 49.3 |
| INP-Former | Wall | Long | 12 / 42.9 | 13 / 49.3 | 13 / 47.4 | 18 / 65.1 |
| EfficientAD-S | Boundary | Short | 11 / 37.2 | 14 / 45.7 | 14 / 45.1 | 15 / 49.4 |
| EfficientAD-S | Boundary | Long | 15 / 52.7 | 17 / 54.6 | 16 / 55.4 | 17 / 58.1 |
| EfficientAD-S | Wall | Short | 14 / 52.2 | 16 / 59.9 | 16 / 59.3 | 18 / 67.0 |
| EfficientAD-S | Wall | Long | 17 / 60.7 | 17 / 64.2 | 17 / 63.5 | 19 / 68.7 |
| Dinomaly | Boundary | Short | 20 / 72.6 | 22 / 72.6 | 23 / 72.5 | 24 / 78.4 |
| Dinomaly | Boundary | Long | 21 / 73.7 | 23 / 72.6 | 23 / 72.8 | 24 / 78.2 |
| Dinomaly | Wall | Short | 15 / 57.8 | 20 / 73.1 | 18 / 71.3 | 20 / 76.6 |
| Dinomaly | Wall | Long | 16 / 59.3 | 20 / 72.7 | 18 / 71.0 | 20 / 76.0 |

Longer training improved raw boundary counts for all three models. The additional boundary hits with matched references over raw scores fell from four to two for EfficientAD-S and from four to three for Dinomaly, and rose from two to three for INP-Former.

**Removing the 8-px suppression rule.** We kept the 9 × 9 peak window and the 8-px distance for matching reader sites fixed. At r = 0 we merged only exact duplicate marks, while at r = 8 we also skipped neighbors within 8 px. These rows average the original three fits of Table V.

| Detector | Sites | r (px) | Raw | Global | Cross | Matched |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | Boundary | 0 | 11.7 / 38.3 | 13.3 / 43.2 | 13.3 / 43.4 | 13.7 / 46.5 |
| INP-Former | Boundary | 8 | 11.7 / 38.4 | 13.3 / 43.2 | 13.3 / 43.4 | 13.7 / 46.5 |
| INP-Former | Wall | 0 | 8.0 / 31.0 | 10.0 / 36.7 | 10.3 / 37.3 | 11.0 / 45.1 |
| INP-Former | Wall | 8 | 8.3 / 31.2 | 10.0 / 36.7 | 10.3 / 37.3 | 11.0 / 45.3 |
| PatchCore | Boundary | 0 | 13.0 / 46.0 | 18.3 / 58.1 | 15.0 / 50.8 | 21.3 / 72.4 |
| PatchCore | Boundary | 8 | 13.7 / 47.3 | 18.3 / 59.5 | 16.3 / 51.8 | 21.3 / 72.9 |
| PatchCore | Wall | 0 | 4.7 / 18.9 | 6.0 / 23.8 | 5.0 / 22.9 | 10.0 / 39.7 |
| PatchCore | Wall | 8 | 4.7 / 20.3 | 6.3 / 24.8 | 6.0 / 24.2 | 10.7 / 40.8 |
| EfficientAD-S | Boundary | 0 | 10.7 / 36.9 | 14.3 / 46.7 | 14.0 / 46.1 | 15.3 / 49.9 |
| EfficientAD-S | Boundary | 8 | 10.7 / 37.0 | 14.3 / 46.8 | 14.0 / 46.2 | 15.3 / 49.9 |
| EfficientAD-S | Wall | 0 | 14.7 / 53.7 | 16.7 / 60.2 | 16.0 / 59.8 | 17.7 / 66.2 |
| EfficientAD-S | Wall | 8 | 14.7 / 53.7 | 16.7 / 60.2 | 16.0 / 59.9 | 17.7 / 66.3 |
| Dinomaly | Boundary | 0 | 20.7 / 72.4 | 22.0 / 72.0 | 23.0 / 72.1 | 24.0 / 77.9 |
| Dinomaly | Boundary | 8 | 21.0 / 73.1 | 22.0 / 72.2 | 23.0 / 72.3 | 24.0 / 78.0 |
| Dinomaly | Wall | 0 | 15.3 / 58.2 | 19.3 / 71.2 | 18.0 / 69.1 | 19.7 / 75.8 |
| Dinomaly | Wall | 8 | 15.7 / 58.7 | 19.3 / 71.7 | 18.0 / 69.7 | 19.7 / 76.0 |

At 243 marks with exact merging, each of the three fits of each detector found more graded sites with matched references than with raw scores. The gains ranged from one to ten boundary sites and two to six wall sites. With 8-px suppression the corresponding ranges were one to ten and two to seven. Cross and Matched tied in some fits.

### S4g. Reordering a fixed set of human-graded boundary candidates (Table V(a))

This exploratory comparison keeps the reviewed locations fixed. All 345 boundary candidates on the 124 sampled blocks received a human grade. The 345 sites occurred on 103 blocks. Of these sites, 31 showed clear contact, 61 faint or ambiguous contact, eight a mark confined to bare metal and 245 no local mark. Only clear contact counts as positive in the main comparison. We excluded the wall panel because only a sample of the wall candidates received grades.

**Nominations.** To evaluate a detector we required at least one nomination from a method containing neither that detector nor D or LF. For example, an INP-Former nomination sufficed to include a site in the PatchCore comparison. A nomination by PatchCore alone did not. Multiple methods could nominate the same site. The original sample of blocks and the locations of the merged centers still reflect the full set of methods. Each row compares scores on its own fixed panel. Cross-row differences do not compare detectors on a common sample.

**Scoring.** For each fit, we took the highest score within 8 px of each graded center under each of the four reference choices. We ranked the candidates in descending order. We gave each candidate its block's inverse sampling weight (1, 147/40 or 829/60). At each distinct score threshold we multiplied weighted precision by the increment in weighted recall and summed these products for non-interpolated average precision (AP). Equal scores enter together. We averaged AP across three fits. The weighted proportion of clear sites and all AP values are percentages.

| Detector | Clear / total | Weighted clear (%) | Raw | Global | Cross | Matched | Matched minus cross (pp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 28 / 185 | 7.1 | 22.5 | 27.2 | 27.6 | 31.4 | +3.9 [-0.6, 9.1] |
| PatchCore | 25 / 215 | 4.7 | 28.4 | 33.5 | 30.7 | 50.9 | +20.3 [6.9, 33.9] |
| EfficientAD-S | 28 / 194 | 6.8 | 18.4 | 19.0 | 19.8 | 24.5 | +4.7 [0.9, 10.2] |
| Dinomaly | 26 / 208 | 4.7 | 25.8 | 28.6 | 27.9 | 33.5 | +5.6 [-0.8, 12.7] |

We resampled 24, 40 and 60 blocks with replacement within the three strata, retaining all candidates and fits of each drawn block. We used 10,000 paired draws (seed 20261213). The pointwise percentile intervals describe variation within this sample, conditional on the candidate frame and fitted models. As a separate check, we resampled all strips represented in each panel, preserving the block weights. We used the observed rather than the population number of strips in this check.

| Detector | Matched minus raw | Matched minus global | Matched minus cross, strip draws |
| --- | ---: | ---: | ---: |
| INP-Former | +8.9 [3.6, 16.6] | +4.3 [-0.0, 9.9] | +3.9 [-0.0, 8.6] |
| PatchCore | +22.6 [9.2, 35.4] | +17.4 [5.5, 29.6] | +20.3 [6.1, 33.7] |
| EfficientAD-S | +6.2 [1.1, 14.5] | +5.5 [0.6, 13.1] | +4.7 [0.5, 9.3] |
| Dinomaly | +7.7 [-1.5, 17.1] | +4.9 [-0.5, 12.1] | +5.6 [-0.2, 13.6] |

**Unweighted comparisons.** The last three columns give precision at R, where R is the observed number of clear sites on that panel. We split the remaining slots uniformly among tied candidates at the cutoff. For PatchCore the 25 slots contained 8, 10 and 10 clear sites with raw scores, 9, 9 and 8 with cross-column references and 14, 13 and 15 with matched references. The 25 sites set the list length for this descriptive comparison only.

| Detector | Raw AP | Global AP | Cross AP | Matched AP | Raw at R | Cross at R | Matched at R |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 31.8 | 35.6 | 35.7 | 40.9 | 36.9 | 42.9 | 46.4 |
| PatchCore | 41.4 | 46.6 | 45.0 | 58.8 | 37.3 | 34.7 | 56.0 |
| EfficientAD-S | 29.3 | 31.2 | 30.1 | 34.2 | 29.8 | 27.4 | 31.0 |
| Dinomaly | 37.9 | 38.6 | 37.6 | 42.2 | 38.5 | 37.2 | 39.7 |

**Sensitivity.** Each pair reports weighted AP for cross-column / matched subtraction. The first two columns change the scoring radius. Broad includes faint contact. No metal omits bare-metal-only sites. The final column uses the same 345 candidates for all four detectors, with no restriction on the nominating method.

| Detector | 4 px | 12 px | Broad | No metal | All 345 |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 28.8 / 33.0 | 26.8 / 30.7 | 48.2 / 55.7 | 27.6 / 31.5 | 19.9 / 22.8 |
| PatchCore | 34.0 / 51.4 | 28.9 / 50.9 | 50.0 / 72.5 | 30.7 / 50.9 | 26.8 / 43.3 |
| EfficientAD-S | 19.9 / 24.0 | 19.0 / 23.8 | 51.9 / 60.2 | 19.9 / 24.6 | 14.1 / 17.8 |
| Dinomaly | 30.4 / 34.9 | 27.3 / 33.0 | 63.1 / 64.9 | 28.0 / 33.5 | 24.6 / 29.3 |

**Agreement among nominating methods.** An alternative is to rank by the number of methods that nominated a site. Eligible counts include only the methods allowed to qualify the candidate for this detector. All counts include all 16 methods, including those using the evaluated detector or a column reference. We count each method once per center. On the 345-site panel the full vote had weighted AP of 23.8%.

| Detector | Eligible vote AP | All-method vote AP | Matched AP |
| --- | ---: | ---: | ---: |
| INP-Former | 16.8 | 28.5 | 31.4 |
| PatchCore | 26.3 | 28.8 | 50.9 |
| EfficientAD-S | 15.1 | 28.4 | 24.5 |
| Dinomaly | 11.5 | 32.8 | 33.5 |

The full vote ranked clear sites ahead of the matched EfficientAD-S scores. This comparison concerns the review order within the graded candidate panels. It gives no grade to newly selected locations outside them.

**Changes within the first R positions.** Entries show fits 1 / 2 / 3. We compared raw and matched lists on the same graded panel at its own R. The number leaving equals the number entering. The normal category excludes faint contact and marks confined to bare metal. No tie crossed the cutoff.

| Detector | Slots replaced | Clear out | Clear in | Normal out | Normal in |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 7 / 5 / 9 | 0 / 0 / 0 | 3 / 1 / 4 | 5 / 4 / 6 | 1 / 0 / 2 |
| PatchCore | 10 / 7 / 8 | 0 / 0 / 0 | 6 / 3 / 5 | 9 / 7 / 7 | 1 / 0 / 1 |
| EfficientAD-S | 2 / 2 / 3 | 0 / 1 / 1 | 1 / 0 / 2 | 2 / 1 / 1 | 1 / 2 / 1 |
| Dinomaly | 5 / 6 / 5 | 1 / 1 / 1 | 1 / 2 / 1 | 3 / 3 / 3 | 2 / 2 / 2 |

### S4h. Holding the candidates fixed across detectors

**Common panel.** We intersected the four eligibility sets from S4g before ranking. This left 93 boundary nominations from 57 blocks, including 23 sites with clear contact. The comparison fixes the locations and grades across all detectors. It favors sites nominated by several methods. We used the 8-pixel scoring radius, three fits, inverse block weights and 10,000 paired within-stratum block draws from S4g. We kept all 124 sampled blocks in the resampling frame, including blocks with no eligible sites.

| Detector | Cross AP (%) | Matched AP (%) | Matched minus cross (pp) [95% CI] |
| --- | ---: | ---: | ---: |
| INP-Former | 40.2 | 42.6 | +2.4 [-2.9, 8.2] |
| PatchCore | 34.8 | 50.1 | +15.3 [4.5, 28.8] |
| EfficientAD-S | 25.3 | 29.5 | +4.2 [0.5, 9.6] |
| Dinomaly | 33.5 | 38.1 | +4.6 [-2.3, 11.6] |

**Substitution of existing grades.** Of the 345 nominations on the 1,000-block sample, the readers both graded 24. Substituting the second reader's calls at just those locations changed three binary calls and increased the number of clear sites from 31 to 34. We kept the original detector-specific panels of Table V(a) for this check. Each row compares the change in weighted AP from cross-column to matched references before and after substitution. These are not independent panels or a second reading of every location.

| Detector | Panel size | Sites read by both | Original gain (pp) | Gain after substitution (pp) |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 185 | 15 | +3.9 | +4.3 |
| PatchCore | 215 | 13 | +20.3 | +23.9 |
| EfficientAD-S | 194 | 13 | +4.7 | +4.9 |
| Dinomaly | 208 | 13 | +5.6 | +7.5 |

**Extent of the reading.** In the first PatchCore fit, we compared the first 243 marks before and after same-column subtraction. For each list we excluded a mark if any mark in the other list lay within 8 pixels on that block. Of the 119 marks found only after subtraction, 27 had a previously graded boundary center within this distance. Of the 119 found only before subtraction, 23 did. A mark outside the previously graded area has unknown status. The counts in Table V(b) describe the recovery of known sites.

**Reproducing the intervals.** For Table V(a) and the common panel above, we provide frequencies of the 10,000 paired changes in weighted AP for each detector. Rounding the changes to 0.001 percentage points preserves the reported 2.5th and 97.5th percentiles to one decimal place. The released code implements the stratified resampling for users with their own candidate data.

<a id="s5-operating-points"></a>

## Section S5. Complete 16-Method Operating Points and Four-Rule Allocation Tables

### S5a. Four-rule review-budget allocation (U, S, B, R, Q) at unified r = 8

**How the lists were built.** The scale comparison uses the original learned map I alongside the two same-column scores D and LF. The pixel score U adds the calibrated learned score T_1(I) to D. The training-free version uses D alone. Write F = T_1(LF) for the feature score. S ranks U + F, B ranks U/2 + F, and R ranks T_1(U) + F. The two tails in U give the pixel scale more weight in S. B halves that weight and R recalibrates the sum. For Q, we rank U and the underlying feature distance separately. The distance breaks ties beyond the largest calibration value.

For each queue j of positive weight w, its fixed cutoff is the calibration peak at zero-based index floor(w × density × calibration area in MP). Only peaks strictly above that cutoff are eligible. At each merge step we choose the available queue with the smallest (a+1)/w, where a counts its accepted marks. Ties favor the first queue. By default each queue receives half the weight. We discard candidates within 8 px of an accepted mark on the same block. At a fixed workload we omit the cutoffs and continue until the required count. Single-score lists use the same rule with weight one.

**Allocation trade-off.** At 243 marks, Q found 26 of 31 clear boundary sites in each fit for both hybrid families. For INP-Former, mean recovery over 121–486 marks increased by 11.8 pp [1.1, 25.5] relative to S. For Dinomaly the corresponding change was 2.8 pp [−6.7, 14.1]. At 624 marks on Wall-113 the split reduced mean hits from 80.0 to 68.0 for INP-Former and from 79.7 to 66.0 for Dinomaly. The lowest-score stratum supplied two clear boundary sites among the graded cases. Inverse selection weights reversed the Dinomaly Q-minus-S difference at 243 marks from +6.5 to −6.4 pp. The comparison concerns the graded sample.

All learned families average three replicated fits (Triplets 1–3) across the same verified sites; P1 uses the archived first fit only. Mean recall averages all 366 integer review budgets K = 121–486 (8–32 marks/MP) by Eq. (3). Matched Wall-113 combines 36, 52, and 50 marks in the three strip-holdout folds with 486 fresh marks (K = 624). Matched P1 admits 82 marks separately per transplant condition; matched Q1 uses 344 marks/pass on the 707 exploratory pairs.

| Configuration | Fresh-31 (121/243/486) | Mean % (Cl/Br/W28) | Wall-113 fix (marks) | Wall-113 K=624 | P1 fix H/S (net) | P1 K=82 H/S (net) | Q1 fix / K=344 ΔR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| D | 8 / 11 / 13 | 38.0 / 30.2 / 51.4 | 83 (666) | 71 | 60 / 15 (45) | 59 / 19 (40) | 44.2 / 42.4 |
| LF | 13 / 15 / 21 | 57.3 / 46.2 / 31.3 | 60 (751) | 26 | 10 / 13 (−3) | 10 / 10 (0) | 64.9 / 62.8 |
| D ‖ LF | 17 / 21 / 25 | 70.0 / 55.8 / 55.4 | 80 (692) | 58 | 40 / 12 (28) | 38 / 19 (19) | 62.0 / 64.5 |
| INP U (D+INP) | 15.0 / 15.7 / 16.0 | 50.3 / 39.6 / 59.2 | 96.7 (739) | 86.0 | 73 / 18 (55) | 54 / 18 (36) | 54.8 / 52.5 |
| INP S (U+LF) | 17.3 / 21.3 / 25.3 | 72.0 / 54.8 / 59.1 | 96.0 (776) | 80.0 | 71 / 26 (45) | 45 / 22 (23) | 66.7 / 62.4 |
| INP B (U/2+LF) | 17.7 / 24.0 / 29.0 | 82.4 / 63.5 / 58.9 | 95.0 (784) | 71.0 | 42 / 23 (19) | 32 / 21 (11) | 61.6 / 62.4 |
| INP R (T_1(U)+LF) | 16.7 / 23.3 / 26.3 | 77.3 / 58.4 / 59.0 | 96.3 (778) | 72.0 | 54 / 24 (30) | 33 / 22 (11) | 61.6 / 59.5 |
| INP Q (U ‖ LF) | 22.0 / 26.0 / 28.0 | 83.8 / 62.1 / 58.5 | 94.0 (741) | 68.0 | 52 / 16 (36) | 30 / 16 (14) | 64.0 / 60.9 |
| Di U (D+Di) | 14.0 / 19.3 / 21.0 | 62.1 / 49.6 / 69.8 | 101.0 (725) | 86.7 | 92 / 20 (72) | 59 / 20 (39) | 68.1 / 66.1 |
| Di S (U+LF) | 18.0 / 24.0 / 28.0 | 78.6 / 61.7 / 66.9 | 98.3 (769) | 79.7 | 71 / 24 (47) | 47 / 22 (25) | 73.9 / 69.4 |
| Di B (U/2+LF) | 16.0 / 24.7 / 30.0 | 81.6 / 64.7 / 59.9 | 94.7 (779) | 68.3 | 45 / 25 (20) | 36 / 23 (13) | 77.0 / 72.2 |
| Di R (T_1(U)+LF) | 15.0 / 24.0 / 29.0 | 79.1 / 63.8 / 58.9 | 96.3 (781) | 63.3 | 44 / 24 (20) | 34 / 21 (13) | 74.8 / 71.1 |
| Di Q (U ‖ LF) | 18.0 / 26.0 / 28.0 | 81.4 / 62.4 / 64.1 | 96.0 (711) | 66.0 | 65 / 16 (49) | 31 / 17 (14) | 69.5 / 63.6 |

**Paired rule contrasts (pp, 95% cluster-bootstrap CI).** Outcomes are averaged over the three fits within each site before resampling (20,000 draws grouped by block for Fresh and cohort+block for Wall-113; 20,000 draws by 79 source blocks for P1; 5,000 draws by 280 rotation groups for Q1).

| Contrast | Fresh K=243 | Fresh mean | Broad mean | Wall-113 fix | Wall-113 K=624 | P1 K=82 net | Q1 K=344 ΔR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| INP Q − S | +15.1 [2.5, 31.3] | +11.8 [1.1, 25.5] | +7.3 [0.6, 14.4] | −1.8 [−5.1, 1.4] | −10.6 [−16.5, −5.2] | −5.3 [−11.5, 0.6] | −1.6 [−7.9, 6.7] |
| INP Q − B | +6.5 [−1.1, 17.3] | +1.4 [−6.0, 8.6] | −1.4 [−5.7, 2.7] | −0.9 [−4.1, 2.0] | −2.7 [−7.2, 1.4] | +1.8 [−5.3, 9.0] | −1.6 [−6.6, 3.5] |
| INP Q − R | +8.6 [−2.1, 22.7] | +6.5 [−3.1, 18.2] | +3.7 [−2.1, 9.9] | −2.1 [−5.5, 0.9] | −3.5 [−8.6, 0.9] | +1.8 [−5.7, 9.5] | +1.4 [−4.2, 6.8] |
| INP B − S | +8.6 [0.0, 20.7] | +10.4 [3.4, 19.6] | +8.7 [4.3, 13.6] | −0.9 [−3.7, 2.1] | −8.0 [−12.8, −3.6] | −7.1 [−12.8, −1.7] | +0.0 [−5.7, 6.9] |
| INP Q − U | +33.3 [18.9, 50.0] | +33.4 [18.8, 49.5] | +22.5 [13.4, 31.8] | −2.4 [−5.8, 0.9] | −15.9 [−23.5, −8.8] | −12.9 [−20.3, −5.9] | +8.3 [−0.9, 20.9] |
| INP B − U | +26.9 [14.0, 41.4] | +32.1 [19.1, 46.1] | +23.9 [16.1, 31.8] | −1.5 [−5.3, 2.4] | −13.3 [−21.0, −5.9] | −14.7 [−25.0, −5.1] | +9.9 [0.5, 22.5] |
| Di Q − S | +6.5 [−8.6, 22.6] | +2.8 [−6.7, 14.1] | +0.7 [−3.8, 5.4] | −2.1 [−6.5, 2.1] | −12.1 [−18.9, −5.7] | −6.5 [−13.3, 0.0] | −5.8 [−11.3, 0.5] |
| Di Q − B | +4.3 [−6.9, 14.4] | −0.3 [−7.8, 5.8] | −2.4 [−6.2, 1.1] | +1.2 [−3.4, 6.0] | −2.1 [−8.5, 4.2] | +0.6 [−8.3, 9.8] | −8.6 [−14.3, −3.7] |
| Di Q − R | +6.5 [−6.7, 18.4] | +2.2 [−6.6, 10.4] | −1.5 [−5.6, 2.3] | −0.3 [−5.5, 4.8] | +2.4 [−4.2, 9.0] | +0.6 [−8.2, 9.6] | −7.6 [−14.3, −1.9] |
| Di B − S | +2.2 [−10.1, 16.7] | +3.1 [−3.4, 11.2] | +3.0 [−0.8, 7.3] | −3.2 [−6.7, −0.6] | −10.0 [−15.9, −4.9] | −7.1 [−13.5, −0.6] | +2.8 [−2.9, 9.1] |
| Di Q − U | +21.5 [5.6, 40.2] | +19.3 [4.6, 37.8] | +12.8 [5.6, 20.4] | −4.4 [−8.9, −0.3] | −18.3 [−26.2, −10.6] | −14.7 [−21.7, −8.3] | −2.5 [−8.7, 6.8] |
| Di B − U | +17.2 [−0.8, 38.1] | +19.5 [5.3, 37.3] | +15.2 [7.2, 23.6] | −5.6 [−11.1, −0.3] | −16.2 [−24.1, −8.8] | −15.3 [−25.0, −6.3] | +6.1 [−1.2, 16.0] |

**Per-fit outcomes (Triplets 1 / 2 / 3) and conditional Pareto fronts.**

| Configuration | Fresh K=243 (1/2/3) | Fresh mean % (1/2/3) | Fresh K=486 (1/2/3) | Wall-113 fix (1/2/3) | Wall-113 K=624 (1/2/3) | Q1 K=344 ΔR (1/2/3) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| INP U (D+INP) | 16 / 16 / 15 | 50.7 / 50.7 / 49.5 | 16 / 16 / 16 | 97 / 97 / 96 | 86 / 86 / 86 | 48.8 / 57.0 / 51.7 |
| INP S (U+LF) | 21 / 21 / 22 | 71.9 / 73.4 / 70.5 | 25 / 25 / 26 | 96 / 97 / 95 | 79 / 78 / 83 | 63.1 / 63.7 / 60.5 |
| INP B (U/2+LF) | 23 / 24 / 25 | 82.4 / 83.3 / 81.5 | 29 / 29 / 29 | 96 / 94 / 95 | 69 / 72 / 72 | 63.7 / 61.9 / 61.6 |
| INP R (T_1(U)+LF) | 23 / 24 / 23 | 76.8 / 78.4 / 76.6 | 26 / 27 / 26 | 97 / 96 / 96 | 70 / 72 / 74 | 61.6 / 58.1 / 58.7 |
| INP Q (U ‖ LF) | 26 / 26 / 26 | 83.4 / 84.0 / 83.8 | 28 / 28 / 28 | 94 / 96 / 92 | 67 / 68 / 69 | 60.8 / 62.5 / 59.3 |
| Di U (D+Di) | 20 / 19 / 19 | 62.0 / 62.2 / 62.2 | 21 / 21 / 21 | 101 / 101 / 101 | 86 / 88 / 86 | 67.2 / 66.6 / 64.5 |
| Di S (U+LF) | 24 / 24 / 24 | 78.3 / 78.9 / 78.5 | 28 / 28 / 28 | 98 / 98 / 99 | 80 / 80 / 79 | 69.5 / 68.6 / 70.1 |
| Di B (U/2+LF) | 24 / 25 / 25 | 81.7 / 82.0 / 81.2 | 30 / 30 / 30 | 95 / 94 / 95 | 69 / 68 / 68 | 71.8 / 72.4 / 72.4 |
| Di R (T_1(U)+LF) | 24 / 24 / 24 | 79.0 / 79.5 / 79.0 | 29 / 29 / 29 | 96 / 96 / 97 | 64 / 63 / 63 | 70.6 / 71.2 / 71.5 |
| Di Q (U ‖ LF) | 26 / 26 / 26 | 81.5 / 81.7 / 81.0 | 28 / 28 / 28 | 96 / 96 / 96 | 66 / 66 / 66 | 63.4 / 63.7 / 63.7 |

*Nondominated fronts maximizing mean Fresh-31 clear hits and mean wall hits at matched fresh budget K (Wall-113 adds 36/52/50 holdout marks).*

| Fresh K | Fresh-28 front (INP) | Fresh-28 front (Di) | Fresh-28 front (all) | Wall-113 front (all) |
| ---: | --- | --- | --- | --- |
| 121 | INP S, INP Q | Di U, Di S | INP Q, Di U, Di S | INP U, INP S, INP Q, Di S |
| 243 | INP U, INP S, INP Q | Di U, Di Q | Di U, Di Q | INP U, INP S, INP Q, Di U, Di S, Di B |
| 365 | INP B, INP R | Di S, Di B, Di Q | Di S, Di B, Di Q | INP B, Di U, Di S, Di B |
| 486 | INP B, INP Q | Di U, Di B, Di Q | Di U, Di B, Di Q | INP S, INP B, Di U, Di S, Di B |

### S5b. Original 16-method comparison and realized workloads (unified r = 8)

Each cell below gives realized marks / clear touching / clear-or-faint touching / wall hits. First sample and strip holdout cover 284 read blocks (denominators 28 / 55 / 85). Fresh sample reports marks on all 1,000 fresh blocks and labels on the 124 read blocks (denominators 31 / 92 / 28), with pooled Wall-113 (holdout Wall-85 + Fresh-28) at 8 / 16 / 32 marks/MP in the final column. Exact 138 places 138 marks (36 + 52 + 50 across holdout folds).

*First sample, full-roll models and cuts (r = 8)*

| Method | 8 marks/MP | 16 marks/MP | 32 marks/MP | Exact 138 |
|---|---:|---:|---:|---:|
| D | 147 / 7 / 10 / 52 | 234 / 11 / 14 / 63 | 366 / 12 / 15 / 69 | 138 / 7 / 10 / 52 |
| LF | 171 / 16 / 23 / 21 | 224 / 18 / 28 / 28 | 332 / 21 / 37 / 49 | 138 / 15 / 20 / 17 |
| INP | 139 / 8 / 10 / 55 | 207 / 11 / 16 / 63 | 308 / 14 / 23 / 68 | 138 / 8 / 10 / 54 |
| P | 163 / 14 / 19 / 20 | 217 / 15 / 25 / 22 | 320 / 18 / 31 / 34 | 138 / 13 / 18 / 13 |
| E | 157 / 9 / 14 / 60 | 217 / 10 / 18 / 64 | 301 / 14 / 23 / 68 | 138 / 9 / 14 / 57 |
| Di | 178 / 16 / 24 / 63 | 248 / 18 / 28 / 70 | 346 / 21 / 35 / 74 | 138 / 11 / 16 / 55 |
| INP+E | 187 / 14 / 23 / 73 | 249 / 16 / 26 / 77 | 340 / 17 / 30 / 78 | 138 / 12 / 18 / 65 |
| P+Di | 190 / 17 / 23 / 45 | 255 / 20 / 28 / 56 | 345 / 21 / 33 / 68 | 138 / 15 / 19 / 34 |
| E+Di | 176 / 14 / 20 / 69 | 250 / 16 / 27 / 75 | 364 / 20 / 37 / 78 | 138 / 11 / 15 / 59 |
| D+INP | 186 / 15 / 20 / 74 | 252 / 15 / 23 / 79 | 353 / 17 / 26 / 81 | 138 / 13 / 17 / 70 |
| D+Di | 168 / 15 / 20 / 71 | 242 / 18 / 26 / 77 | 353 / 20 / 31 / 80 | 138 / 14 / 18 / 65 |
| D+INP+LF | 194 / 15 / 22 / 71 | 261 / 19 / 27 / 77 | 402 / 22 / 32 / 80 | 138 / 14 / 17 / 66 |
| INP+E ‖ P+Di | 192 / 16 / 22 / 65 | 265 / 20 / 31 / 73 | 365 / 22 / 35 / 77 | 138 / 12 / 16 / 52 |
| D ‖ LF | 212 / 18 / 25 / 52 | 279 / 19 / 28 / 56 | 399 / 22 / 33 / 67 | 138 / 14 / 18 / 40 |
| D+INP ‖ LF | 233 / 21 / 29 / 71 | 299 / 22 / 33 / 74 | 400 / 23 / 37 / 79 | 138 / 15 / 20 / 51 |
| D+Di ‖ LF | 214 / 19 / 26 / 62 | 272 / 22 / 32 / 71 | 371 / 26 / 38 / 77 | 138 / 14 / 20 / 45 |

*Strip holdout, fold-specific models and cuts (r = 8)*

| Method | 8 marks/MP | 16 marks/MP | 32 marks/MP | Exact 138 |
|---|---:|---:|---:|---:|
| D | 168 / 9 / 12 / 50 | 250 / 11 / 14 / 61 | 382 / 13 / 16 / 68 | 138 / 8 / 11 / 54 |
| LF | 174 / 16 / 23 / 21 | 222 / 19 / 29 / 28 | 331 / 21 / 35 / 49 | 138 / 14 / 18 / 15 |
| INP | 142 / 11 / 15 / 56 | 186 / 13 / 20 / 60 | 286 / 13 / 24 / 67 | 138 / 11 / 14 / 54 |
| P | 165 / 14 / 20 / 20 | 222 / 15 / 24 / 23 | 339 / 17 / 28 / 32 | 138 / 13 / 18 / 17 |
| E | 156 / 11 / 16 / 57 | 232 / 13 / 21 / 67 | 337 / 14 / 24 / 69 | 138 / 11 / 16 / 56 |
| Di | 176 / 14 / 21 / 60 | 251 / 19 / 29 / 67 | 365 / 23 / 35 / 73 | 138 / 12 / 19 / 51 |
| INP+E | 172 / 14 / 21 / 70 | 244 / 17 / 26 / 75 | 377 / 18 / 32 / 77 | 138 / 13 / 20 / 64 |
| P+Di | 192 / 16 / 22 / 45 | 250 / 19 / 28 / 52 | 365 / 20 / 32 / 63 | 138 / 12 / 16 / 32 |
| E+Di | 176 / 15 / 22 / 69 | 250 / 16 / 27 / 72 | 399 / 20 / 36 / 76 | 138 / 12 / 17 / 59 |
| D+INP | 160 / 15 / 19 / 71 | 238 / 15 / 22 / 77 | 378 / 17 / 31 / 80 | 138 / 15 / 18 / 67 |
| D+Di | 169 / 14 / 19 / 70 | 248 / 17 / 25 / 77 | 394 / 19 / 31 / 80 | 138 / 12 / 16 / 63 |
| D+INP+LF | 192 / 16 / 23 / 70 | 269 / 21 / 29 / 77 | 428 / 23 / 35 / 80 | 138 / 16 / 19 / 61 |
| INP+E ‖ P+Di | 182 / 17 / 23 / 60 | 251 / 20 / 29 / 70 | 347 / 24 / 37 / 75 | 138 / 15 / 19 / 52 |
| D ‖ LF | 234 / 18 / 25 / 50 | 304 / 19 / 28 / 54 | 414 / 22 / 33 / 65 | 138 / 13 / 16 / 40 |
| D+INP ‖ LF | 217 / 21 / 27 / 65 | 280 / 22 / 32 / 71 | 380 / 23 / 36 / 77 | 138 / 17 / 20 / 48 |
| D+Di ‖ LF | 212 / 18 / 25 / 62 | 275 / 22 / 31 / 70 | 374 / 26 / 38 / 77 | 138 / 15 / 20 / 44 |

*Fresh sample (1,000 blocks) and pooled Wall-113 (holdout Wall-85 + Fresh-28), full-roll cuts (r = 8)*

| Method | Fresh 8 marks/MP | Fresh 16 marks/MP | Fresh 32 marks/MP | Wall-113 (8/16/32) |
| --- | ---: | ---: | ---: | ---: |
| D | 50 / 7 / 17 / 8 | 100 / 8 / 22 / 11 | 284 / 12 / 28 / 15 | 58 / 72 / 83 |
| LF | 93 / 11 / 25 / 5 | 187 / 15 / 34 / 6 | 420 / 21 / 51 / 11 | 26 / 34 / 60 |
| INP | 106 / 7 / 14 / 3 | 246 / 11 / 26 / 9 | 444 / 12 / 33 / 10 | 59 / 69 / 77 |
| P | 76 / 10 / 16 / 2 | 166 / 11 / 25 / 4 | 334 / 13 / 33 / 7 | 22 / 27 / 39 |
| E | 122 / 10 / 25 / 12 | 241 / 11 / 29 / 14 | 448 / 13 / 36 / 16 | 69 / 81 / 85 |
| Di | 95 / 12 / 31 / 9 | 216 / 20 / 50 / 15 | 403 / 25 / 62 / 19 | 69 / 82 / 92 |
| INP+E | 99 / 11 / 28 / 12 | 218 / 13 / 31 / 14 | 412 / 15 / 42 / 16 | 82 / 89 / 93 |
| P+Di | 88 / 15 / 27 / 5 | 182 / 16 / 45 / 11 | 395 / 20 / 62 / 13 | 50 / 63 / 76 |
| E+Di | 107 / 13 / 33 / 14 | 212 / 19 / 47 / 18 | 436 / 22 / 61 / 19 | 83 / 90 / 95 |
| D+INP | 108 / 15 / 31 / 13 | 188 / 15 / 33 / 14 | 369 / 16 / 39 / 17 | 84 / 91 / 97 |
| D+Di | 102 / 14 / 30 / 15 | 185 / 18 / 40 / 17 | 336 / 20 / 49 / 21 | 85 / 94 / 101 |
| D+INP+LF | 111 / 17 / 36 / 13 | 186 / 20 / 46 / 15 | 358 / 24 / 52 / 16 | 83 / 92 / 96 |
| INP+E ‖ P+Di | 79 / 16 / 30 / 10 | 166 / 21 / 45 / 12 | 337 / 23 / 58 / 15 | 70 / 82 / 90 |
| D ‖ LF | 77 / 14 / 26 / 8 | 140 / 17 / 39 / 11 | 278 / 21 / 52 / 15 | 58 / 65 / 80 |
| D+INP ‖ LF | 100 / 18 / 35 / 11 | 196 / 24 / 52 / 15 | 360 / 27 / 62 / 17 | 76 / 86 / 94 |
| D+Di ‖ LF | 95 / 15 / 33 / 11 | 186 / 23 / 50 / 16 | 336 / 26 / 61 / 19 | 73 / 86 / 96 |

*Fresh-sample equal-workload K-sweep (r = 8). Each cell gives Clear (/31) / Clear+faint (/92) / Fresh-28 wall (/28).*

| Method | K=243 | K=289 | K=375 | K=400 | K=440 | K=486 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| D | 11 / 27 / 13 | 12 / 28 / 15 | 13 / 29 / 15 | 13 / 30 / 15 | 13 / 30 / 17 | 13 / 30 / 17 |
| LF | 15 / 37 / 8 | 18 / 41 / 9 | 20 / 48 / 10 | 21 / 49 / 10 | 21 / 53 / 11 | 21 / 54 / 11 |
| INP | 11 / 26 / 9 | 11 / 30 / 9 | 12 / 32 / 10 | 12 / 33 / 10 | 12 / 33 / 10 | 12 / 33 / 10 |
| P | 13 / 29 / 4 | 13 / 32 / 6 | 14 / 36 / 7 | 16 / 40 / 7 | 17 / 43 / 7 | 17 / 45 / 7 |
| E | 11 / 29 / 14 | 11 / 30 / 15 | 12 / 34 / 15 | 13 / 35 / 16 | 13 / 36 / 16 | 14 / 38 / 16 |
| Di | 20 / 53 / 15 | 23 / 56 / 16 | 24 / 60 / 18 | 25 / 62 / 19 | 26 / 66 / 19 | 26 / 68 / 19 |
| INP+E | 14 / 37 / 15 | 14 / 37 / 16 | 14 / 41 / 16 | 15 / 42 / 16 | 15 / 42 / 16 | 16 / 44 / 17 |
| P+Di | 18 / 50 / 11 | 19 / 54 / 12 | 20 / 60 / 13 | 20 / 62 / 13 | 22 / 65 / 13 | 23 / 67 / 13 |
| E+Di | 20 / 50 / 18 | 20 / 53 / 19 | 21 / 59 / 19 | 22 / 61 / 19 | 22 / 61 / 19 | 22 / 61 / 21 |
| D+INP | 16 / 37 / 16 | 16 / 37 / 16 | 16 / 39 / 17 | 16 / 39 / 17 | 16 / 41 / 18 | 16 / 43 / 19 |
| D+Di | 20 / 45 / 19 | 20 / 47 / 21 | 20 / 49 / 21 | 20 / 49 / 21 | 20 / 52 / 23 | 21 / 53 / 23 |
| D+INP+LF | 21 / 48 / 16 | 23 / 50 / 16 | 24 / 53 / 16 | 24 / 54 / 17 | 25 / 56 / 17 | 25 / 59 / 18 |
| INP+E ‖ P+Di | 23 / 54 / 14 | 23 / 56 / 14 | 24 / 61 / 15 | 25 / 65 / 15 | 26 / 66 / 17 | 26 / 67 / 17 |
| D ‖ LF | 21 / 50 / 15 | 23 / 52 / 16 | 23 / 56 / 17 | 23 / 57 / 17 | 24 / 58 / 17 | 25 / 60 / 18 |
| D+INP ‖ LF | 26 / 58 / 17 | 27 / 59 / 17 | 27 / 63 / 18 | 27 / 64 / 18 | 27 / 65 / 18 | 28 / 67 / 19 |
| D+Di ‖ LF | 26 / 57 / 18 | 26 / 58 / 18 | 27 / 63 / 19 | 27 / 63 / 19 | 27 / 63 / 21 | 28 / 65 / 22 |

*Archived exact-coordinate (r = 0) dual-queue rows (provenance).*

| Method | Touch-28 @8 | Touch-28 @32 | Wall-85 @8 | Wall-85 @32 | Marks (284) | Exact 138 T | Exact 138 W | Holdout T | Holdout W | Fresh-31 @32 | Fresh marks | Fresh K=243 | Wall-113 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| INP+E ‖ P+Di | 18 | 24 | 66 | 78 | 489 | 11 | 46 | 24 | 75 | 23 | 400 | 23 | 90 |
| D ‖ LF | 19 | 23 | 52 | 67 | 464 | 14 | 38 | 23 | 65 | 21 | 289 | 20 | 80 |
| D+INP ‖ LF | 22 | 24 | 72 | 80 | 481 | 15 | 49 | 24 | 78 | 27 | 375 | 26 | 95 |
| D+Di ‖ LF | 20 | 26 | 62 | 77 | 466 | 13 | 39 | 26 | 77 | 27 | 370 | 25 | 96 |

**Effect of peak suppression on the allocation rules at the same list lengths.** Each cell gives exact-coordinate merging / 8-px suppression. Boundary hits use 243 marks. The mean covers 121–486 marks. Wall hits use 486 marks on the 1,000 blocks, with another 36, 52 and 50 in the three held-out folds for Wall-113. All site matches retain an 8-px tolerance. Learned rows average three fits.

| Rule | Boundary hits | Mean (%) | Fresh-28 hits | Wall-113 hits |
| --- | ---: | ---: | ---: | ---: |
| D | 11.0 / 11.0 | 37.8 / 38.0 | 17.0 / 17.0 | 70.0 / 71.0 |
| LF | 15.0 / 15.0 | 56.9 / 57.3 | 11.0 / 11.0 | 26.0 / 26.0 |
| D ‖ LF | 20.0 / 21.0 | 69.3 / 70.0 | 17.0 / 18.0 | 56.0 / 58.0 |
| INP+E ‖ P+Di | 23.0 / 23.0 | 73.9 / 76.0 | 15.7 / 16.3 | 60.3 / 69.3 |
| INP U | 15.7 / 15.7 | 50.9 / 50.3 | 19.3 / 19.3 | 85.7 / 86.0 |
| INP S | 21.7 / 21.3 | 72.3 / 72.0 | 18.7 / 18.7 | 79.7 / 80.0 |
| INP B | 23.7 / 24.0 | 82.0 / 82.4 | 19.0 / 19.0 | 71.0 / 71.0 |
| INP R | 23.7 / 23.3 | 77.9 / 77.3 | 19.3 / 19.3 | 71.3 / 72.0 |
| INP Q | 26.0 / 26.0 | 83.4 / 83.8 | 18.7 / 19.7 | 65.3 / 68.0 |
| Di U | 19.0 / 19.3 | 62.4 / 62.1 | 23.3 / 23.3 | 84.7 / 86.7 |
| Di S | 23.7 / 24.0 | 78.3 / 78.6 | 21.3 / 21.7 | 78.7 / 79.7 |
| Di B | 24.0 / 24.7 | 81.2 / 81.6 | 20.0 / 20.0 | 66.0 / 68.3 |
| Di R | 24.0 / 24.0 | 78.7 / 79.1 | 20.0 / 20.0 | 61.3 / 63.3 |
| Di Q | 25.0 / 26.0 | 81.5 / 81.4 | 20.0 / 22.3 | 59.0 / 66.0 |

For both families and both merge rules, splitting the quota recovered more boundary marks but fewer Wall-113 spots than the unweighted sum. Exact merging can leave nearby peaks in separate slots.

### S5c. Three-seed replication and paired split-minus-sum / hybrid-minus-ensemble intervals

The three triplets pair PatchCore, EfficientAD-S, INP-Former, and Dinomaly as P11/E647/I631/Di647, P12/E648/I632/Di648, and P13/E649/I633/Di649, all trained with four-block INP-Former hard-mining microbatches. Cells give mean ± sample SD [min, max] across the three triplets (r = 8; Fresh clear and clear+faint at K = 243, Holdout and Wall-113 at 32 marks/MP, Guarded Q1 on 707 pairs with 760 guarded calibration blocks).

| Method | Holdout T /28 | Holdout W /85 | Fresh clear /31 | Fresh cl.+faint /92 | Wall-113 /113 | Guarded Q1 ΔR (pp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| P | 17.67 ± 1.15 [17, 19] | 31.00 ± 1.00 [30, 32] | 14.00 ± 1.00 [13, 15] | 30.00 ± 1.00 [29, 31] | 37.00 ± 1.73 [36, 39] | 49.20 ± 3.00 [45.95, 51.87] |
| E | 13.33 ± 0.58 [13, 14] | 68.33 ± 1.15 [67, 69] | 11.00 ± 0.00 [11, 11] | 29.67 ± 0.58 [29, 30] | 84.67 ± 0.58 [84, 85] | 40.70 ± 3.86 [36.39, 43.84] |
| INP | 12.00 ± 1.00 [11, 13] | 61.33 ± 7.37 [53, 67] | 11.67 ± 1.15 [11, 13] | 24.33 ± 2.89 [21, 26] | 71.33 ± 7.37 [63, 77] | 30.71 ± 3.08 [27.51, 33.66] |
| Di | 21.67 ± 1.15 [21, 23] | 72.33 ± 0.58 [72, 73] | 21.00 ± 1.00 [20, 22] | 53.67 ± 1.15 [53, 55] | 91.00 ± 1.00 [90, 92] | 52.75 ± 1.60 [51.29, 54.46] |
| D+INP ‖ LF | 23.33 ± 0.58 [23, 24] | 76.67 ± 2.52 [74, 79] | 26.00 ± 0.00 [26, 26] | 56.33 ± 2.08 [54, 58] | 94.00 ± 2.00 [92, 96] | 63.98 ± 0.85 [63.12, 64.82] |
| D+INP+LF | 22.67 ± 0.58 [22, 23] | 79.00 ± 1.73 [77, 80] | 21.33 ± 0.58 [21, 22] | 49.00 ± 1.00 [48, 50] | 96.00 ± 1.00 [95, 97] | 66.67 ± 0.86 [65.81, 67.53] |
| D+Di ‖ LF | 25.33 ± 0.58 [25, 26] | 77.33 ± 0.58 [77, 78] | 26.00 ± 0.00 [26, 26] | 57.00 ± 0.00 [57, 57] | 96.00 ± 0.00 [96, 96] | 69.50 ± 0.64 [68.77, 69.90] |
| D+Di+LF | 23.33 ± 0.58 [23, 24] | 77.33 ± 0.58 [77, 78] | 24.00 ± 0.00 [24, 24] | 53.33 ± 0.58 [53, 54] | 98.33 ± 0.58 [98, 99] | 73.89 ± 1.03 [73.29, 75.08] |
| D+INP | 17.33 ± 0.58 [17, 18] | 79.00 ± 1.73 [77, 80] | 15.67 ± 0.58 [15, 16] | 35.33 ± 1.53 [34, 37] | 96.67 ± 0.58 [96, 97] | 54.80 ± 3.34 [52.52, 58.63] |
| D+Di | 19.00 ± 0.00 [19, 19] | 80.00 ± 0.00 [80, 80] | 19.33 ± 0.58 [19, 20] | 44.67 ± 0.58 [44, 45] | 101.00 ± 0.00 [101, 101] | 68.12 ± 0.91 [67.50, 69.17] |
| INP+E | 17.00 ± 1.00 [16, 18] | 75.67 ± 1.15 [75, 77] | 13.67 ± 0.58 [13, 14] | 36.33 ± 1.15 [35, 37] | 92.33 ± 0.58 [92, 93] | 41.81 ± 1.39 [40.79, 43.40] |
| P+Di | 20.33 ± 0.58 [20, 21] | 62.33 ± 0.58 [62, 63] | 17.67 ± 1.53 [16, 19] | 48.00 ± 2.00 [46, 50] | 75.33 ± 0.58 [75, 76] | 57.19 ± 2.40 [54.42, 58.72] |
| E+Di | 19.33 ± 1.15 [18, 20] | 76.00 ± 0.00 [76, 76] | 19.67 ± 0.58 [19, 20] | 50.00 ± 1.00 [49, 51] | 95.67 ± 0.58 [95, 96] | 60.87 ± 0.56 [60.49, 61.51] |
| INP+E ‖ P+Di | 23.00 ± 1.00 [22, 24] | 72.67 ± 2.08 [71, 75] | 23.00 ± 1.00 [22, 24] | 52.33 ± 1.53 [51, 54] | 87.67 ± 2.08 [86, 90] | 59.90 ± 3.58 [56.79, 63.82] |

**Split minus sum within each fitted triplet.** Intervals use 20,000 paired percentile resamples of survey blocks within draw strata, conditioning on the fit and verified sites (Fresh K = 243; Wall-113 at 32 marks/MP).

| Split method | Endpoint | Triplet | Split / sum hits | Split / sum only | Δ pp | Paired 95% CI (pp) |
| --- | --- | --- | --- | --- | --- | --- |
| D+INP ‖ LF | Fresh clear | 1 | 26 / 21 | 5 / 0 | +16.13 | [3.70, 31.03] |
| D+INP ‖ LF | Fresh clear | 2 | 26 / 21 | 6 / 1 | +16.13 | [0.00, 34.21] |
| D+INP ‖ LF | Fresh clear | 3 | 26 / 22 | 5 / 1 | +12.90 | [0.00, 30.30] |
| D+INP ‖ LF | Fresh clear + faint | 1 | 58 / 48 | 13 / 3 | +10.87 | [3.03, 19.10] |
| D+INP ‖ LF | Fresh clear + faint | 2 | 57 / 50 | 13 / 6 | +7.61 | [-1.01, 16.16] |
| D+INP ‖ LF | Fresh clear + faint | 3 | 54 / 49 | 14 / 9 | +5.43 | [-5.15, 16.05] |
| D+INP ‖ LF | Wall-113 | 1 | 94 / 96 | 1 / 3 | -1.77 | [-5.56, 1.59] |
| D+INP ‖ LF | Wall-113 | 2 | 96 / 97 | 2 / 3 | -0.88 | [-4.90, 2.83] |
| D+INP ‖ LF | Wall-113 | 3 | 92 / 95 | 1 / 4 | -2.65 | [-6.72, 0.91] |
| D+Di ‖ LF | Fresh clear | 1 | 26 / 24 | 4 / 2 | +6.45 | [-8.82, 22.73] |
| D+Di ‖ LF | Fresh clear | 2 | 26 / 24 | 4 / 2 | +6.45 | [-8.82, 22.73] |
| D+Di ‖ LF | Fresh clear | 3 | 26 / 24 | 4 / 2 | +6.45 | [-8.82, 22.73] |
| D+Di ‖ LF | Fresh clear + faint | 1 | 57 / 54 | 10 / 7 | +3.26 | [-4.30, 11.11] |
| D+Di ‖ LF | Fresh clear + faint | 2 | 57 / 53 | 10 / 6 | +4.35 | [-3.00, 11.90] |
| D+Di ‖ LF | Fresh clear + faint | 3 | 57 / 53 | 9 / 5 | +4.35 | [-2.17, 11.24] |
| D+Di ‖ LF | Wall-113 | 1 | 96 / 98 | 3 / 5 | -1.77 | [-6.61, 3.06] |
| D+Di ‖ LF | Wall-113 | 2 | 96 / 98 | 2 / 4 | -1.77 | [-6.03, 2.40] |
| D+Di ‖ LF | Wall-113 | 3 | 96 / 99 | 2 / 5 | -2.65 | [-7.21, 1.79] |

**Hybrid minus four-model ensemble (INP+E ‖ P+Di): paired intervals by fit.** Marginal intervals use 20,000 stratified block resamples; the last column applies a four-comparison Bonferroni adjustment.

| Endpoint | Hybrid | Fit | Hits A/B | Only A/B | Difference (pp) | Marginal 95% | Bonferroni (4) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Fresh clear | D+INP ‖ LF | 1 | 26/23 | 3/0 | +9.68 | [0.00, 21.74] | [0.00, 26.09] |
| Fresh clear | D+INP ‖ LF | 2 | 26/22 | 4/0 | +12.90 | [3.13, 23.68] | [0.00, 27.27] |
| Fresh clear | D+INP ‖ LF | 3 | 26/24 | 2/0 | +6.45 | [0.00, 16.13] | [0.00, 20.00] |
| Fresh clear | D+Di ‖ LF | 1 | 26/23 | 4/1 | +9.68 | [-3.85, 22.58] | [-8.00, 26.32] |
| Fresh clear | D+Di ‖ LF | 2 | 26/22 | 5/1 | +12.90 | [-3.70, 27.50] | [-8.33, 31.25] |
| Fresh clear | D+Di ‖ LF | 3 | 26/24 | 3/1 | +6.45 | [-6.25, 17.65] | [-10.34, 20.83] |
| Clear or faint | D+INP ‖ LF | 1 | 58/54 | 12/8 | +4.35 | [-5.32, 13.64] | [-7.97, 16.19] |
| Clear or faint | D+INP ‖ LF | 2 | 57/51 | 13/7 | +6.52 | [-3.13, 15.56] | [-5.75, 17.98] |
| Clear or faint | D+INP ‖ LF | 3 | 54/52 | 9/7 | +2.17 | [-6.33, 10.59] | [-8.79, 12.94] |
| Clear or faint | D+Di ‖ LF | 1 | 57/54 | 14/11 | +3.26 | [-7.00, 13.04] | [-10.00, 15.66] |
| Clear or faint | D+Di ‖ LF | 2 | 57/51 | 15/9 | +6.52 | [-3.61, 16.30] | [-6.67, 18.95] |
| Clear or faint | D+Di ‖ LF | 3 | 57/52 | 12/7 | +5.43 | [-3.85, 14.29] | [-6.38, 16.47] |
| Wall-113 | D+INP ‖ LF | 1 | 94/90 | 8/4 | +3.54 | [-2.50, 9.60] | [-4.03, 11.40] |
| Wall-113 | D+INP ‖ LF | 2 | 96/87 | 10/1 | +7.96 | [2.65, 13.79] | [1.04, 15.45] |
| Wall-113 | D+INP ‖ LF | 3 | 92/86 | 8/2 | +5.31 | [0.00, 10.89] | [-0.99, 12.61] |
| Wall-113 | D+Di ‖ LF | 1 | 96/90 | 11/5 | +5.31 | [-1.54, 12.24] | [-3.06, 14.05] |
| Wall-113 | D+Di ‖ LF | 2 | 96/87 | 13/4 | +7.96 | [0.99, 15.05] | [-0.81, 17.12] |
| Wall-113 | D+Di ‖ LF | 3 | 96/86 | 13/3 | +8.85 | [1.94, 16.33] | [0.00, 18.46] |

*Three-fit conditional means (conditioning on the three fitted triplets; intervals reflect evaluation-block resampling).*

| Endpoint | Paired contrast | Three-fit mean (pp) | Conditional 95% CI |
| --- | --- | ---: | ---: |
| Fresh clear | D+INP ‖ LF − D+INP+LF | +15.05 | [2.15, 31.03] |
| Fresh clear | D+Di ‖ LF − D+Di+LF | +6.45 | [-8.82, 22.73] |
| Clear or faint | D+INP ‖ LF − D+INP+LF | +7.97 | [0.00, 16.45] |
| Clear or faint | D+Di ‖ LF − D+Di+LF | +3.99 | [-2.93, 11.24] |
| Wall-113 | D+INP ‖ LF − D+INP+LF | -1.77 | [-5.06, 1.31] |
| Wall-113 | D+Di ‖ LF − D+Di+LF | -2.06 | [-6.42, 2.19] |
| Wall-113 | D+INP ‖ LF − INP+E ‖ P+Di | +5.60 | [0.88, 10.59] |
| Wall-113 | D+Di ‖ LF − INP+E ‖ P+Di | +7.37 | [1.41, 13.71] |
| Fresh clear | D+INP ‖ LF − INP+E ‖ P+Di | +9.68 | [1.90, 19.23] |
| Fresh clear | D+Di ‖ LF − INP+E ‖ P+Di | +9.68 | [-3.70, 21.43] |
| Clear or faint | D+INP ‖ LF − INP+E ‖ P+Di | +4.35 | [-4.47, 12.88] |
| Clear or faint | D+Di ‖ LF − INP+E ‖ P+Di | +5.07 | [-4.49, 14.13] |

### S5d. Q2 sensor-column mark balance across all configurations (r = 8)

Q2 divides marks per unit area in the sharpest fifth by marks per unit area in the softest fifth. It uses the median edge-gradient energy of each track to form sensor-column quintiles (153 groups each; lateral edge spread 1.15 vs 1.30 px) at the fixed 32 marks/MP cut on 1,000 random blocks (196 sharp, 186 soft) and 3,257 pooled unique block keys (641 sharp, 648 soft). Intervals use 2,000 independent block draws within each quintile. Q2 is a field workload check and cannot separate optical sensitivity from track-to-track surface differences.

| Method | Random marks (/MP) | Rand. sharp/soft | Random ρ_sharp [95% CI] | Pooled marks (/MP) | Pool sharp/soft | Pooled ρ_sharp [95% CI] |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| D | 284 (18.7) | 112 / 46 | 2.31 [0.60, 6.08] | 1376 (27.8) | 370 / 227 | 1.65 [0.68, 3.60] |
| LF | 420 (27.6) | 82 / 75 | 1.04 [0.75, 1.44] | 1594 (32.2) | 335 / 292 | 1.16 [0.96, 1.40] |
| INP | 444 (29.2) | 120 / 50 | 2.28 [1.58, 3.25] | 1670 (33.7) | 459 / 242 | 1.92 [1.52, 2.44] |
| P | 334 (22.0) | 73 / 57 | 1.22 [0.70, 2.02] | 1401 (28.3) | 329 / 227 | 1.47 [0.97, 2.15] |
| E | 448 (29.4) | 132 / 77 | 1.63 [1.08, 2.51] | 1741 (35.1) | 490 / 319 | 1.55 [1.25, 1.93] |
| Di | 403 (26.5) | 107 / 60 | 1.69 [1.14, 2.54] | 1592 (32.1) | 447 / 238 | 1.90 [1.47, 2.47] |
| INP+E | 412 (27.1) | 140 / 55 | 2.42 [1.63, 3.67] | 1649 (33.3) | 524 / 225 | 2.35 [1.84, 3.01] |
| P+Di | 395 (26.0) | 105 / 61 | 1.63 [1.05, 2.56] | 1559 (31.5) | 412 / 253 | 1.65 [1.22, 2.21] |
| E+Di | 436 (28.7) | 137 / 60 | 2.17 [1.50, 3.17] | 1690 (34.1) | 514 / 245 | 2.12 [1.67, 2.70] |
| D+INP (INP U) | 369 (24.3) | 104 / 56 | 1.76 [1.21, 2.59] | 1615 (32.6) | 490 / 224 | 2.21 [1.54, 3.29] |
| D+Di (Di U) | 336 (22.1) | 87 / 65 | 1.27 [0.87, 1.88] | 1569 (31.7) | 447 / 269 | 1.68 [1.06, 2.73] |
| D+INP+LF (INP S) | 358 (23.5) | 94 / 66 | 1.35 [0.89, 2.13] | 1615 (32.6) | 440 / 263 | 1.69 [1.19, 2.45] |
| INP B (U/2+LF) | 372 (24.5) | 85 / 67 | 1.20 [0.81, 1.83] | 1604 (32.4) | 395 / 279 | 1.43 [1.09, 1.88] |
| INP R (T_1(U)+LF) | 374 (24.6) | 94 / 60 | 1.49 [0.98, 2.35] | 1614 (32.6) | 414 / 273 | 1.53 [1.12, 2.10] |
| D+INP ‖ LF (INP Q) | 360 (23.7) | 85 / 67 | 1.20 [0.86, 1.71] | 1561 (31.5) | 404 / 266 | 1.54 [1.21, 1.98] |
| D+Di+LF (Di S) | 370 (24.3) | 87 / 69 | 1.20 [0.82, 1.78] | 1637 (33.0) | 428 / 282 | 1.53 [1.08, 2.25] |
| Di B (U/2+LF) | 385 (25.3) | 87 / 69 | 1.20 [0.83, 1.74] | 1598 (32.2) | 384 / 282 | 1.38 [1.07, 1.77] |
| Di R (T_1(U)+LF) | 380 (25.0) | 89 / 66 | 1.28 [0.88, 1.90] | 1583 (31.9) | 388 / 280 | 1.40 [1.08, 1.80] |
| D+Di ‖ LF (Di Q) | 336 (22.1) | 74 / 69 | 1.02 [0.72, 1.44] | 1502 (30.3) | 384 / 271 | 1.43 [1.04, 2.04] |
| D ‖ LF | 278 (18.3) | 61 / 58 | 1.00 [0.66, 1.48] | 1474 (29.7) | 373 / 249 | 1.51 [0.84, 2.74] |
| INP+E ‖ P+Di | 337 (22.2) | 93 / 54 | 1.63 [1.10, 2.46] | 1402 (28.3) | 402 / 220 | 1.85 [1.45, 2.37] |
| AnomalyDINO-S | 349 (22.9) | 93 / 59 | 1.50 [0.50, 4.25] | 1593 (32.1) | 297 / 227 | 1.32 [0.75, 2.28] |
| MuSc (random) | 398 (26.2) | 85 / 25 | 3.23 [0.98, 13.82] | 1501 (30.3) | 325 / 69 | 4.76 [1.77, 13.01] |
| MuSc (same-column) | 348 (22.9) | 105 / 51 | 1.95 [0.99, 3.93] | 1824 (36.8) | 482 / 280 | 1.74 [1.11, 2.65] |

<a id="s6-implementation-timing"></a>

## Section S6. Implementation Schedules, RTX 5060 Staging, and Streaming Ring Buffer

### S6a. Training schedules and L40S numerical stability

Each learned baseline received 512 unverified normal training blocks and 64 validation blocks. Reference schedules follow the published single-category configurations on public benchmarks.

| Method | Published or reference schedule | Production-roll schedule |
|---|---|---|
| PatchCore | WRN-50 layers 2/3, 256 resize, 224 crop, 1,024-D embedding, greedy 10% coreset, one neighbor | Threefold 1,032 by 240 input, 256-D fixed projection, 50,000 sampled features, one neighbor; no gradient updates |
| EfficientAD-S | 70,000 updates, batch one, 256-square inputs, ImageNet penalty | Eight overlapping tiles per block, resized to 256 square, batch four, 4,096 updates, final head, roll-only loss |
| INP-Former | Six prototypes, resize 448 and crop 392, 200 epochs, batch 16 | Same backbone and prototype decoder, 1,806 by 420 whole block, four-block batches, at most 1,024 updates |
| Dinomaly | Single-product runner, resize 448 and crop 392, batch 16, 5,000 updates | Eight tiles resized to 392 square, batch four, 4,096 updates, final head; rejected updates replayed in FP32 |

**L40S fitting stability and FP32 replay.** During three-seed replication on L40S, BF16 Dinomaly encountered nonfinite gradients on four of eight new fits (first at update 1,406 for seed 648). The safeguarded decoder replayed each rejected update in FP32 with identical inputs and saved dropout state (StableAdamW, cosine hard-mining loss, 4,096 updates). The seed-647 L40S same-seed control required zero retries and matched the archived H100 head at median within-block map correlation 0.9917 (min 0.9832, median MAE 0.000618 across 1,268 blocks). On batch-parity execution checks (50-block pilot, acceptance threshold max abs error < 1e−5 vs batch 1), EfficientAD-S, INP-Former, and PatchCore ran at batch 1 and Dinomaly at batch 8 (max error 0).

| Model | Seeds | Scope | Fit (s) | Inference s (blocks) | Peak fit / infer GiB | FP32 retries |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| EfficientAD-S | 648, 649 | Holdout A/B/C (6 fits) | 136.7–141.2 | 12.0–12.5 (765–790) | 1.04 / 0.90 | 0 (all 6 fits) |
| INP-Former | 632, 633 | Global (2 fits) | 136.9–138.7 | 75.8–78.7 (4,257) | 25.22 / 4.10 | 0 (all 2 fits) |
| INP-Former | 632, 633 | Holdout A/B/C (6 fits) | 129.2–140.8 | 15.3–15.8 (765–790) | 25.22 / 4.10 | 0 (all 6 fits) |
| Dinomaly | 647, 648, 649 | Global (3 fits) | 203.0–211.8 | 204.2–206.5 (4,257) | 33.91–34.53 / 3.07–3.08 | 0 / 46 / 0 |
| Dinomaly | 648, 649 | Holdout A/B/C (6 fits) | 206.3–216.0 | 36.4–38.5 (765–790) | 33.91–34.53 / 3.07–3.08 | 648: 0/82/247; 649: 3/0/0 |

### S6b. Synchronized RTX 5060 and resident L40S timing with staging controls

**Individual detector timing for Table IV.** Each model scored 20,238 registered inputs in its original inference run on one L40S (PyTorch 2.7.1, CUDA 12.6). The interval starts after model setup and ends after writing the final masked batch to a memory-mapped array, before the explicit disk flush. Times include transfer of the output to host memory. The final column extrapolates at the observed rates to 179,927 target maps plus 7,588 additional reference maps scored once each. It excludes acquisition, localization, registration, reference subtraction and peak selection. The separate pipeline measurements below use batch one.

| Model | Batch | Total (s) | Mean ms/map | Map generation per turn (h, est.) |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 8 | 354.83 | 17.53 | 0.91 |
| PatchCore | 4 | 146.36 | 7.23 | 0.38 |
| EfficientAD-S | 2 | 305.66 | 15.10 | 0.79 |
| Dinomaly | 2 | 972.51 | 48.05 | 2.50 |

**RTX 5060 (8 GB, batch 1, unified r = 8).** Median of three synchronized runs on the same 20 prelocalized strip rows through a globally sorted, pooled r = 8 mark list. Resident rows keep warm models and exclude initial model load; staged rows load, run, and unload each model in turn (including rebuilding the deterministic PatchCore memory bank) over the 20-block batch. Roll hours extrapolate the median to 179,927 blocks (excluding decoding, block-center discovery of ~20.3 ms/block amortized from a 55-s / 2,709-block strip log, and offline calibration; adding decode and discovery adds ~1.0 h). In archived timing boundaries, GPU-accelerated D on 64 registered blocks took 0.898 ms/block for all three empirical-tail transforms, whereas the 26.83 ms/block map stage below uses CPU residual, filtering, and tail operations.

| Method | Boundary | Median ms/block | Range (3 runs) | Score maps | Registration | Load/unload | Marks (runs 1-3) | Roll (h) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D | resident | 34.03 | [34.03, 35.31] | 26.83 | 7.00 | — | 9, 9, 9 | 1.7 |
| LF | resident | 57.50 | [57.28, 57.56] | 50.12 | 7.16 | — | 14, 14, 14 | 2.9 |
| D ‖ LF | resident | 81.67 | [81.58, 82.84] | 74.49 | 6.93 | — | 13, 13, 13 | 4.1 |
| INP | resident | 81.57 | [81.44, 81.86] | 80.21 | 1.16 | — | 22, 22, 22 | 4.1 |
| D+INP ‖ LF | resident | 159.08 | [159.08, 159.32] | 151.83 | 7.02 | — | 14, 14, 14 | 8.0 |
| P | resident | 24.09 | [23.58, 24.36] | 22.75 | 1.14 | — | 14, 14, 14 | 1.2 |
| E | resident | 87.10 | [86.46, 87.28] | 85.71 | 1.18 | — | 9, 9, 9 | 4.4 |
| Di | resident | 180.26 | [179.95, 180.36] | 178.93 | 1.15 | — | 13, 13, 13 | 9.0 |
| P+Di | resident | 202.44 | [202.24, 202.71] | 201.13 | 1.15 | — | 17, 17, 17 | 10.1 |
| E+Di | resident | 265.65 | [265.09, 265.73] | 264.30 | 1.17 | — | 19, 19, 19 | 13.3 |
| D+Di ‖ LF | resident | 256.38 | [255.91, 256.80] | 249.20 | 6.96 | — | 12, 12, 12 | 12.8 |
| INP+E | staged | 236.95 | [235.94, 238.71] | 181.11 | 1.02 | 54.48 | 15, 15, 15 | 11.8 |
| INP+E ‖ P+Di | staged | 663.04 | [661.24, 663.28] | 382.85 | 1.04 | 278.67 | 15, 15, 15 | 33.1 |

**Resident L40S (48 GB) and within-device staging control.** All four models and the LF encoder stayed resident on one L40S (peak tensor allocation 2.171 GiB, 2.707 GiB reserved; device-wide 20-ms NVML polling peaked at 3.781 GiB from a 0.555 GiB baseline). The final column adds estimated full-roll localization and, for the tiers, column MAD preparation. In a separate within-device L40S control holding weights, inputs, cuts, and outputs fixed, INP+E ‖ P+Di took 214.84 ms/block resident vs 498.02 ms/block staged (285.12 ms/block spent loading, unloading, and rebuilding the PatchCore bank; wall-clock difference 283.18 ms/block), producing the exact same 15 marks in every run.

| Method | Maps (ms/block) | Full (ms/block) | Marks /20 | Online (h) | With preparation (h) |
|---|---:|---:|---:|---:|---:|
| D ‖ LF | 65.24 | 77.13 | 13 | 3.855 | 4.446 |
| D+INP ‖ LF | 90.85 | 102.73 | 14 | 5.134 | 5.725 |
| D+Di ‖ LF | 166.64 | 178.51 | 12 | 8.922 | 9.513 |
| INP+E ‖ P+Di | 192.07 | 194.28 | 15 | 9.710 | 10.282 |

**Cached vs naive repeat-differenced queues.** Naive scoring recomputes the query and all six donor maps; cached scoring reuses previously computed neighbor maps and produces identical marks (10 and 9 marks on the two 20-query series). On RTX 5060 (registered inputs to final merge, 3 warm trials), diff(E+Di) ‖ LF took 1,933.42 ms/block naive (96.63 h/roll) vs 322.30 ms/block cached (16.11 h/roll), and diff(P+Di) ‖ LF took 1,472.21 ms/block naive (73.58 h/roll) vs 258.85 ms/block cached (12.94 h/roll).

| Device and scoring boundary | Method | Naive (ms/block) | Cached (ms/block) |
|---|---|---:|---:|
| L40S, registration through final list | diff(P+Di) ‖ LF | 817.4 | 158.1 |
| L40S, registration through final list | diff(E+Di) ‖ LF | 940.2 | 180.2 |
| RTX 5060, registered inputs, standalone | diff(P+Di) | 1340.4 | 200.9 |

### S6c. Nine-slot streaming ring buffer verification

Because every six-donor bank across all 179,927 valid query blocks lies within ±4 circumferential repeats of its query, a nine-slot circular buffer per column group eliminates the 20.40 GiB full-roll score cache at a four-repeat output delay. Storage figures cover the two float32 inner score maps and sorting scratch only (excluding network weights, activations, raw input frames, and peak lists). Replay verifies bit-for-bit arithmetic equality against the full-roll cache on both archived 20-query timing series; full-roll neural inference and sustained scanner throughput remain outside this check.

| Verification item | Measured value |
| --- | ---: |
| Valid query blocks / column groups / max groups per strip | 179,927 / 765 / 42 |
| Max donor abs offset = 3 / = 4 / > 4 repeats | 178,095 (98.98%) / 1,832 (1.02%) / 0 (look-ahead = 4) |
| Additional unique donor-only blocks | 7,588 (+4.22%) |
| Two float32 inner maps (15,214 px × 2 × 4 B) | 121,712 B/block |
| Full-roll cache (queries only / with donor halo) | 20.40 GiB / 21.26 GiB |
| 9-slot ring buffer (1 column group / 42-group strip) | 1.045 MiB (1,095,408 B) / 43.88 MiB |
| Shared 6-map sorting workspace (serial) | 0.929 MiB (973,696 B) |
| Ring + shared workspace (1 group / 42-group strip) | 1.973 MiB / 44.80 MiB |
| Optional 9-slot uint16 registered-input buffer (1 group) | 495,360 B (0.472 MiB) |
| Replay diff(E+Di) ‖ LF (20 queries, 26 input rows) | 608,560/608,560 bit-exact floats; 10 marks, identical order |
| Replay diff(P+Di) ‖ LF (20 queries, 26 input rows) | 608,560/608,560 bit-exact floats; 9 marks, identical order |

<a id="s7-external-datasets"></a>

## Section S7. External Periodic-Texture Datasets (AITEX, LangFabric, and MVTec AD Grid)

### S7a. AITEX line-scan boundary condition: column-restricted (dx = 0) vs multidirectional repeats

AITEX provides 120 line-scan fabric test images (36 normal, 84 defective, 94 annotated 8-connected components, 125.75 MP; 119 images at 4,096 × 256 px and one at 3,796 × 256 px) with 35 normal calibration images, without a rigid engraved lattice or documented wrap-around correspondence. The public score D_pub combines per-fabric empirical tails of signed mean and RMS repeat residuals. We compare multidirectional weave shifts (allowing both dx and dy) against image-column-restricted shifts (enforcing dx = 0 within 256-px tiles) at the calibrated 32 marks/MP cut and at matched total workloads of K = 2,012 and K = 4,024 marks across all 120 test images. Paired differences are multidirectional minus column-restricted in percentage points (defect-image bootstrap 95% CI, conditional on selected lists).

At the fixed cut, restricting repeats to dx = 0 increased component hits from 46 to 55/94 only by inflating total marks 4.5-fold (5,811 → 25,936 at r = 0; 5,344 → 21,939 at r = 8). At equal workload, multidirectional repeats recovered more components at every budget and radius (+14.9 pp [2.3, 27.1] at K = 2,012, r = 0; +16.0 pp [3.4, 28.3] at r = 8). Line-scan acquisition alone is therefore insufficient to justify restricting repeat references to one axis without rigid periodic registration along a stable physical sensor track.

| Radius | Operating point | Multi marks (norm./MP) | Multi hits (%) | Col. dx=0 marks (norm./MP) | Col. dx=0 hits (%) | Multi − col. Δ pp [95% CI] (M:C) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| r = 0 (native) | Fixed 32 marks/MP | 5,811 (34.2) | 46 (48.9) | 25,936 (47.6) | 55 (58.5) | workload differs (4.5×) |
| r = 0 (native) | Equal K = 2,012 | 2,012 (6.6) | 41 (43.6) | 2,012 (0.8) | 27 (28.7) | +14.9 [2.3, 27.1] (22:8) |
| r = 0 (native) | Equal K = 4,024 | 4,024 (20.3) | 45 (47.9) | 4,024 (2.0) | 37 (39.4) | +8.5 [−3.3, 19.8] (18:10) |
| r = 8 (pooled) | Fixed 32 marks/MP | 5,344 (33.0) | 46 (48.9) | 21,939 (44.2) | 55 (58.5) | workload differs (4.1×) |
| r = 8 (pooled) | Equal K = 2,012 | 2,012 (7.9) | 42 (44.7) | 2,012 (0.8) | 27 (28.7) | +16.0 [3.4, 28.3] (23:8) |
| r = 8 (pooled) | Equal K = 4,024 | 4,024 (22.2) | 45 (47.9) | 4,024 (2.3) | 39 (41.5) | +6.4 [−5.5, 17.8] (17:11) |

### S7b. Archived pixel-scale tail-summation checks (AITEX, LangFabric, and MVTec AD grid)

Scope: **pixel-scale tail summation (D_pub+INP) only**. None of these three datasets supplies a sensor-column bank, LF, or two-regime site lists, so they do not test parallel dual-queue splitting. D_pub is the multidirectional in-image lattice analogue of D (no sensor-column bank or per-site MAD); P_4x is PatchCore with fourfold input; DoG is a difference-of-Gaussians point filter (σ = 1 and 3 px). One cutoff per dataset and method is fitted on pooled normal calibration images at 32 marks/MP; a component counts as found when a retained peak lies inside its 8-connected mask. MVTec AD grid is a development benchmark.

*Calibrated 32 marks/MP cut: components found (realized marks/MP on normal test images)*

| Dataset | D_pub | P_4x | INP | DoG | D_pub+INP | P_4x+INP | DoG+INP |
|---|---:|---:|---:|---:|---:|---:|---:|
| AITEX (94) | 46 (34.2) | 59 (53.8) | 40 (43.9) | 28 (33.1) | 72 (40.8) | 67 (53.7) | 56 (32.4) |
| LangFabric (1,098) | 493 (32.6) | 696 (39.5) | 882 (42.6) | 413 (59.7) | 997 (39.0) | 989 (47.1) | 966 (52.9) |
| MVTec AD grid (170) | 154 (146.4) | 139 (40.1) | 131 (86.2) | 79 (91.1) | 164 (191.8) | 167 (78.6) | 164 (169.5) |

*Paired recall differences of D_pub+INP (pp, 95% CI from 1,000 within-type image resamples) and common realized-rate caps (found at ≤32 / ≤16 normal marks/MP)*

| Dataset | minus P_4x+INP | minus DoG+INP | D_pub+INP cap | P_4x+INP cap | DoG+INP cap |
|---|---:|---:|---:|---:|---:|
| AITEX | +5.3 [-4.4, 15.2] | +17.0 [7.5, 25.6] | 71 / 66 | 60 / 52 | 55 / 48 |
| LangFabric | +0.7 [-0.7, 2.1] | +2.8 [1.1, 4.6] | 981 / 925 | 965 / 908 | 936 / 900 |
| MVTec AD grid | -1.8 [-5.0, 1.9] | +0.0 [-3.5, 5.1] | 164 / 164 | 164 / 161 | 162 / 154 |

At the calibrated cut, all three D_pub+INP minus P_4x+INP 95% intervals include zero, whereas D_pub+INP minus DoG+INP excludes zero on both fabrics. Under common realized-rate caps, D_pub+INP found the most components on both fabrics, tied P_4x+INP on grid at 32 marks/MP, and led by three at 16 marks/MP. On AITEX, splitting the same two pixel-scale scores into two queues (D_pub ‖ INP) found 63 components at 41.5 marks/MP vs 72 at 40.8 for the sum, as expected when both branches respond to the same small flaws. On MVTec AD grid (five calibration images), D_pub+INP realized 191.8 marks/MP on normal test images, underscoring that realized workload must always accompany calibrated cuts. LangFabric reference: Y.-Q. Ni et al., *Sci. Data*, 2026, doi: 10.1038/s41597-026-08651-9.

<a id="s8-failure-modes"></a>

## Section S8. Failure Modes, Calibration Burst Concentration, and Fig. S1

### S8a. Missed touching and wall defects

In the first fit, each hybrid missed five of the 31 Fresh clear touching sites at K = 243 marks (r = 8). Four entered when the ranked stream continued (ranks 248, 472, 512, and 704 for D+INP ‖ LF; 347, 450, 488, and 672 for D+Di ‖ LF); the fifth shared a nearby peak at rank 4 that was claimed by a closer confirmed site under greedy one-to-one matching. Most missed Wall-113 sites at 32 marks/MP fell below both branch cutoffs (17/19 for the INP hybrid, 16/17 for the Di hybrid), including 5 and 3 within 5% of a cutoff.

| Miss class | INP hybrid | Di hybrid |
| --- | --- | --- |
| Fresh clear: below K = 243 | 4 | 4 |
| Fresh clear: mark assigned to neighbor | 1 | 1 |
| Wall: below both branch cuts | 17 | 16 |
| Among these, within 5% of a cut | 5 | 3 |
| Wall: mark assigned to neighbor | 1 | 0 |
| Wall: suppressed within 8 px | 1 | 0 |
| Wall: no branch peak within 8 px | 0 | 1 |
| Total wall misses | 19 | 17 |

### S8b. Calibration burst concentration of D marks

On the 1,024 unlabeled calibration blocks at the 32 marks/MP cut, the top five burst blocks accounted for 314/498 D marks (63.1%) at r = 0 and 268/450 (59.6%) at r = 8. Adding spatial reference gradients to a local fit outside each held-out center at least halved central residual energy relative to both uncorrected and intensity-only fits for 313/314 raw marks. This displacement-like residual signature does not identify a physical root cause, and individual burst marks were not reader-adjudicated as false positives.

| Anonymized block | r = 0 marks | r = 8 marks | Median absolute residual | Gradient-associated marks |
| --- | --- | --- | --- | --- |
| Burst Block #1 | 145 | 114 | 6.76 | 145 |
| Burst Block #2 | 60 | 54 | 4.14 | 60 |
| Burst Block #3 | 49 | 45 | 4.06 | 49 |
| Burst Block #4 | 33 | 32 | 5.03 | 33 |
| Burst Block #5 | 27 | 23 | 4.49 | 26 |

### S8c. Representative failure-mode crops

Representative crops appear in Fig. S1 of the PDF Supplementary Material and are omitted from the public repository due to proprietary-data restrictions.
