# Supplementary Results (Tables S1-S7)

Companion tables for the IEEE Access manuscript *Dual-Queue Same-Scan Inspection With Self-Overlap Qualification for Line-Scanned MLCC Gravure Rolls*. Every count below was produced from frozen score maps and exported human decisions; the same numbers are available in [figures/supplementary_data.json](figures/supplementary_data.json). Production scans are proprietary and are not part of this repository.

Method keys: D pixel residual, LF local feature reference, INP INP-Former, P PatchCore with threefold input, E EfficientAD-S, Di Dinomaly. A plus sign sums tail scores (Eq. 8); the double bar ‖ splits one review budget into two queues (Eq. 9). r = 0 merges exact coordinates; r = 8 applies pooled 8-px spatial suppression, the deployment setting. Evaluation sets follow Table III of the manuscript (see the quick reference in [README.md](README.md)).

| Table | Content |
|---|---|
| [S1](#s1-table-v-r0-and-ksweep) | Exact-coordinate (r = 0) dual-queue rows of Table V, Holdout Exact 138, Fresh-31 equal-workload sweep, clear-or-faint counts, site-weighted recall |
| [S2](#s2-fresh28-vs-wall85) | Wall-85 (full roll and holdout), Fresh-28 and Wall-113 at 32 and 8 marks/MP |
| [S3](#s3-matched-r8-and-k243-pairs) | Matched r = 8 for all 16 methods; paired equal-workload comparisons |
| [S4](#s4-p1-q1-deployment-r8) | P1 contrast ladder and Q1 re-fire at the deployment radius |
| [S5](#s5-reader2-sensitivity) | Inter-rater agreement and second-reader sensitivity |
| [S6](#s6-matched-boundary-timing) | Timing boundaries and the matched 20-block timing |
| [S7](#s7-public-tail-summation) | Public-dataset check of pixel-scale tail summation |

<a id="s1-table-v-r0-and-ksweep"></a>

## Table S1. Exact-coordinate rows, holdout, equal-workload sweep and site weighting

**S1a. Dual-queue rows of Table V with exact-coordinate merging (r = 0).** Table V reports the dual queues at the deployment radius r = 8; these are the same queues with exact-coordinate merging. Single detectors and tail sums are identical at both radii under the Table V protocol.

| Method | Touch-28 @8 | Touch-28 @32 | Wall-85 @8 | Wall-85 @32 | Marks (284) | Exact 138 T | Exact 138 W | Holdout T | Holdout W | Fresh-31 @32 | Fresh marks | Fresh K=243 | Wall-113 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| INP+E ‖ P+Di | 18 | 24 | 66 | 78 | 489 | 11 | 46 | 24 | 75 | 23 | 400 | 23 | 90 |
| D ‖ LF | 19 | 23 | 52 | 67 | 464 | 14 | 38 | 23 | 65 | 21 | 289 | 20 | 80 |
| D+INP ‖ LF | 22 | 24 | 72 | 80 | 481 | 15 | 49 | 24 | 78 | 27 | 375 | 26 | 95 |
| D+Di ‖ LF | 20 | 26 | 62 | 77 | 466 | 13 | 39 | 26 | 77 | 27 | 370 | 25 | 96 |

**S1b. Holdout Exact 138, all 16 methods.** Strip holdout with fold-specific learned models and cuts; the three folds pool 36, 52 and 50 marks (138). Under this protocol r = 8 suppresses only the dual queues; Table S3a applies it to every method.

| Method | Touch clear /28 (r0 / r8) | Touch clear+faint /55 (r0 / r8) | Wall /85 (r0 / r8) |
|---|---:|---:|---:|
| D | 8 / 8 | 10 / 10 | 53 / 53 |
| LF | 15 / 15 | 19 / 19 | 15 / 15 |
| INP | 11 / 11 | 14 / 14 | 54 / 54 |
| P | 12 / 12 | 17 / 17 | 16 / 16 |
| E | 11 / 11 | 16 / 16 | 56 / 56 |
| Di | 12 / 12 | 19 / 19 | 50 / 50 |
| INP+E | 13 / 13 | 20 / 20 | 64 / 64 |
| P+Di | 12 / 12 | 16 / 16 | 32 / 32 |
| E+Di | 13 / 13 | 18 / 18 | 59 / 59 |
| D+INP | 15 / 15 | 18 / 18 | 66 / 66 |
| D+Di | 13 / 13 | 17 / 17 | 61 / 61 |
| D+INP+LF | 16 / 16 | 18 / 18 | 60 / 60 |
| INP+E ‖ P+Di | 12 / 15 | 16 / 19 | 46 / 52 |
| D ‖ LF | 13 / 13 | 16 / 16 | 40 / 40 |
| D+INP ‖ LF | 15 / 17 | 18 / 20 | 46 / 48 |
| D+Di ‖ LF | 13 / 15 | 16 / 20 | 39 / 44 |

**S1c. Fresh-31 at exact mark counts K.** All 1,000 fresh blocks receive exactly K marks (K = 243 is 16 marks/MP and 486 the nominal 32 marks/MP); the 124 read blocks supply the 31 clear and 92 clear-or-faint touching defects. Each cell gives r = 0 / r = 8.

*Touching defects hit (clear, of 31)*

| Method | K=243 | K=289 | K=375 | K=400 | K=413 | K=440 | K=486 |
|---|---:|---:|---:|---:|---:|---:|---:|
| D | 11 / 11 | 12 / 12 | 13 / 13 | 13 / 13 | 13 / 13 | 13 / 13 | 13 / 13 |
| LF | 15 / 15 | 18 / 18 | 19 / 19 | 21 / 21 | 21 / 21 | 21 / 21 | 21 / 21 |
| INP | 11 / 11 | 11 / 11 | 12 / 12 | 12 / 12 | 12 / 12 | 12 / 12 | 12 / 12 |
| P | 13 / 13 | 13 / 13 | 13 / 13 | 13 / 13 | 14 / 14 | 16 / 16 | 17 / 17 |
| E | 11 / 11 | 11 / 11 | 12 / 12 | 13 / 13 | 13 / 13 | 13 / 13 | 14 / 14 |
| Di | 20 / 20 | 23 / 23 | 24 / 24 | 25 / 25 | 25 / 25 | 25 / 25 | 26 / 26 |
| INP+E | 13 / 13 | 14 / 14 | 14 / 14 | 15 / 15 | 15 / 15 | 15 / 15 | 16 / 16 |
| P+Di | 18 / 18 | 19 / 19 | 20 / 20 | 20 / 20 | 20 / 20 | 20 / 20 | 23 / 23 |
| E+Di | 20 / 20 | 20 / 20 | 21 / 21 | 22 / 22 | 22 / 22 | 22 / 22 | 22 / 22 |
| D+INP | 16 / 16 | 17 / 17 | 17 / 17 | 17 / 17 | 17 / 17 | 17 / 17 | 17 / 17 |
| D+Di | 19 / 19 | 20 / 20 | 20 / 20 | 20 / 20 | 20 / 20 | 20 / 20 | 22 / 22 |
| D+INP+LF | 22 / 22 | 24 / 24 | 25 / 25 | 25 / 25 | 25 / 25 | 25 / 25 | 26 / 26 |
| INP+E ‖ P+Di | 23 / 23 | 23 / 23 | 23 / 24 | 23 / 25 | 23 / 26 | 24 / 26 | 26 / 26 |
| D ‖ LF | 20 / 21 | 23 / 23 | 23 / 23 | 23 / 23 | 23 / 24 | 24 / 24 | 24 / 25 |
| D+INP ‖ LF | 26 / 26 | 27 / 27 | 27 / 27 | 27 / 27 | 27 / 27 | 27 / 27 | 27 / 28 |
| D+Di ‖ LF | 25 / 26 | 26 / 26 | 27 / 27 | 28 / 27 | 28 / 27 | 28 / 27 | 28 / 28 |

*Touching defects hit (clear or faint, of 92)*

| Method | K=243 | K=289 | K=375 | K=400 | K=413 | K=440 | K=486 |
|---|---:|---:|---:|---:|---:|---:|---:|
| D | 27 / 27 | 28 / 28 | 29 / 29 | 29 / 29 | 29 / 29 | 30 / 30 | 30 / 30 |
| LF | 37 / 37 | 41 / 41 | 47 / 47 | 49 / 49 | 49 / 49 | 53 / 53 | 53 / 53 |
| INP | 25 / 25 | 29 / 29 | 31 / 31 | 33 / 33 | 33 / 33 | 33 / 33 | 33 / 33 |
| P | 28 / 28 | 31 / 31 | 33 / 33 | 35 / 35 | 37 / 37 | 40 / 40 | 43 / 43 |
| E | 29 / 29 | 30 / 30 | 34 / 34 | 35 / 35 | 35 / 35 | 36 / 36 | 38 / 38 |
| Di | 52 / 52 | 56 / 56 | 60 / 60 | 61 / 61 | 61 / 61 | 64 / 64 | 68 / 68 |
| INP+E | 36 / 36 | 37 / 37 | 41 / 41 | 42 / 42 | 42 / 42 | 42 / 42 | 44 / 44 |
| P+Di | 50 / 50 | 54 / 54 | 59 / 59 | 62 / 62 | 62 / 62 | 63 / 63 | 66 / 66 |
| E+Di | 50 / 50 | 53 / 53 | 59 / 59 | 60 / 60 | 61 / 61 | 61 / 61 | 61 / 61 |
| D+INP | 37 / 37 | 38 / 38 | 40 / 40 | 40 / 40 | 40 / 40 | 41 / 41 | 44 / 44 |
| D+Di | 44 / 44 | 46 / 46 | 49 / 49 | 49 / 49 | 49 / 49 | 52 / 52 | 54 / 54 |
| D+INP+LF | 49 / 49 | 51 / 51 | 53 / 53 | 54 / 54 | 55 / 55 | 55 / 55 | 60 / 60 |
| INP+E ‖ P+Di | 51 / 54 | 54 / 56 | 58 / 61 | 58 / 65 | 59 / 66 | 60 / 66 | 65 / 67 |
| D ‖ LF | 48 / 50 | 52 / 52 | 56 / 56 | 56 / 57 | 56 / 58 | 58 / 58 | 58 / 60 |
| D+INP ‖ LF | 57 / 58 | 59 / 59 | 62 / 63 | 63 / 64 | 63 / 64 | 64 / 65 | 65 / 67 |
| D+Di ‖ LF | 55 / 57 | 58 / 58 | 62 / 63 | 63 / 63 | 64 / 63 | 64 / 63 | 64 / 65 |

**S1d. Clear-or-faint touching defects at fixed cuts.** First sample: 55 clear-or-faint sites on the 284 read blocks (28 clear). Fresh sample: 92 on the 124 read blocks (31 clear). Each cell gives r = 0 / r = 8.

| Method | First @8 /55 | First @32 /55 | Holdout @32 /55 | Fresh @32 /92 |
|---|---:|---:|---:|---:|
| D | 10 / 10 | 15 / 15 | 16 / 16 | 28 / 28 |
| LF | 24 / 24 | 38 / 38 | 36 / 36 | 51 / 51 |
| INP | 10 / 10 | 23 / 23 | 24 / 24 | 33 / 33 |
| P | 20 / 20 | 32 / 32 | 29 / 29 | 33 / 33 |
| E | 14 / 14 | 23 / 23 | 24 / 24 | 36 / 36 |
| Di | 24 / 24 | 35 / 35 | 36 / 36 | 62 / 62 |
| INP+E | 23 / 23 | 30 / 30 | 32 / 32 | 42 / 42 |
| P+Di | 24 / 24 | 34 / 34 | 33 / 33 | 62 / 62 |
| E+Di | 21 / 21 | 38 / 38 | 37 / 37 | 61 / 61 |
| D+INP | 20 / 20 | 26 / 26 | 31 / 31 | 40 / 40 |
| D+Di | 20 / 20 | 31 / 31 | 32 / 32 | 49 / 49 |
| D+INP+LF | 22 / 22 | 32 / 32 | 35 / 35 | 53 / 53 |
| INP+E ‖ P+Di | 24 / 22 | 37 / 35 | 37 / 37 | 58 / 58 |
| D ‖ LF | 26 / 25 | 34 / 33 | 34 / 33 | 52 / 52 |
| D+INP ‖ LF | 30 / 29 | 39 / 37 | 38 / 36 | 62 / 62 |
| D+Di ‖ LF | 27 / 26 | 39 / 38 | 39 / 38 | 62 / 61 |

**S1e. Site-weighted (Horvitz-Thompson) recall on the 284 read blocks at 32 marks/MP.** Marks are first assigned to all 1,166 candidate centers; sampled positives are weighted by inverse inclusion probability, giving an estimated 203.7 clear and 401.7 clear-or-faint sites. Recall is a Hajek ratio; 95% block-bootstrap intervals condition on the realized site sample.

| Method | Clear, r0 (%) | Clear, r8 (%) | Clear+faint, r0 (%) | Clear+faint, r8 (%) |
|---|---:|---:|---:|---:|
| D | 45.5 [26.8, 65.0] | 45.5 [27.7, 66.5] | 28.9 [17.3, 40.7] | 28.9 [17.0, 42.0] |
| LF | 68.9 [50.0, 86.0] | 68.9 [51.4, 85.4] | 62.1 [48.8, 74.3] | 62.1 [48.7, 74.2] |
| INP | 49.3 [28.9, 68.4] | 49.3 [29.6, 69.5] | 42.3 [29.3, 56.1] | 42.3 [28.8, 56.1] |
| P | 61.2 [43.1, 78.9] | 61.2 [43.8, 77.6] | 52.4 [38.4, 65.4] | 52.4 [38.8, 65.1] |
| E | 53.1 [35.1, 72.0] | 53.1 [35.5, 72.4] | 42.4 [29.0, 56.2] | 42.4 [28.9, 56.2] |
| Di | 68.8 [49.5, 85.1] | 68.8 [51.2, 86.7] | 61.9 [49.0, 74.2] | 61.9 [48.7, 74.7] |
| INP+E | 60.7 [42.6, 78.4] | 60.7 [42.5, 77.7] | 54.1 [41.0, 67.3] | 54.1 [40.3, 67.9] |
| P+Di | 68.8 [52.9, 85.1] | 68.8 [52.8, 84.3] | 58.0 [45.4, 70.3] | 58.0 [45.3, 70.2] |
| E+Di | 72.6 [57.4, 87.6] | 72.6 [56.0, 87.6] | 64.5 [51.7, 76.7] | 64.5 [51.7, 77.7] |
| D+INP | 56.9 [36.9, 76.0] | 56.9 [37.6, 76.5] | 46.2 [33.2, 59.7] | 46.2 [32.5, 60.1] |
| D+Di | 58.2 [39.4, 77.2] | 58.2 [39.2, 77.4] | 49.0 [35.9, 62.8] | 49.0 [34.9, 62.9] |
| D+INP+LF | 72.6 [56.8, 87.7] | 72.6 [56.7, 87.0] | 56.1 [42.9, 68.7] | 56.1 [42.6, 69.6] |
| INP+E ‖ P+Di | 84.0 [68.6, 96.2] | 75.9 [58.6, 91.4] | 67.6 [54.4, 79.4] | 63.5 [50.5, 75.3] |
| D ‖ LF | 76.5 [58.8, 91.1] | 76.0 [59.5, 91.3] | 56.1 [42.2, 68.6] | 55.9 [42.2, 68.8] |
| D+INP ‖ LF | 80.3 [64.8, 94.1] | 76.0 [60.0, 90.8] | 67.6 [54.9, 79.7] | 63.6 [50.9, 75.6] |
| D+Di ‖ LF | 84.8 [71.0, 96.3] | 81.0 [65.5, 94.8] | 64.4 [51.0, 76.7] | 60.6 [47.7, 72.5] |

<a id="s2-fresh28-vs-wall85"></a>

## Table S2. Wall-85, Fresh-28 and Wall-113

Wall-113 mixes two calibration regimes: the 85 first-sample sites (Wall-85) are scored in the strip holdout, with fold-specific models and cuts fitted on the other 14 strips' calibration blocks, and the 28 fresh sites with full-roll models cut on all 1,024 calibration blocks. The full-roll Wall-85 result is a separate comparison.

Fresh-28 is a **fresh-block stratified wall sample**, not an unbiased random census. The 1,000 fresh blocks were ranked by each block's best rank over seven detector scores, and all 24 blocks of the top stratum, 40 of 147 in the next and 60 of 829 in the rest were read (124 blocks). On these blocks, 18 detectors and tail-score combinations at their fixed 32 marks/MP cuts nominated 373 wall candidates (207 + 166 after merging within 8 px). Two seeded 30-item draws, deliberately enriched by two preliminary odd-one-out screens, went to blinded human reading, which confirmed 28. A site counted only if the reader picked the inspected crop among its six same-column repeats and located the mark on a wall.

**S2a. Table V protocol** (r = 8 suppresses only the dual queues). Each cell gives r = 0 / r = 8. Fresh-28 = Wall-113 minus holdout Wall-85; at 8 marks/MP only the combined count was stored.

| Method | Wall-85 full @8 | Wall-85 full @32 | Wall-85 holdout @32 | Fresh-28 @32 | Wall-113 @8 | Wall-113 @32 |
|---|---:|---:|---:|---:|---:|---:|
| D | 52 / 52 | 69 / 69 | 68 / 68 | 15 / 15 | 58 / 58 | 83 / 83 |
| LF | 21 / 21 | 49 / 49 | 49 / 49 | 11 / 11 | 26 / 26 | 60 / 60 |
| INP | 55 / 55 | 68 / 68 | 67 / 67 | 10 / 10 | 59 / 59 | 77 / 77 |
| P | 20 / 20 | 34 / 34 | 32 / 32 | 7 / 7 | 22 / 22 | 39 / 39 |
| E | 60 / 60 | 68 / 68 | 69 / 69 | 16 / 16 | 69 / 69 | 85 / 85 |
| Di | 63 / 63 | 74 / 74 | 73 / 73 | 19 / 19 | 69 / 69 | 92 / 92 |
| INP+E | 73 / 73 | 78 / 78 | 77 / 77 | 16 / 16 | 82 / 82 | 93 / 93 |
| P+Di | 46 / 46 | 69 / 69 | 63 / 63 | 13 / 13 | 50 / 50 | 76 / 76 |
| E+Di | 69 / 69 | 78 / 78 | 76 / 76 | 19 / 19 | 83 / 83 | 95 / 95 |
| D+INP | 75 / 75 | 82 / 82 | 81 / 81 | 17 / 17 | 85 / 85 | 98 / 98 |
| D+Di | 71 / 71 | 80 / 80 | 80 / 80 | 21 / 21 | 85 / 85 | 101 / 101 |
| D+INP+LF | 71 / 71 | 80 / 80 | 80 / 80 | 16 / 16 | 83 / 83 | 96 / 96 |
| INP+E ‖ P+Di | 66 / 65 | 78 / 77 | 75 / 75 | 15 / 15 | 70 / 70 | 90 / 90 |
| D ‖ LF | 52 / 52 | 67 / 67 | 65 / 65 | 15 / 15 | 58 / 58 | 80 / 80 |
| D+INP ‖ LF | 72 / 71 | 80 / 79 | 78 / 77 | 17 / 17 | 76 / 76 | 95 / 94 |
| D+Di ‖ LF | 62 / 62 | 77 / 77 | 77 / 77 | 19 / 19 | 73 / 73 | 96 / 96 |

**S2b. Matched suppression** (r = 8 applied to every method, Table S3a protocol) at 32 marks/MP, r = 0 → r = 8.

| Method | Wall-85 full /85 | Wall-85 holdout /85 | Fresh-28 /28 | Wall-113 /113 |
|---|---:|---:|---:|---:|
| D | 69 → 69 | 68 → 68 | 15 → 15 | 83 → 83 |
| LF | 49 → 49 | 49 → 49 | 11 → 11 | 60 → 60 |
| INP | 68 → 68 | 67 → 67 | 10 → 10 | 77 → 77 |
| P | 34 → 34 | 32 → 32 | 7 → 7 | 39 → 39 |
| E | 68 → 68 | 69 → 69 | 16 → 16 | 85 → 85 |
| Di | 74 → 74 | 73 → 73 | 19 → 19 | 92 → 92 |
| INP+E | 78 → 78 | 77 → 77 | 16 → 16 | 93 → 93 |
| P+Di | 69 → 68 | 63 → 63 | 13 → 13 | 76 → 76 |
| E+Di | 78 → 78 | 76 → 76 | 19 → 19 | 95 → 95 |
| D+INP | 82 → 81 | 81 → 80 | 17 → 17 | 98 → 97 |
| D+Di | 80 → 80 | 80 → 80 | 21 → 21 | 101 → 101 |
| D+INP+LF | 80 → 80 | 80 → 80 | 16 → 16 | 96 → 96 |
| INP+E ‖ P+Di | 78 → 77 | 75 → 75 | 15 → 15 | 90 → 90 |
| D ‖ LF | 67 → 67 | 65 → 65 | 15 → 15 | 80 → 80 |
| D+INP ‖ LF | 80 → 79 | 78 → 77 | 17 → 17 | 95 → 94 |
| D+Di ‖ LF | 77 → 77 | 77 → 77 | 19 → 19 | 96 → 96 |

**S2c. Fresh-28 paired differences at r = 8** (A only : B only, Δ in pp, paired 95% cluster-bootstrap interval).

| Anchor − comparator | A only : B only | Δ (pp) | 95% |
|---|---:|---:|---:|
| D+INP ‖ LF − D+INP+LF | 1 : 0 | 3.6 | [0.0, 11.1] |
| D+INP ‖ LF − INP+E ‖ P+Di | 3 : 1 | 7.1 | [-6.2, 22.2] |
| D+INP ‖ LF − P+Di | 5 : 1 | 14.3 | [0.0, 31.8] |
| D+INP ‖ LF − E+Di | 0 : 2 | -7.1 | [-18.2, 0.0] |
| D+Di ‖ LF − D+INP+LF | 3 : 0 | 10.7 | [0.0, 22.7] |
| D+Di ‖ LF − INP+E ‖ P+Di | 5 : 1 | 14.3 | [0.0, 31.8] |
| D+Di ‖ LF − P+Di | 7 : 1 | 21.4 | [3.7, 40.7] |
| D+Di ‖ LF − E+Di | 2 : 2 | 0.0 | [-14.3, 14.3] |

<a id="s3-matched-r8-and-k243-pairs"></a>

## Table S3. Matched suppression and paired equal-workload comparisons

**S3a. Same-radius, same-workload comparison of all 16 methods.** Each method starts from its own 9×9 local maxima; the common Euclidean suppression skips candidates within 8 px of an accepted mark in the same block (fixed cuts stay frozen with no refill; exact-budget queues continue down the ranked candidates until full). The holdout pools 36, 52 and 50 marks from its folds. Hits use descending peak order and each positive site can be claimed once within 8 px. Fresh workload covers all 1,000 fresh blocks; labels cover the 124 read blocks.

*Fixed cut, 32 marks/MP, r = 8*

| Method | Fresh marks | Fresh clear /31 | Fresh clear+faint /92 | First marks | First clear /28 | First clear+faint /55 | Holdout marks | Holdout clear /28 | Holdout clear+faint /55 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| D | 284 | 12 | 28 | 366 | 12 | 15 | 382 | 13 | 16 |
| LF | 420 | 21 | 51 | 332 | 21 | 37 | 331 | 21 | 35 |
| INP | 444 | 12 | 33 | 308 | 14 | 23 | 286 | 13 | 24 |
| P | 334 | 13 | 33 | 320 | 18 | 31 | 339 | 17 | 28 |
| E | 448 | 13 | 36 | 301 | 14 | 23 | 337 | 14 | 24 |
| Di | 403 | 25 | 62 | 346 | 21 | 35 | 365 | 23 | 35 |
| INP+E | 412 | 15 | 42 | 340 | 17 | 30 | 377 | 18 | 32 |
| P+Di | 395 | 20 | 62 | 345 | 21 | 33 | 365 | 20 | 32 |
| E+Di | 436 | 22 | 61 | 364 | 20 | 37 | 399 | 20 | 36 |
| D+INP | 369 | 16 | 39 | 353 | 17 | 26 | 378 | 17 | 31 |
| D+Di | 336 | 20 | 49 | 353 | 20 | 31 | 394 | 19 | 31 |
| D+INP+LF | 358 | 24 | 52 | 402 | 22 | 32 | 428 | 23 | 35 |
| INP+E ‖ P+Di | 337 | 23 | 58 | 365 | 22 | 35 | 347 | 24 | 37 |
| D ‖ LF | 278 | 21 | 52 | 399 | 22 | 33 | 414 | 22 | 33 |
| D+INP ‖ LF | 360 | 27 | 62 | 400 | 23 | 37 | 380 | 23 | 36 |
| D+Di ‖ LF | 336 | 26 | 61 | 371 | 26 | 38 | 374 | 26 | 38 |

*Equal workload: 243 fresh and 138 first-sample marks, r = 8*

| Method | Fresh marks | Fresh clear /31 | Fresh clear+faint /92 | First marks | First clear /28 | First clear+faint /55 | Holdout marks | Holdout clear /28 | Holdout clear+faint /55 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| D | 243 | 11 | 27 | 138 | 7 | 10 | 138 | 8 | 11 |
| LF | 243 | 15 | 37 | 138 | 15 | 20 | 138 | 14 | 18 |
| INP | 243 | 11 | 26 | 138 | 8 | 10 | 138 | 11 | 14 |
| P | 243 | 13 | 29 | 138 | 13 | 18 | 138 | 13 | 18 |
| E | 243 | 11 | 29 | 138 | 9 | 14 | 138 | 11 | 16 |
| Di | 243 | 20 | 53 | 138 | 11 | 16 | 138 | 12 | 19 |
| INP+E | 243 | 14 | 37 | 138 | 12 | 18 | 138 | 13 | 20 |
| P+Di | 243 | 18 | 50 | 138 | 15 | 19 | 138 | 12 | 16 |
| E+Di | 243 | 20 | 50 | 138 | 11 | 15 | 138 | 12 | 17 |
| D+INP | 243 | 16 | 37 | 138 | 13 | 17 | 138 | 15 | 18 |
| D+Di | 243 | 20 | 45 | 138 | 14 | 18 | 138 | 12 | 16 |
| D+INP+LF | 243 | 21 | 48 | 138 | 14 | 17 | 138 | 16 | 19 |
| INP+E ‖ P+Di | 243 | 23 | 54 | 138 | 12 | 16 | 138 | 15 | 19 |
| D ‖ LF | 243 | 21 | 50 | 138 | 14 | 18 | 138 | 13 | 16 |
| D+INP ‖ LF | 243 | 26 | 58 | 138 | 15 | 20 | 138 | 17 | 20 |
| D+Di ‖ LF | 243 | 26 | 57 | 138 | 14 | 20 | 138 | 15 | 20 |

**S3b. Paired comparisons at equal workload** (K = 243 on the fresh sample; 138 marks on the first sample and in the holdout). A only : B only counts discordant sites; Δ in pp; marginal 95% intervals from 20,000 paired cluster-bootstrap draws (seed 20261205) that jointly resample block strata; family 95% intervals are four-comparator Bonferroni percentile intervals per anchor, population, label definition and radius. The family does not jointly cover the two anchors, outcomes, populations or radii, and the coverage is approximate.

At K = 243 with matched r = 8, D+INP ‖ LF found five clear fresh defects that the three-way tail sum D+INP+LF missed and the reverse count was zero (+16.1 pp, 95% [3.7, 31.0]); on clear-or-faint sites the split was 13 : 3 (+10.9 pp, [3.0, 19.1], family [1.0, 21.4]).

*Fresh-31, K = 243, r = 0*

| Anchor − comparator | Clear A:B | Δ pp | 95% | Family 95% | Clear+faint A:B | Δ pp | 95% | Family 95% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D+INP ‖ LF − D+INP+LF | 5 : 1 | 12.9 | [0.0, 30.3] | [-4.8, 35.7] | 12 : 4 | 8.7 | [0.9, 17.2] | [-1.3, 19.8] |
| D+INP ‖ LF − INP+E ‖ P+Di | 3 : 0 | 9.7 | [0.0, 21.7] | [0.0, 26.1] | 12 : 6 | 6.5 | [-2.3, 15.4] | [-4.9, 17.9] |
| D+INP ‖ LF − P+Di | 9 : 1 | 25.8 | [11.1, 42.4] | [7.7, 48.0] | 21 : 14 | 7.6 | [-5.0, 20.0] | [-8.4, 23.3] |
| D+INP ‖ LF − E+Di | 7 : 1 | 19.4 | [3.2, 38.5] | [0.0, 44.4] | 15 : 8 | 7.6 | [-2.2, 17.4] | [-5.0, 20.0] |
| D+Di ‖ LF − D+INP+LF | 5 : 2 | 9.7 | [-6.2, 28.1] | [-10.3, 34.4] | 12 : 6 | 6.5 | [-2.2, 15.7] | [-4.5, 18.3] |
| D+Di ‖ LF − INP+E ‖ P+Di | 3 : 1 | 6.5 | [-5.9, 20.0] | [-9.5, 24.1] | 13 : 9 | 4.3 | [-5.2, 13.6] | [-7.8, 16.1] |
| D+Di ‖ LF − P+Di | 8 : 1 | 22.6 | [8.8, 38.7] | [6.1, 43.5] | 16 : 11 | 5.4 | [-5.3, 16.0] | [-8.3, 18.9] |
| D+Di ‖ LF − E+Di | 7 : 2 | 16.1 | [-2.4, 36.4] | [-6.7, 42.9] | 13 : 8 | 5.4 | [-4.3, 14.9] | [-6.9, 17.6] |

*Fresh-31, K = 243, matched r = 8*

| Anchor − comparator | Clear A:B | Δ pp | 95% | Family 95% | Clear+faint A:B | Δ pp | 95% | Family 95% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D+INP ‖ LF − D+INP+LF | 5 : 0 | 16.1 | [3.7, 31.0] | [0.0, 36.0] | 13 : 3 | 10.9 | [3.0, 19.1] | [1.0, 21.4] |
| D+INP ‖ LF − INP+E ‖ P+Di | 3 : 0 | 9.7 | [0.0, 21.7] | [0.0, 26.1] | 12 : 8 | 4.3 | [-5.3, 13.6] | [-8.0, 16.2] |
| D+INP ‖ LF − P+Di | 9 : 1 | 25.8 | [11.1, 42.4] | [7.7, 48.0] | 21 : 13 | 8.7 | [-3.2, 20.7] | [-6.3, 23.8] |
| D+INP ‖ LF − E+Di | 7 : 1 | 19.4 | [3.2, 38.5] | [0.0, 44.4] | 16 : 8 | 8.7 | [-1.9, 19.1] | [-4.5, 21.8] |
| D+Di ‖ LF − D+INP+LF | 6 : 1 | 16.1 | [0.0, 31.4] | [-4.0, 36.4] | 14 : 5 | 9.8 | [1.1, 18.8] | [-1.2, 21.2] |
| D+Di ‖ LF − INP+E ‖ P+Di | 4 : 1 | 9.7 | [-3.8, 22.6] | [-8.0, 26.3] | 14 : 11 | 3.3 | [-7.0, 13.0] | [-10.0, 15.7] |
| D+Di ‖ LF − P+Di | 8 : 0 | 25.8 | [12.5, 40.5] | [8.8, 44.7] | 16 : 9 | 7.6 | [-2.3, 17.5] | [-5.3, 20.2] |
| D+Di ‖ LF − E+Di | 8 : 2 | 19.4 | [0.0, 38.5] | [-4.2, 44.0] | 15 : 8 | 7.6 | [-2.6, 17.8] | [-5.7, 20.5] |

*First sample, 138 marks, r = 0*

| Anchor − comparator | Clear A:B | Δ pp | 95% | Family 95% | Clear+faint A:B | Δ pp | 95% | Family 95% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D+INP ‖ LF − D+INP+LF | 3 : 2 | 3.6 | [-12.5, 20.0] | [-17.9, 25.0] | 4 : 4 | 0.0 | [-10.2, 10.2] | [-13.5, 13.0] |
| D+INP ‖ LF − INP+E ‖ P+Di | 5 : 1 | 14.3 | [0.0, 32.1] | [-5.9, 37.5] | 5 : 3 | 3.6 | [-6.3, 14.3] | [-9.3, 17.3] |
| D+INP ‖ LF − P+Di | 2 : 2 | 0.0 | [-13.0, 15.4] | [-16.7, 20.0] | 2 : 4 | -3.6 | [-12.3, 5.0] | [-14.9, 7.5] |
| D+INP ‖ LF − E+Di | 4 : 1 | 10.7 | [-4.2, 26.9] | [-8.7, 31.8] | 4 : 3 | 1.8 | [-7.7, 11.4] | [-10.4, 14.3] |
| D+Di ‖ LF − D+INP+LF | 3 : 4 | -3.6 | [-23.3, 15.2] | [-29.6, 20.7] | 4 : 5 | -1.8 | [-12.7, 8.9] | [-16.1, 12.1] |
| D+Di ‖ LF − INP+E ‖ P+Di | 5 : 3 | 7.1 | [-12.9, 28.0] | [-18.2, 33.3] | 5 : 4 | 1.8 | [-8.9, 12.8] | [-12.0, 16.1] |
| D+Di ‖ LF − P+Di | 1 : 3 | -7.1 | [-20.6, 6.9] | [-25.0, 11.1] | 1 : 4 | -5.5 | [-13.5, 2.0] | [-15.9, 4.2] |
| D+Di ‖ LF − E+Di | 4 : 3 | 3.6 | [-15.4, 22.6] | [-21.7, 28.0] | 4 : 4 | 0.0 | [-10.4, 10.2] | [-13.3, 13.2] |

*First sample, 138 marks, matched r = 8*

| Anchor − comparator | Clear A:B | Δ pp | 95% | Family 95% | Clear+faint A:B | Δ pp | 95% | Family 95% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D+INP ‖ LF − D+INP+LF | 3 : 2 | 3.6 | [-12.5, 20.0] | [-17.9, 25.0] | 5 : 2 | 5.5 | [-3.8, 14.9] | [-6.4, 18.2] |
| D+INP ‖ LF − INP+E ‖ P+Di | 4 : 1 | 10.7 | [-4.0, 27.3] | [-7.7, 33.3] | 6 : 2 | 7.3 | [-2.1, 17.9] | [-5.1, 20.8] |
| D+INP ‖ LF − P+Di | 1 : 1 | 0.0 | [-9.8, 10.7] | [-12.5, 14.3] | 3 : 2 | 1.8 | [-6.0, 10.2] | [-8.2, 13.0] |
| D+INP ‖ LF − E+Di | 5 : 1 | 14.3 | [0.0, 31.8] | [-6.5, 37.0] | 7 : 2 | 9.1 | [0.0, 20.0] | [-3.8, 23.4] |
| D+Di ‖ LF − D+INP+LF | 3 : 3 | 0.0 | [-17.9, 17.4] | [-23.8, 22.2] | 7 : 4 | 5.5 | [-6.2, 17.3] | [-9.6, 21.0] |
| D+Di ‖ LF − INP+E ‖ P+Di | 5 : 3 | 7.1 | [-12.5, 27.8] | [-17.9, 34.5] | 7 : 3 | 7.3 | [-3.8, 18.6] | [-6.7, 22.0] |
| D+Di ‖ LF − P+Di | 1 : 2 | -3.6 | [-16.0, 8.8] | [-20.0, 12.5] | 3 : 2 | 1.8 | [-6.0, 10.2] | [-8.2, 12.7] |
| D+Di ‖ LF − E+Di | 6 : 3 | 10.7 | [-10.7, 32.0] | [-16.7, 38.1] | 8 : 3 | 9.1 | [-2.2, 20.9] | [-5.7, 24.5] |

*Holdout, 138 marks, r = 0*

| Anchor − comparator | Clear A:B | Δ pp | 95% | Family 95% | Clear+faint A:B | Δ pp | 95% | Family 95% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D+INP ‖ LF − D+INP+LF | 2 : 3 | -3.6 | [-20.7, 11.5] | [-26.1, 16.0] | 3 : 3 | 0.0 | [-9.1, 8.7] | [-11.8, 11.3] |
| D+INP ‖ LF − INP+E ‖ P+Di | 5 : 2 | 10.7 | [-7.4, 30.0] | [-12.5, 36.4] | 5 : 3 | 3.6 | [-6.2, 14.0] | [-8.9, 17.0] |
| D+INP ‖ LF − P+Di | 5 : 2 | 10.7 | [-7.1, 31.0] | [-12.0, 38.1] | 5 : 3 | 3.6 | [-6.2, 14.0] | [-9.1, 17.4] |
| D+INP ‖ LF − E+Di | 4 : 2 | 7.1 | [-10.0, 25.0] | [-15.0, 30.4] | 4 : 4 | 0.0 | [-10.2, 10.2] | [-13.0, 12.9] |
| D+Di ‖ LF − D+INP+LF | 2 : 5 | -10.7 | [-30.8, 6.9] | [-37.0, 11.8] | 3 : 5 | -3.6 | [-14.3, 6.1] | [-17.2, 8.9] |
| D+Di ‖ LF − INP+E ‖ P+Di | 4 : 3 | 3.6 | [-15.0, 22.7] | [-20.0, 28.6] | 4 : 4 | 0.0 | [-10.2, 10.3] | [-13.2, 13.2] |
| D+Di ‖ LF − P+Di | 3 : 2 | 3.6 | [-12.0, 20.7] | [-16.7, 26.3] | 3 : 3 | 0.0 | [-8.8, 9.1] | [-11.3, 11.5] |
| D+Di ‖ LF − E+Di | 2 : 2 | 0.0 | [-14.8, 13.8] | [-20.0, 18.2] | 2 : 4 | -3.6 | [-12.7, 4.7] | [-15.3, 7.1] |

*Holdout, 138 marks, matched r = 8*

| Anchor − comparator | Clear A:B | Δ pp | 95% | Family 95% | Clear+faint A:B | Δ pp | 95% | Family 95% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D+INP ‖ LF − D+INP+LF | 2 : 1 | 3.6 | [-8.7, 16.0] | [-12.9, 20.0] | 3 : 2 | 1.8 | [-6.1, 10.0] | [-8.5, 12.5] |
| D+INP ‖ LF − INP+E ‖ P+Di | 3 : 1 | 7.1 | [-6.1, 22.2] | [-9.4, 26.9] | 3 : 2 | 1.8 | [-6.0, 10.2] | [-8.3, 12.5] |
| D+INP ‖ LF − P+Di | 6 : 1 | 17.9 | [0.0, 38.5] | [-3.8, 45.0] | 6 : 2 | 7.3 | [-2.0, 17.8] | [-5.0, 21.3] |
| D+INP ‖ LF − E+Di | 5 : 0 | 17.9 | [4.5, 33.3] | [2.9, 38.7] | 5 : 2 | 5.5 | [-3.6, 14.9] | [-6.1, 18.0] |
| D+Di ‖ LF − D+INP+LF | 2 : 3 | -3.6 | [-20.8, 11.8] | [-26.1, 16.0] | 4 : 3 | 1.8 | [-7.8, 11.3] | [-10.6, 14.0] |
| D+Di ‖ LF − INP+E ‖ P+Di | 3 : 3 | 0.0 | [-17.2, 17.6] | [-22.2, 22.7] | 5 : 4 | 1.8 | [-8.9, 12.7] | [-11.9, 15.8] |
| D+Di ‖ LF − P+Di | 4 : 1 | 10.7 | [-3.8, 28.1] | [-7.7, 34.8] | 6 : 2 | 7.3 | [-2.1, 17.7] | [-5.0, 21.2] |
| D+Di ‖ LF − E+Di | 4 : 1 | 10.7 | [-4.2, 26.7] | [-8.0, 31.6] | 5 : 2 | 5.5 | [-3.6, 15.1] | [-6.1, 18.0] |

<a id="s4-p1-q1-deployment-r8"></a>

## Table S4. P1 contrast ladder and Q1 re-fire at the deployment radius

**S4a. P1 transplanted contrast ladder (Ladder-170), 32 marks/MP.** The 85 Wall-85 donors each supply two placements into other strips; the two placements, all five conditions and all methods stay together within the original source block (79 blocks) in each bootstrap draw. One global 1:1 quota merge is used across the 170 placements per condition. κ50 is the contrast where an isotonic fit reaches 85 of 170 targets, with a 95% source-block interval. Half-contrast hits were identical at both radii for all 16 methods; the largest change across the 80 method-condition cells was 2 placements. The full 188-placement queue (all historical candidates before reading) gave the same confirmed counts.

The sham transplants a cut from the source's first repeat, which shows no confirmed defect. Its hits (5-26 of 170 at r = 8) measure what a defect-free cut from another column triggers, a cross-column floor; weak methods also score low on the sham (P: 5) because they fire rarely at all, so the sham is not a specificity ranking.

| Method | κ=0 | 0.25 | 0.5 | 1 | Sham r0 / r8 | κ50 r0 → r8 | κ50 r0 95% | κ50 r8 95% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| D | 0 | 1 | 60 | 145 | 15 / 15 | 0.647 → 0.647 | [0.558, 0.717] | [0.558, 0.717] |
| LF | 1 | 1 | 10 | 115 | 14 / 13 | 0.857 → 0.857 | [0.807, 0.921] | [0.807, 0.921] |
| INP | 2 | 2 | 18 | 133 | 11 / 11 | 0.791 → 0.791 | [0.752, 0.837] | [0.752, 0.837] |
| P | 1 | 2 | 5 | 91 | 7 / 5 | 0.965 → 0.965 | [0.887, unreached] | [0.887, unreached] |
| E | 0 | 0 | 24 | 152 | 13 / 13 | 0.738 → 0.738 | [0.704, 0.770] | [0.704, 0.770] |
| Di | 1 | 3 | 43 | 155 | 21 / 21 | 0.686 → 0.688 | [0.636, 0.726] | [0.637, 0.728] |
| INP+E | 2 | 2 | 36 | 163 | 16 / 16 | 0.693 → 0.693 | [0.655, 0.723] | [0.655, 0.723] |
| P+Di | 0 | 2 | 19 | 143 | 13 / 13 | 0.766 → 0.766 | [0.733, 0.803] | [0.733, 0.803] |
| E+Di | 0 | 1 | 53 | 164 | 19 / 19 | 0.644 → 0.644 | [0.588, 0.685] | [0.588, 0.685] |
| D+INP | 0 | 1 | 73 | 164 | 18 / 18 | 0.566 → 0.566 | [0.486, 0.633] | [0.486, 0.633] |
| D+Di | 0 | 2 | 92 | 161 | 20 / 20 | 0.481 → 0.481 | [0.443, 0.558] | [0.443, 0.558] |
| D+INP+LF | 1 | 2 | 71 | 164 | 26 / 26 | 0.575 → 0.575 | [0.494, 0.638] | [0.494, 0.638] |
| INP+E ‖ P+Di | 1 | 2 | 32 | 161 | 16 / 15 | 0.705 → 0.705 | [0.671, 0.734] | [0.671, 0.734] |
| D ‖ LF | 1 | 1 | 40 | 140 | 13 / 12 | 0.725 → 0.725 | [0.669, 0.781] | [0.669, 0.781] |
| D+INP ‖ LF | 1 | 1 | 52 | 159 | 17 / 16 | 0.653 → 0.654 | [0.592, 0.698] | [0.592, 0.701] |
| D+Di ‖ LF | 1 | 1 | 65 | 159 | 18 / 16 | 0.606 → 0.606 | [0.525, 0.665] | [0.525, 0.665] |

Hit columns are at r = 8; the r = 0 ladder differs only at full contrast for Di (156) and D+INP ‖ LF (160).

*Paired differences at r = 8 (pp, 95% source-block interval; κ50 difference conditional on both curves reaching 50%)*

| Anchor − comparator | Half contrast Δ | Full contrast Δ | κ50 Δ |
|---|---:|---:|---:|
| D+INP ‖ LF − D+INP+LF | -11.2 [-17.6, -5.2] | -2.9 [-5.6, -0.6] | 0.079 [0.037, 0.131] |
| D+INP ‖ LF − INP+E ‖ P+Di | 11.8 [5.2, 19.0] | -1.2 [-4.9, 2.3] | -0.051 [-0.097, -0.017] |
| D+INP ‖ LF − P+Di | 19.4 [10.6, 28.7] | 9.4 [3.0, 16.1] | -0.112 [-0.166, -0.070] |
| D+INP ‖ LF − E+Di | -0.6 [-8.9, 7.9] | -2.9 [-6.2, -0.6] | 0.01 [-0.040, 0.057] |
| D+Di ‖ LF − D+INP+LF | -3.5 [-9.8, 2.4] | -2.9 [-6.8, 0.0] | 0.031 [-0.014, 0.081] |
| D+Di ‖ LF − INP+E ‖ P+Di | 19.4 [11.4, 27.6] | -1.2 [-5.4, 2.4] | -0.099 [-0.167, -0.050] |
| D+Di ‖ LF − P+Di | 27.1 [18.5, 36.2] | 9.4 [3.6, 15.9] | -0.16 [-0.227, -0.111] |
| D+Di ‖ LF − E+Di | 7.1 [0.0, 14.6] | -2.9 [-7.1, 0.6] | -0.038 [-0.096, 0.009] |

**S4b. Q1 one-revolution re-scan with disjoint donors and a wrong-object control (707 pairs).** Each pass first runs a global fixed-cut quota merge with r = 8 suppression across all 1,000 sampled blocks; matching and denominators use the 707 pairs with an eligible wrong-object partner, the next sampled block in the same strip and column rotation. Same and wrong counts are maximum one-to-one matches within 6 px. Corrected = 100 × (same − wrong) / first-pass marks, with a paired-block 95% interval.

| Method | First marks | Same hits | Wrong hits | Same % | Wrong % | Corrected pp | 95% |
|---|---:|---:|---:|---:|---:|---:|---:|
| D | 310 | 137 | 0 | 44.2 | 0.0 | 44.2 | [15.2, 64.8] |
| LF | 291 | 195 | 6 | 67.0 | 2.1 | 64.9 | [59.5, 70.4] |
| INP | 333 | 173 | 64 | 52.0 | 19.2 | 32.7 | [26.4, 39.0] |
| P | 250 | 193 | 68 | 77.2 | 27.2 | 50.0 | [42.0, 58.7] |
| E | 387 | 218 | 77 | 56.3 | 19.9 | 36.4 | [28.7, 44.0] |
| Di | 295 | 205 | 53 | 69.5 | 18.0 | 51.5 | [44.6, 58.4] |
| INP+E | 313 | 189 | 59 | 60.4 | 18.8 | 41.5 | [34.3, 49.0] |
| P+Di | 281 | 225 | 65 | 80.1 | 23.1 | 56.9 | [49.6, 64.9] |
| E+Di | 310 | 237 | 42 | 76.5 | 13.5 | 62.9 | [56.0, 69.5] |
| D+INP | 345 | 187 | 5 | 54.2 | 1.4 | 52.8 | [40.1, 62.9] |
| D+Di | 359 | 243 | 1 | 67.7 | 0.3 | 67.4 | [59.3, 72.5] |
| D+INP+LF | 308 | 210 | 1 | 68.2 | 0.3 | 67.9 | [60.1, 74.0] |
| INP+E ‖ P+Di | 251 | 188 | 33 | 74.9 | 13.1 | 61.8 | [54.5, 69.0] |
| D ‖ LF | 332 | 211 | 5 | 63.6 | 1.5 | 62.0 | [45.3, 72.4] |
| D+INP ‖ LF | 314 | 209 | 5 | 66.6 | 1.6 | 65.0 | [58.1, 70.4] |
| D+Di ‖ LF | 332 | 235 | 6 | 70.8 | 1.8 | 69.0 | [62.9, 73.4] |

*Corrected differences at r = 8.* The pair bootstrap holds the wrong-partner assignment fixed; the rotation-group bootstrap resamples whole strip/column rotation groups (280) to keep partner dependence.

| Anchor − comparator | Δ pp | 707-pair 95% | Rotation-group 95% |
|---|---:|---:|---:|
| D+INP ‖ LF − D+INP+LF | -2.9 | [-9.0, 3.6] | [-9.0, 3.9] |
| D+INP ‖ LF − INP+E ‖ P+Di | 3.2 | [-5.1, 10.9] | [-6.2, 11.6] |
| D+INP ‖ LF − P+Di | 8.0 | [-1.6, 16.5] | [-3.0, 17.5] |
| D+INP ‖ LF − E+Di | 2.1 | [-6.7, 10.1] | [-7.2, 10.3] |
| D+Di ‖ LF − D+INP+LF | 1.1 | [-5.3, 8.2] | [-5.5, 9.0] |
| D+Di ‖ LF − INP+E ‖ P+Di | 7.2 | [-1.1, 15.1] | [-2.1, 15.8] |
| D+Di ‖ LF − P+Di | 12.0 | [2.9, 19.8] | [1.6, 21.0] |
| D+Di ‖ LF − E+Di | 6.1 | [-2.0, 13.5] | [-2.5, 13.9] |

*Archived exact-coordinate (r = 0) Q1 and Q2, 13 methods.* Same and wrong with 95% block-bootstrap intervals; ΔR from exact counts. Q2 ρ_sharp: sharp/soft column-quintile mark-density ratio on 3,257 unique (strip, block ordinal) keys and on 1,000 random blocks; Q2 is a workload description and is not ranked. D+Di, D+Di ‖ LF and D+INP+LF were not archived for this protocol.

| Method | Marks | Same % | Wrong % | ΔR pp | Q2 pooled | Q2 random |
|---|---:|---:|---:|---:|---:|---:|
| D | 362 | 48.3 [14.7, 68.5] | 0 [0.0, 0.0] | 48.3 | 1.74 [0.65, 4.22] | 2.54 [0.59, 7.07] |
| LF | 305 | 66.9 [61.2, 72.4] | 2 [0.6, 3.6] | 64.9 | 1.17 [0.98, 1.39] | 1.01 [0.70, 1.47] |
| D ‖ LF | 381 | 65.9 [46.5, 76.4] | 1.3 [0.3, 3.5] | 64.6 | 1.61 [0.88, 3.03] | 1.03 [0.65, 1.61] |
| D+INP | 375 | 57.1 [41.7, 67.8] | 1.3 [0.3, 3.1] | 55.7 | 2.24 [1.52, 3.45] | 1.81 [1.22, 2.71] |
| D+INP ‖ LF | 342 | 67.8 [59.7, 74.5] | 1.5 [0.3, 3.1] | 66.4 | 1.54 [1.20, 2.06] | 1.19 [0.82, 1.80] |
| INP | 345 | 51 [45.7, 56.3] | 19.7 [15.6, 24.1] | 31.3 | 1.93 [1.62, 2.29] | 2.29 [1.64, 3.24] |
| P | 285 | 74.7 [69.6, 80.0] | 28.1 [20.3, 34.9] | 46.7 | 1.53 [1.21, 2.01] | 1.34 [0.80, 2.25] |
| E | 388 | 56.4 [50.3, 62.4] | 19.8 [15.5, 24.3] | 36.6 | 1.58 [1.33, 1.88] | 1.66 [1.17, 2.46] |
| Di | 314 | 67.8 [62.3, 73.4] | 18.5 [13.4, 23.5] | 49.4 | 1.96 [1.63, 2.37] | 1.82 [1.28, 2.70] |
| INP+E | 321 | 59.8 [54.5, 65.2] | 19.0 [13.9, 23.9] | 40.8 | 2.44 [2.03, 2.93] | 2.57 [1.81, 3.71] |
| P+Di | 308 | 77.6 [73.2, 82.2] | 23.7 [17.8, 29.5] | 53.9 | 1.68 [1.38, 2.05] | 1.64 [1.10, 2.54] |
| E+Di | 318 | 76.4 [71.8, 81.2] | 14.8 [9.9, 19.5] | 61.6 | 2.15 [1.79, 2.61] | 2.21 [1.58, 3.19] |
| INP+E ‖ P+Di | 303 | 73.6 [68.2, 78.6] | 14.9 [9.3, 20.6] | 58.7 | 1.85 [1.52, 2.27] | 1.76 [1.20, 2.66] |

*Per-position standardization of the learned scores (archived r = 0 protocol, strict one-to-one Q1).* The 1,024 calibration blocks touch only 563 of the 765 column groups (1.82 blocks per covered group), too few for per-column calibration, so each learned score was standardized per position over the whole roll. Raw → standardized.

| Method | Wrong-object % | ΔR pp |
|---|---:|---:|
| INP | 19.7 → 44.4 | 31.3 → 25.8 |
| P | 28.1 → 40.5 | 46.7 → 19.7 |
| E | 19.8 → 19.8 | 36.6 → 55.7 |
| Di | 18.5 → 32.1 | 49.4 → 43.6 |
| P+Di | 23.7 → 39.7 | 53.9 → 35.6 |
| E+Di | 14.8 → 17.2 | 61.6 → 62.6 |
| INP+E | 19.0 → 32.6 | 40.8 → 41.4 |
| INP+E ‖ P+Di | 14.9 → 18.1 | 58.7 → 49.2 |

*Shared versus disjoint donors (archived r = 0).* When the two captures share repeat donors, D re-fires 86.9% of its marks on the same block over all 1,000 pairs and 90.9% over the 707 pairs; with physically disjoint donors the same-block rate falls to 39.5% and 48.3%. Reference-based scores need disjoint donors, and the wrong-object rate, not R_same, separates surface-locked from coordinate-locked marks.

<a id="s5-reader2-sensitivity"></a>

## Table S5. Inter-rater agreement and second-reader sensitivity

The cross-read comprises 50 touch and 50 wall items, sampled for disagreement and control coverage. Rows are the primary reader (R1), columns the second reader (R2). Touch codes: 0 normal, 1 clear block-touching defect, 2 faint or ambiguous touching mark, 3 bare metal only (not used by either reader on these items).

*Touch, four-class: n = 50, agreement 86.0%, Cohen's κ = 0.729*

|  | R2 = 0 | R2 = 1 | R2 = 2 |
|---|---:|---:|---:|
| R1 = 0 | 31 | 0 | 1 |
| R1 = 1 | 1 | 6 | 1 |
| R1 = 2 | 1 | 3 | 6 |

*Touch, clear versus not: n = 50, agreement 90.0%, Cohen's κ = 0.646*

|  | R2 = 0 | R2 = 1 |
|---|---:|---:|
| R1 = 0 | 39 | 3 |
| R1 = 1 | 2 | 6 |

*Wall, positive versus not: n = 50, agreement 84.0%, Cohen's κ = 0.677*

|  | R2 = 0 | R2 = 1 |
|---|---:|---:|
| R1 = 0 | 18 | 2 |
| R1 = 1 | 6 | 24 |

*Combined binary (touch clear + wall): n = 100, agreement 87.0%, Cohen's κ = 0.720*

|  | R2 = 0 | R2 = 1 |
|---|---:|---:|
| R1 = 0 | 57 | 5 |
| R1 = 1 | 8 | 30 |

The combined κ = 0.720 pools two item sets with very different prevalence: R1 called 16% of the touch items clear (8 of 50) and 60% of the wall items positive (30 of 50). Pooling mixes these base rates, so the combined value is not the agreement of a single task; the per-panel κ values above measure agreement on each task. Intra-rater: touch four-class κ = 0.863 (n = 30 hidden duplicates), touch clear κ = 0.889, wall κ = 1.000 (n = 10).

**Cross-read sensitivity.** Each reader's positives alone form the list matched for that panel (touch clear: R1 8, R2 9; clear or faint: R1 18, R2 17; wall: R1 30, R2 26). Marks come from the full first-sample methods at r = 8. The 138- and 243-mark budgets apply to the whole block populations, never to the 50-item subsample.

*Fixed cut, 32 marks/MP*

| Method | R1 touch clear | R2 touch clear | R1 clear+faint | R2 clear+faint | R1 wall | R2 wall |
|---|---:|---:|---:|---:|---:|---:|
| D | 3/8 | 2/9 | 5/18 | 4/17 | 21/30 | 19/26 |
| LF | 6/8 | 9/9 | 14/18 | 15/17 | 18/30 | 18/26 |
| INP | 3/8 | 3/9 | 5/18 | 4/17 | 20/30 | 18/26 |
| P | 6/8 | 7/9 | 11/18 | 11/17 | 15/30 | 15/26 |
| E | 4/8 | 4/9 | 7/18 | 5/17 | 21/30 | 19/26 |
| Di | 5/8 | 8/9 | 10/18 | 9/17 | 23/30 | 23/26 |
| INP+E | 3/8 | 4/9 | 6/18 | 5/17 | 24/30 | 24/26 |
| P+Di | 6/8 | 9/9 | 14/18 | 13/17 | 20/30 | 20/26 |
| E+Di | 3/8 | 5/9 | 8/18 | 7/17 | 26/30 | 25/26 |
| D+INP | 4/8 | 3/9 | 6/18 | 5/17 | 27/30 | 23/26 |
| D+Di | 3/8 | 3/9 | 6/18 | 5/17 | 25/30 | 22/26 |
| D+INP+LF | 5/8 | 5/9 | 8/18 | 7/17 | 25/30 | 24/26 |
| INP+E ‖ P+Di | 6/8 | 9/9 | 12/18 | 11/17 | 23/30 | 22/26 |
| D ‖ LF | 7/8 | 9/9 | 14/18 | 13/17 | 20/30 | 18/26 |
| D+INP ‖ LF | 6/8 | 9/9 | 13/18 | 12/17 | 26/30 | 24/26 |
| D+Di ‖ LF | 7/8 | 9/9 | 14/18 | 13/17 | 24/30 | 22/26 |

*Exact 138 marks*

| Method | R1 touch clear | R2 touch clear | R1 clear+faint | R2 clear+faint | R1 wall | R2 wall |
|---|---:|---:|---:|---:|---:|---:|
| D | 1/8 | 1/9 | 3/18 | 2/17 | 18/30 | 17/26 |
| LF | 5/8 | 8/9 | 10/18 | 10/17 | 8/30 | 8/26 |
| INP | 3/8 | 3/9 | 4/18 | 3/17 | 15/30 | 14/26 |
| P | 4/8 | 5/9 | 7/18 | 7/17 | 5/30 | 5/26 |
| E | 2/8 | 3/9 | 5/18 | 4/17 | 17/30 | 17/26 |
| Di | 3/8 | 5/9 | 7/18 | 6/17 | 18/30 | 17/26 |
| INP+E | 3/8 | 4/9 | 6/18 | 5/17 | 20/30 | 20/26 |
| P+Di | 3/8 | 5/9 | 7/18 | 7/17 | 15/30 | 15/26 |
| E+Di | 2/8 | 4/9 | 6/18 | 5/17 | 21/30 | 21/26 |
| D+INP | 2/8 | 2/9 | 4/18 | 3/17 | 23/30 | 21/26 |
| D+Di | 2/8 | 3/9 | 5/18 | 4/17 | 23/30 | 20/26 |
| D+INP+LF | 3/8 | 3/9 | 5/18 | 4/17 | 21/30 | 21/26 |
| INP+E ‖ P+Di | 3/8 | 5/9 | 8/18 | 7/17 | 15/30 | 15/26 |
| D ‖ LF | 2/8 | 5/9 | 8/18 | 7/17 | 15/30 | 15/26 |
| D+INP ‖ LF | 3/8 | 6/9 | 9/18 | 8/17 | 18/30 | 18/26 |
| D+Di ‖ LF | 2/8 | 5/9 | 8/18 | 7/17 | 19/30 | 18/26 |

**Substitution.** R2's labels replace R1's on the cross-read overlap and the full panels are rescored (r = 8).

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

On substitution, D+INP ‖ LF stayed first on fresh clear sites at the fixed cut (30 of 34) and on holdout clear sites at 138 marks (17 of 26), and tied for first at 243 fresh marks (29 of 34). Neither proposed queue led every reader definition and workload.

<a id="s6-matched-boundary-timing"></a>

## Table S6. Timing boundaries and matched 20-block timing

Companion to Table VII. The archived map timer runs on 64 registered blocks (median of three runs over 62 columns) and ends at a calibrated score map. The archived full timer runs on 20 different blocks, starting from a decoded, prelocalized strip in memory and ending at distinct exact coordinates (r = 0); it includes registration of the six repeats, scoring and peak extraction. Because the two protocols use different blocks, subtracting the D map mean from the D full mean does not identify a registration time, and the earlier estimate of about 39 ms for registration is retired.

| Method | Archived 64-block map (ms) | Archived 20-block full (ms) |
|---|---:|---:|
| D | 0.898 | 39.937 |
| LF | — | 51.861 |
| INP | 87.392 | 86.42 |
| P | 17.545 | — |
| E | 81.159 | — |
| Di | 121.204 | — |
| D ‖ LF | — | 86.097 |
| D+INP ‖ LF | — | 169.886 |

**Matched same-20-block timing at r = 8.** The new run reused the same 20 strip rows and timed each method directly to a globally sorted, pooled r = 8 mark list on one NVIDIA GeForce RTX 5060 (8 GB), batch 1, warm models, no optimizer updates. Dinomaly processed its eight tiles one at a time to fit GPU memory, whereas the archived map timer processed them together, so its numbers describe a constrained-memory implementation. Each configuration ran once on these 20 blocks; the timings describe this host and implementation and do not establish a model-independent speed ranking. Not measured directly: INP+E, D+INP+LF, INP+E ‖ P+Di (running several large backbones together exceeded the available memory).

| Method | Full ms/block | Registration | Scores | 9×9 peaks | Global sort/merge | Marks |
|---|---:|---:|---:|---:|---:|---:|
| D | 42.8 | 9.0 | 33.6 | 0.23 | 0.007 | 9 |
| LF | 61.0 | 8.2 | 52.6 | 0.23 | 0.006 | 14 |
| D ‖ LF | 84.5 | 7.2 | 77.1 | 0.26 | 0.007 | 13 |
| INP | 83.7 | 1.2 | 82.3 | 0.19 | 0.007 | 22 |
| D+INP | 115.4 | 7.1 | 108.0 | 0.17 | 0.005 | 11 |
| D+INP ‖ LF | 167.1 | 7.4 | 159.3 | 0.25 | 0.009 | 14 |
| P | 24.5 | 1.2 | 23.2 | 0.16 | 0.006 | 14 |
| E | 92.8 | 1.2 | 91.4 | 0.17 | 0.006 | 9 |
| Di | 189.7 | 1.2 | 188.3 | 0.17 | 0.008 | 13 |
| P+Di | 207.3 | 1.2 | 206.0 | 0.17 | 0.007 | 17 |
| E+Di | 281.4 | 1.2 | 280.0 | 0.18 | 0.007 | 19 |
| D+Di | 226.6 | 7.3 | 219.0 | 0.19 | 0.010 | 14 |
| D+Di ‖ LF | 277.1 | 8.3 | 268.5 | 0.31 | 0.010 | 12 |

D took 42.8 ms per block, of which 9.0 ms was registration and 33.6 ms score computation including the CPU empirical-tail transforms. Block-center discovery is outside every timer: the whole-band preprocessing log records 55 s for one band (PNG decode, connected components, moments and array output; 8,678 candidate components, 2,709 retained blocks), about 20.3 ms per retained block when amortized.

<a id="s7-public-tail-summation"></a>

## Table S7. Public-dataset check of tail-score summation

Mirror of Table VIII. Scope: **pixel-scale tail summation (D_pub+INP) only**. AITEX, LangFabric and MVTec AD grid have no sensor-column bank, LF or two-regime site lists, so they do not test the dual-queue split. D_pub is a repeat-residual analogue of D built from in-image lattice translations without a sensor-column bank or per-site MAD; P_4x is PatchCore with fourfold input; DoG is a difference-of-Gaussians point filter (σ = 1 and 3 px). One cut per dataset and method is fitted on pooled normal calibration images at 32 marks/MP; a component counts as found when a retained peak lies inside its 8-connected annotation. MVTec AD grid is a development benchmark.

*Calibrated cut: components found (realized marks/MP on normal test images)*

| Dataset | D_pub | P_4x | INP | DoG | D_pub+INP | P_4x+INP | DoG+INP |
|---|---:|---:|---:|---:|---:|---:|---:|
| AITEX (94) | 46 (34.2) | 59 (53.8) | 40 (43.9) | 28 (33.1) | 72 (40.8) | 67 (53.7) | 56 (32.4) |
| LangFabric (1,098) | 493 (32.6) | 696 (39.5) | 882 (42.6) | 413 (59.7) | 997 (39.0) | 989 (47.1) | 966 (52.9) |
| MVTec AD grid (170) | 154 (146.4) | 139 (40.1) | 131 (86.2) | 79 (91.1) | 164 (191.8) | 167 (78.6) | 164 (169.5) |

*Paired recall differences of D_pub+INP (pp, 95% interval from 1,000 within-type image resamples) and common realized-rate caps (found at ≤32 / ≤16 marks/MP)*

| Dataset | minus P_4x+INP | minus DoG+INP | D_pub+INP cap | P_4x+INP cap | DoG+INP cap |
|---|---:|---:|---:|---:|---:|
| AITEX | +5.3 [-4.4, 15.2] | +17.0 [7.5, 25.6] | 71 / 66 | 60 / 52 | 55 / 48 |
| LangFabric | +0.7 [-0.7, 2.1] | +2.8 [1.1, 4.6] | 981 / 925 | 965 / 908 | 936 / 900 |
| MVTec AD grid | -1.8 [-5.0, 1.9] | +0.0 [-3.5, 5.1] | 164 / 164 | 164 / 161 | 162 / 154 |

Caps are reported for the three summed configurations, as in Table VIII. Discrete thresholds realize at most the cap (on grid, 12.44-15.49 marks/MP under the 16 cap). On AITEX the best split of the same two scores into two queues, D_pub ‖ INP, found 63 components at 41.5 marks/MP against 72 at 40.8 for the sum, as expected when both scores respond to the same small defects. On grid, calibrated on five normal images, D_pub+INP realized 191.8 marks/MP on normal test images, six times the budget, so realized workload must be reported with every calibrated cut.

LangFabric: Y.-Q. Ni et al., *Sci. Data*, 2026, doi: [10.1038/s41597-026-08651-9](https://doi.org/10.1038/s41597-026-08651-9).
