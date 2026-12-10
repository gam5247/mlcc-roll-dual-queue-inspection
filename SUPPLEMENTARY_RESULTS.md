# Supplementary Results (Tables S1–S14)

Companion tables for the IEEE Access manuscript *Dual-Queue Same-Scan Inspection With Self-Overlap Qualification for Line-Scanned MLCC Gravure Rolls*. Every count below was produced from frozen score maps and exported human decisions; the same numbers are available in [figures/supplementary_data.json](figures/supplementary_data.json). Production scans are proprietary and are not part of this repository.

Method keys: D pixel residual, LF local feature reference, INP INP-Former, P PatchCore with threefold input, E EfficientAD-S, Di Dinomaly. A plus sign sums tail scores (Eq. 8); the double bar ‖ splits one review budget into two queues (Eq. 9). r = 8 is the unified deployment merge: every method keeps its frozen peak threshold, and its marks are merged greedily so that no two marks in a block lie within a closed Euclidean ball of 8 px. Fixed cuts are not refilled; equal-workload lists refill from the full ranked stream. r = 0 merges exact coordinates and is kept for provenance. Evaluation sets follow Table III of the manuscript (see the quick reference in [README.md](README.md)).

| Table | Content |
|---|---|
| [S1](#s1-table-v-r0-and-ksweep) | Unified r = 8 detection metrics of all 16 methods (8, 16 and 32 marks/MP, Exact 138, K = 243-486, holdout site weighting) and archived r = 0 rows |
| [S2](#s2-fresh28-vs-wall85) | Wall-85 (full roll and holdout), Fresh-28 and Wall-113 at 8, 16 and 32 marks/MP |
| [S3](#s3-matched-r8-and-k243-pairs) | Matched r = 8 cells and paired equal-workload comparisons at r = 8 and r = 0 |
| [S4](#s4-p1-q1-deployment-r8) | P1 contrast ladder, Q1 re-fire and Q2 (including D+Di ‖ LF) at r = 8, archived r = 0, per-position control |
| [S5](#s5-reader2-sensitivity) | Inter-rater agreement and second-reader sensitivity |
| [S6](#s6-matched-boundary-timing) | Synchronized three-run 20-block timing of 13 configurations and archived timing boundaries |
| [S7](#s7-public-tail-summation) | Public-dataset check of pixel-scale tail summation |
| [S8](#s8-repeat-differenced-and-bank-ablations) | Same-column repeat differencing of the learned detectors (Q1, P1) and bank ablations of LF and D |
| [S9](#s9-mad-and-paired) | MAD support, deployment ranks and paired differences |
| [S10](#s10-nomination) | Provenance of the 28 fresh wall sites |
| [S11](#s11-failure-modes) | Failure modes and calibration alarm concentration |
| [S12](#s12-model-fits-and-q1) | Three-seed replication, guarded re-fire and repeat-differenced controls |
| [S13](#s13-design) | Design provenance, block overlap and comparator schedules |
| [S14](#s14-training-free) | Training-free competitors on re-scans, transplants and natural scratches |

<a id="s1-table-v-r0-and-ksweep"></a>

## Table S1. Unified r = 8 detection metrics, equal-workload sweep, site weighting and archived r = 0 rows

Full valid MAD support ranges from 238 to 267 blocks per group (median 266). Direct overlap with read or evaluation blocks accounts for at most 1.9% or 3.4% of a group, respectively. Table S9 reports the effect of removing both the blocks and their six-repeat inputs.

**S1a. Unified deployment merge (r = 8), all 16 methods.** Each cell gives marks / clear touching / clear-or-faint touching / wall hits. First sample and holdout: 284 read blocks, denominators 28 / 55 / 85. Fresh sample: marks on all 1,000 fresh blocks and labels on the 124 read blocks, denominators 31 / 92 / 28 (Fresh-31, its clear-or-faint sites and Fresh-28). Exact 138 places exactly 138 marks; the holdout pools 36, 52 and 50 independently allocated marks from its three folds. Each mark is assigned in rank order to the nearest unclaimed verified positive within 8 px.

*First sample, full-roll models and cuts*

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

*Strip holdout, fold-specific models and cuts*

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

*Fresh sample, full-roll models and cuts*

| Method | 8 marks/MP | 16 marks/MP | 32 marks/MP |
|---|---:|---:|---:|
| D | 50 / 7 / 17 / 8 | 100 / 8 / 22 / 11 | 284 / 12 / 28 / 15 |
| LF | 93 / 11 / 25 / 5 | 187 / 15 / 34 / 6 | 420 / 21 / 51 / 11 |
| INP | 106 / 7 / 14 / 3 | 246 / 11 / 26 / 9 | 444 / 12 / 33 / 10 |
| P | 76 / 10 / 16 / 2 | 166 / 11 / 25 / 4 | 334 / 13 / 33 / 7 |
| E | 122 / 10 / 25 / 12 | 241 / 11 / 29 / 14 | 448 / 13 / 36 / 16 |
| Di | 95 / 12 / 31 / 9 | 216 / 20 / 50 / 15 | 403 / 25 / 62 / 19 |
| INP+E | 99 / 11 / 28 / 12 | 218 / 13 / 31 / 14 | 412 / 15 / 42 / 16 |
| P+Di | 88 / 15 / 27 / 5 | 182 / 16 / 45 / 11 | 395 / 20 / 62 / 13 |
| E+Di | 107 / 13 / 33 / 14 | 212 / 19 / 47 / 18 | 436 / 22 / 61 / 19 |
| D+INP | 108 / 15 / 31 / 13 | 188 / 15 / 33 / 14 | 369 / 16 / 39 / 17 |
| D+Di | 102 / 14 / 30 / 15 | 185 / 18 / 40 / 17 | 336 / 20 / 49 / 21 |
| D+INP+LF | 111 / 17 / 36 / 13 | 186 / 20 / 46 / 15 | 358 / 24 / 52 / 16 |
| INP+E ‖ P+Di | 79 / 16 / 30 / 10 | 166 / 21 / 45 / 12 | 337 / 23 / 58 / 15 |
| D ‖ LF | 77 / 14 / 26 / 8 | 140 / 17 / 39 / 11 | 278 / 21 / 52 / 15 |
| D+INP ‖ LF | 100 / 18 / 35 / 11 | 196 / 24 / 52 / 15 | 360 / 27 / 62 / 17 |
| D+Di ‖ LF | 95 / 15 / 33 / 11 | 186 / 23 / 50 / 16 | 336 / 26 / 61 / 19 |

**S1b. Fresh sample at exact mark counts K.** All 1,000 fresh blocks receive exactly K marks (K = 243 is 16 marks/MP and 486 the nominal 32 marks/MP); the 124 read blocks supply the 31 clear and 92 clear-or-faint touching defects and the 28 Fresh-28 wall defects. Touching cells give r = 0 / unified r = 8.

*Touching defects hit (clear, of 31)*

| Method | K=243 | K=289 | K=375 | K=400 | K=413 | K=440 | K=486 |
|---|---:|---:|---:|---:|---:|---:|---:|
| D | 11 / 11 | 12 / 12 | 13 / 13 | 13 / 13 | 13 / 13 | 13 / 13 | 13 / 13 |
| LF | 15 / 15 | 18 / 18 | 19 / 20 | 21 / 21 | 21 / 21 | 21 / 21 | 21 / 21 |
| INP | 11 / 11 | 11 / 11 | 12 / 12 | 12 / 12 | 12 / 12 | 12 / 12 | 12 / 12 |
| P | 13 / 13 | 13 / 13 | 13 / 14 | 13 / 16 | 14 / 16 | 16 / 17 | 17 / 17 |
| E | 11 / 11 | 11 / 11 | 12 / 12 | 13 / 13 | 13 / 13 | 13 / 13 | 14 / 14 |
| Di | 20 / 20 | 23 / 23 | 24 / 24 | 25 / 25 | 25 / 25 | 25 / 26 | 26 / 26 |
| INP+E | 13 / 14 | 14 / 14 | 14 / 14 | 15 / 15 | 15 / 15 | 15 / 15 | 16 / 16 |
| P+Di | 18 / 18 | 19 / 19 | 20 / 20 | 20 / 20 | 20 / 20 | 20 / 22 | 23 / 23 |
| E+Di | 20 / 20 | 20 / 20 | 21 / 21 | 22 / 22 | 22 / 22 | 22 / 22 | 22 / 22 |
| D+INP | 16 / 16 | 17 / 16 | 17 / 16 | 17 / 16 | 17 / 16 | 17 / 16 | 17 / 16 |
| D+Di | 19 / 20 | 20 / 20 | 20 / 20 | 20 / 20 | 20 / 20 | 20 / 20 | 22 / 21 |
| D+INP+LF | 22 / 21 | 24 / 23 | 25 / 24 | 25 / 24 | 25 / 24 | 25 / 25 | 26 / 25 |
| INP+E ‖ P+Di | 23 / 23 | 23 / 23 | 23 / 24 | 23 / 25 | 23 / 26 | 24 / 26 | 26 / 26 |
| D ‖ LF | 20 / 21 | 23 / 23 | 23 / 23 | 23 / 23 | 23 / 24 | 24 / 24 | 24 / 25 |
| D+INP ‖ LF | 26 / 26 | 27 / 27 | 27 / 27 | 27 / 27 | 27 / 27 | 27 / 27 | 27 / 28 |
| D+Di ‖ LF | 25 / 26 | 26 / 26 | 27 / 27 | 28 / 27 | 28 / 27 | 28 / 27 | 28 / 28 |

*Touching defects hit (clear or faint, of 92)*

| Method | K=243 | K=289 | K=375 | K=400 | K=413 | K=440 | K=486 |
|---|---:|---:|---:|---:|---:|---:|---:|
| D | 27 / 27 | 28 / 28 | 29 / 29 | 29 / 30 | 29 / 30 | 30 / 30 | 30 / 30 |
| LF | 37 / 37 | 41 / 41 | 47 / 48 | 49 / 49 | 49 / 50 | 53 / 53 | 53 / 54 |
| INP | 25 / 26 | 29 / 30 | 31 / 32 | 33 / 33 | 33 / 33 | 33 / 33 | 33 / 33 |
| P | 28 / 29 | 31 / 32 | 33 / 36 | 35 / 40 | 37 / 40 | 40 / 43 | 43 / 45 |
| E | 29 / 29 | 30 / 30 | 34 / 34 | 35 / 35 | 35 / 35 | 36 / 36 | 38 / 38 |
| Di | 52 / 53 | 56 / 56 | 60 / 60 | 61 / 62 | 61 / 63 | 64 / 66 | 68 / 68 |
| INP+E | 36 / 37 | 37 / 37 | 41 / 41 | 42 / 42 | 42 / 42 | 42 / 42 | 44 / 44 |
| P+Di | 50 / 50 | 54 / 54 | 59 / 60 | 62 / 62 | 62 / 63 | 63 / 65 | 66 / 67 |
| E+Di | 50 / 50 | 53 / 53 | 59 / 59 | 60 / 61 | 61 / 61 | 61 / 61 | 61 / 61 |
| D+INP | 37 / 37 | 38 / 37 | 40 / 39 | 40 / 39 | 40 / 39 | 41 / 41 | 44 / 43 |
| D+Di | 44 / 45 | 46 / 47 | 49 / 49 | 49 / 49 | 49 / 50 | 52 / 52 | 54 / 53 |
| D+INP+LF | 49 / 48 | 51 / 50 | 53 / 53 | 54 / 54 | 55 / 54 | 55 / 56 | 60 / 59 |
| INP+E ‖ P+Di | 51 / 54 | 54 / 56 | 58 / 61 | 58 / 65 | 59 / 66 | 60 / 66 | 65 / 67 |
| D ‖ LF | 48 / 50 | 52 / 52 | 56 / 56 | 56 / 57 | 56 / 58 | 58 / 58 | 58 / 60 |
| D+INP ‖ LF | 57 / 58 | 59 / 59 | 62 / 63 | 63 / 64 | 63 / 64 | 64 / 65 | 65 / 67 |
| D+Di ‖ LF | 55 / 57 | 58 / 58 | 62 / 63 | 63 / 63 | 64 / 63 | 64 / 63 | 64 / 65 |

*Fresh-28 wall defects hit (of 28), unified r = 8*

| Method | K=243 | K=289 | K=375 | K=400 | K=413 | K=440 | K=486 |
|---|---:|---:|---:|---:|---:|---:|---:|
| D | 13 | 15 | 15 | 15 | 16 | 17 | 17 |
| LF | 8 | 9 | 10 | 10 | 10 | 11 | 11 |
| INP | 9 | 9 | 10 | 10 | 10 | 10 | 10 |
| P | 4 | 6 | 7 | 7 | 7 | 7 | 7 |
| E | 14 | 15 | 15 | 16 | 16 | 16 | 16 |
| Di | 15 | 16 | 18 | 19 | 19 | 19 | 19 |
| INP+E | 15 | 16 | 16 | 16 | 16 | 16 | 17 |
| P+Di | 11 | 12 | 13 | 13 | 13 | 13 | 13 |
| E+Di | 18 | 19 | 19 | 19 | 19 | 19 | 21 |
| D+INP | 16 | 16 | 17 | 17 | 18 | 18 | 19 |
| D+Di | 19 | 21 | 21 | 21 | 21 | 23 | 23 |
| D+INP+LF | 16 | 16 | 16 | 17 | 17 | 17 | 18 |
| INP+E ‖ P+Di | 14 | 14 | 15 | 15 | 16 | 17 | 17 |
| D ‖ LF | 15 | 16 | 17 | 17 | 17 | 17 | 18 |
| D+INP ‖ LF | 17 | 17 | 18 | 18 | 18 | 18 | 19 |
| D+Di ‖ LF | 18 | 18 | 19 | 19 | 19 | 21 | 22 |

**S1c. Holdout site-weighted recall at 32 marks/MP and pooled Wall-113 (unified r = 8).** In each fold the marks are first matched to the full candidate frame; sampled positives are weighted by inverse inclusion probability, and recall is the ratio of the Horvitz-Thompson numerator and denominator. The values estimate recovery across the candidate frame. Wall-113 adds the holdout Wall-85 and Fresh-28 hits at 32 marks/MP (Table S2a).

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

**S1d. Archived exact-coordinate (r = 0) dual-queue rows.** The four dual queues with exact-coordinate merging, in the column layout of the earlier Table V. Single detectors and tail sums at r = 0 appear in Tables S1e, S1f and S3.

| Method | Touch-28 @8 | Touch-28 @32 | Wall-85 @8 | Wall-85 @32 | Marks (284) | Exact 138 T | Exact 138 W | Holdout T | Holdout W | Fresh-31 @32 | Fresh marks | Fresh K=243 | Wall-113 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| INP+E ‖ P+Di | 18 | 24 | 66 | 78 | 489 | 11 | 46 | 24 | 75 | 23 | 400 | 23 | 90 |
| D ‖ LF | 19 | 23 | 52 | 67 | 464 | 14 | 38 | 23 | 65 | 21 | 289 | 20 | 80 |
| D+INP ‖ LF | 22 | 24 | 72 | 80 | 481 | 15 | 49 | 24 | 78 | 27 | 375 | 26 | 95 |
| D+Di ‖ LF | 20 | 26 | 62 | 77 | 466 | 13 | 39 | 26 | 77 | 27 | 370 | 25 | 96 |

**S1e. Holdout Exact 138, all 16 methods.** Strip holdout with fold-specific learned models and cuts; the three folds pool 36, 52 and 50 marks (138). Each cell gives r = 0 / unified r = 8.

| Method | Touch clear /28 | Touch clear+faint /55 | Wall /85 |
|---|---:|---:|---:|
| D | 8 / 8 | 10 / 11 | 53 / 54 |
| LF | 15 / 14 | 19 / 18 | 15 / 15 |
| INP | 11 / 11 | 14 / 14 | 54 / 54 |
| P | 12 / 13 | 17 / 18 | 16 / 17 |
| E | 11 / 11 | 16 / 16 | 56 / 56 |
| Di | 12 / 12 | 19 / 19 | 50 / 51 |
| INP+E | 13 / 13 | 20 / 20 | 64 / 64 |
| P+Di | 12 / 12 | 16 / 16 | 32 / 32 |
| E+Di | 13 / 12 | 18 / 17 | 59 / 59 |
| D+INP | 15 / 15 | 18 / 18 | 66 / 67 |
| D+Di | 13 / 12 | 17 / 16 | 61 / 63 |
| D+INP+LF | 16 / 16 | 18 / 19 | 60 / 61 |
| INP+E ‖ P+Di | 12 / 15 | 16 / 19 | 46 / 52 |
| D ‖ LF | 13 / 13 | 16 / 16 | 40 / 40 |
| D+INP ‖ LF | 15 / 17 | 18 / 20 | 46 / 48 |
| D+Di ‖ LF | 13 / 15 | 16 / 20 | 39 / 44 |

**S1f. Clear-or-faint touching defects at fixed cuts.** First sample: 55 clear-or-faint sites on the 284 read blocks (28 clear). Fresh sample: 92 on the 124 read blocks (31 clear). Each cell gives r = 0 / unified r = 8.

| Method | First @8 /55 | First @32 /55 | Holdout @32 /55 | Fresh @32 /92 |
|---|---:|---:|---:|---:|
| D | 10 / 10 | 15 / 15 | 16 / 16 | 28 / 28 |
| LF | 24 / 23 | 38 / 37 | 36 / 35 | 51 / 51 |
| INP | 10 / 10 | 23 / 23 | 24 / 24 | 33 / 33 |
| P | 20 / 19 | 32 / 31 | 29 / 28 | 33 / 33 |
| E | 14 / 14 | 23 / 23 | 24 / 24 | 36 / 36 |
| Di | 24 / 24 | 35 / 35 | 36 / 35 | 62 / 62 |
| INP+E | 23 / 23 | 30 / 30 | 32 / 32 | 42 / 42 |
| P+Di | 24 / 23 | 34 / 33 | 33 / 32 | 62 / 62 |
| E+Di | 21 / 20 | 38 / 37 | 37 / 36 | 61 / 61 |
| D+INP | 20 / 20 | 26 / 26 | 31 / 31 | 40 / 39 |
| D+Di | 20 / 20 | 31 / 31 | 32 / 31 | 49 / 49 |
| D+INP+LF | 22 / 22 | 32 / 32 | 35 / 35 | 53 / 52 |
| INP+E ‖ P+Di | 24 / 22 | 37 / 35 | 37 / 37 | 58 / 58 |
| D ‖ LF | 26 / 25 | 34 / 33 | 34 / 33 | 52 / 52 |
| D+INP ‖ LF | 30 / 29 | 39 / 37 | 38 / 36 | 62 / 62 |
| D+Di ‖ LF | 27 / 26 | 39 / 38 | 39 / 38 | 62 / 61 |

**S1g. Site-weighted (Horvitz-Thompson) recall on the 284 read blocks at 32 marks/MP (archived).** Marks are first assigned to all 1,166 candidate centers; sampled positives are weighted by inverse inclusion probability, giving an estimated 203.7 clear and 401.7 clear-or-faint sites. Recall is a Hajek ratio; 95% block-bootstrap intervals condition on the realized site sample. The r = 8 columns of this archived table apply r = 8 to the dual queues only, so single detectors and sums repeat their r = 0 point estimates there (the intervals come from separate bootstrap draws).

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

At r = 8 the split D+INP ‖ LF versus the sum D+INP+LF recovered 94 versus 96 of 113 walls (difference −1.77 pp, paired 95% CI −5.56 to 1.59). Holdout and Fresh-28 estimates appear separately in Table S9.

Wall-113 mixes two calibration regimes: the 85 first-sample sites (Wall-85) are scored in the strip holdout, with fold-specific models and cuts fitted on the other 14 strips' calibration blocks, and the 28 fresh sites with full-roll models cut on all 1,024 calibration blocks. The full-roll Wall-85 result is a separate comparison.

Fresh-28 is a **fresh-block stratified wall sample**, not an unbiased random census. The 1,000 fresh blocks were ranked by each block's best rank over seven detector scores, and all 24 blocks of the top stratum, 40 of 147 in the next and 60 of 829 in the rest were read (124 blocks). On these blocks, 18 detectors and tail-score combinations at their fixed 32 marks/MP cuts nominated 373 wall candidates (207 + 166 after merging within 8 px). Two seeded 30-item draws, deliberately enriched by two preliminary odd-one-out screens, went to blinded human reading, which confirmed 28. A site counted only if the reader picked the inspected crop among its six same-column repeats and located the mark on a wall.

**S2a. Unified r = 8 at 8, 16 and 32 marks/MP.** Wall-113 = holdout Wall-85 + Fresh-28 at the same cut; at 32 marks/MP the sum equals the stored pooled Wall-113 outcome on every row.

| Method | Wall-85 full @8 | @16 | @32 | Holdout @8 | @16 | @32 | Fresh-28 @8 | @16 | @32 | Wall-113 @8 | @16 | @32 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| D | 52 | 63 | 69 | 50 | 61 | 68 | 8 | 11 | 15 | 58 | 72 | 83 |
| LF | 21 | 28 | 49 | 21 | 28 | 49 | 5 | 6 | 11 | 26 | 34 | 60 |
| INP | 55 | 63 | 68 | 56 | 60 | 67 | 3 | 9 | 10 | 59 | 69 | 77 |
| P | 20 | 22 | 34 | 20 | 23 | 32 | 2 | 4 | 7 | 22 | 27 | 39 |
| E | 60 | 64 | 68 | 57 | 67 | 69 | 12 | 14 | 16 | 69 | 81 | 85 |
| Di | 63 | 70 | 74 | 60 | 67 | 73 | 9 | 15 | 19 | 69 | 82 | 92 |
| INP+E | 73 | 77 | 78 | 70 | 75 | 77 | 12 | 14 | 16 | 82 | 89 | 93 |
| P+Di | 45 | 56 | 68 | 45 | 52 | 63 | 5 | 11 | 13 | 50 | 63 | 76 |
| E+Di | 69 | 75 | 78 | 69 | 72 | 76 | 14 | 18 | 19 | 83 | 90 | 95 |
| D+INP | 74 | 79 | 81 | 71 | 77 | 80 | 13 | 14 | 17 | 84 | 91 | 97 |
| D+Di | 71 | 77 | 80 | 70 | 77 | 80 | 15 | 17 | 21 | 85 | 94 | 101 |
| D+INP+LF | 71 | 77 | 80 | 70 | 77 | 80 | 13 | 15 | 16 | 83 | 92 | 96 |
| INP+E ‖ P+Di | 65 | 73 | 77 | 60 | 70 | 75 | 10 | 12 | 15 | 70 | 82 | 90 |
| D ‖ LF | 52 | 56 | 67 | 50 | 54 | 65 | 8 | 11 | 15 | 58 | 65 | 80 |
| D+INP ‖ LF | 71 | 74 | 79 | 65 | 71 | 77 | 11 | 15 | 17 | 76 | 86 | 94 |
| D+Di ‖ LF | 62 | 71 | 77 | 62 | 70 | 77 | 11 | 16 | 19 | 73 | 86 | 96 |

**S2b. Archived r = 0 → unified r = 8.** At 8 marks/MP the archived r = 0 run stored only the full-roll Wall-85 and the pooled Wall-113 counts.

| Method | Wall-85 full @8 | Wall-85 full @32 | Holdout @32 | Fresh-28 @32 | Wall-113 @8 | Wall-113 @32 |
|---|---:|---:|---:|---:|---:|---:|
| D | 52 → 52 | 69 → 69 | 68 → 68 | 15 → 15 | 58 → 58 | 83 → 83 |
| LF | 21 → 21 | 49 → 49 | 49 → 49 | 11 → 11 | 26 → 26 | 60 → 60 |
| INP | 55 → 55 | 68 → 68 | 67 → 67 | 10 → 10 | 59 → 59 | 77 → 77 |
| P | 20 → 20 | 34 → 34 | 32 → 32 | 7 → 7 | 22 → 22 | 39 → 39 |
| E | 60 → 60 | 68 → 68 | 69 → 69 | 16 → 16 | 69 → 69 | 85 → 85 |
| Di | 63 → 63 | 74 → 74 | 73 → 73 | 19 → 19 | 69 → 69 | 92 → 92 |
| INP+E | 73 → 73 | 78 → 78 | 77 → 77 | 16 → 16 | 82 → 82 | 93 → 93 |
| P+Di | 46 → 45 | 69 → 68 | 63 → 63 | 13 → 13 | 50 → 50 | 76 → 76 |
| E+Di | 69 → 69 | 78 → 78 | 76 → 76 | 19 → 19 | 83 → 83 | 95 → 95 |
| D+INP | 75 → 74 | 82 → 81 | 81 → 80 | 17 → 17 | 85 → 84 | 98 → 97 |
| D+Di | 71 → 71 | 80 → 80 | 80 → 80 | 21 → 21 | 85 → 85 | 101 → 101 |
| D+INP+LF | 71 → 71 | 80 → 80 | 80 → 80 | 16 → 16 | 83 → 83 | 96 → 96 |
| INP+E ‖ P+Di | 66 → 65 | 78 → 77 | 75 → 75 | 15 → 15 | 70 → 70 | 90 → 90 |
| D ‖ LF | 52 → 52 | 67 → 67 | 65 → 65 | 15 → 15 | 58 → 58 | 80 → 80 |
| D+INP ‖ LF | 72 → 71 | 80 → 79 | 78 → 77 | 17 → 17 | 76 → 76 | 95 → 94 |
| D+Di ‖ LF | 62 → 62 | 77 → 77 | 77 → 77 | 19 → 19 | 73 → 73 | 96 → 96 |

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

## Table S3. Matched r = 8 cells and paired equal-workload comparisons at r = 8 and r = 0

**S3a. Unified r = 8 at the fixed cut and at equal workload, all 16 methods (the same cells as Table S1a).** Each method starts from its own 9×9 local maxima; the common Euclidean suppression skips candidates within 8 px of an accepted mark in the same block (fixed cuts stay frozen with no refill; exact-budget queues continue down the ranked candidates until full). The holdout pools 36, 52 and 50 marks from its folds. Hits use descending peak order and each positive site can be claimed once within 8 px. Fresh workload covers all 1,000 fresh blocks; labels cover the 124 read blocks.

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

D+Di ‖ LF split 6 : 1 against D+INP+LF on the same clear fresh defects (+16.1 pp, [0.0, 31.4]) and 8 : 0 against P+Di (+25.8 pp, [12.5, 40.5], family [8.8, 44.7]).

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

Of the 1,000 random Q1 pairs, three overlap training blocks and four overlap calibration blocks, leaving 993 overlap-free pairs. The rotated wrong-object control has 707 eligible origin sites.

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

A fresh reconstruction of the fixed-donor rank fields, global r = 8 pooling and 6-px maximum-cardinality matching reproduced D+INP ‖ LF at 314 / 209 / 5 and D+Di ‖ LF at 332 / 235 / 6 (first marks / same / wrong).

*Archived exact-coordinate (r = 0) Q1 and Q2, 13 methods.* Same and wrong with 95% block-bootstrap intervals; ΔR from exact counts. Q2 ρ_sharp: sharp/soft column-quintile mark-density ratio on 3,257 unique (strip, block ordinal) keys and on 1,000 random blocks; Q2 is a workload description and is not ranked. D+Di, D+Di ‖ LF and D+INP+LF were not archived for Q1 at r = 0; the D+Di ‖ LF Q2 row comes from the later recomputation of the same Q2 protocol.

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
| D+Di ‖ LF | — | — | — | — | 1.39 [1.02, 1.96] | 1.02 [0.68, 1.56] |

*Q2 of D+Di ‖ LF at r = 0 and at the deployment radius r = 8.* Mark density in the sharpest versus softest sensor-column quintile at 32 marks/MP; 95% intervals from 2,000 independent block draws within the two quintiles.

| Population | r (px) | Blocks | Sharp blocks | Soft blocks | Sharp marks | Soft marks | ρ_sharp [95%] |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pooled keys | 0 | 3,257 | 641 | 648 | 436 | 316 | 1.39 [1.02, 1.96] |
| Pooled keys | 8 | 3,257 | 641 | 648 | 384 | 271 | 1.43 [1.05, 2.03] |
| Random blocks | 0 | 1,000 | 196 | 186 | 83 | 77 | 1.02 [0.68, 1.56] |
| Random blocks | 8 | 1,000 | 196 | 186 | 74 | 69 | 1.02 [0.70, 1.50] |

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

*Historical Q1 protocols (r = 0).* D re-fired 86.9% of origin marks across 1,000 pairs (90.9% on the eligible 707) with shared donors, full-support MAD and the original calibration. With separated donors, pass-specific MAD and guarded calibration, the rates were 39.5% and 48.3%. Table S12 crosses the donor schedule with MAD support using the same 760 calibrators. At deployment (r = 8), MAD support accounted for about 30 pp and donor separation for about 2 pp.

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

## Table S6. Synchronized 20-block timing and archived timing boundaries

**S6a. Synchronized three-run timing on the same 20 blocks (unified r = 8).** Each of the 13 configurations ran three times on the same 20 registered strip rows, ending at a globally sorted, pooled r = 8 mark list, on one NVIDIA GeForce RTX 5060 (8 GB), batch 1. Resident rows keep warm models and exclude the initial model load. Staged rows register the 20 blocks once, then load, run and unload each model in turn and include peak extraction and the pooled merge; rebuilding the deterministic PatchCore memory bank is inside each staged timer. Staged INP uses query-chunked scaled dot-product attention and resident INP the unchunked kernel; all Dinomaly tiles run one at a time. Strip decoding, first-stage localization and offline calibration are outside both timers. Stage columns give the median over the three runs (score maps: for staged rows, the summed inference time). Roll (h) = 179,927 blocks × median; staged rows spread model loading over only 20 blocks, so their roll figures overstate a streaming deployment. D+INP, D+Di and D+INP+LF were not part of this run (single-run timing in Table S6c).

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

The three deployment tiers take 81.7 ms (D ‖ LF), 159.1 ms (D+INP ‖ LF) and 256.4 ms (D+Di ‖ LF) per block, or 4.1, 8.0 and 12.8 h per roll scan on this host. Adding the separately measured decode and center-discovery time gives 5.1, 9.0 and 13.8 h for the three tiers and 34.2 h for the staged four-model system; these projections still exclude offline calibration.

**S6b. Archived timing boundaries.** Companion to Table VII. The archived map timer runs on 64 registered blocks (median of three runs over 62 columns) and ends at a calibrated score map. For D, the 0.898 ms timer includes all three empirical-tail transforms on the GPU and return of the calibrated inner map to the host. In Table VII(a) the 26.8 ms map stage uses CPU residual, filtering and empirical-tail operations. The archived full timer runs on 20 different blocks, starting from a decoded, prelocalized strip in memory and ending at distinct exact coordinates (r = 0); it includes registration of the six repeats, scoring and peak extraction. Because the two protocols use different blocks, subtracting the D map mean from the D full mean does not identify a registration time, and the earlier estimate of about 39 ms for registration is retired.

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

**S6c. Earlier single-run matched timing at r = 8.** This run reused the same 20 strip rows and timed each method directly to a globally sorted, pooled r = 8 mark list on one NVIDIA GeForce RTX 5060 (8 GB), batch 1, warm models, no optimizer updates. Dinomaly processed its eight tiles one at a time to fit GPU memory, while the archived map timer processed them together, so its numbers describe a constrained-memory implementation. Each configuration ran once on these 20 blocks; the timings describe this host and implementation and do not establish a model-independent speed ranking. Not measured directly: INP+E, D+INP+LF, INP+E ‖ P+Di (running several large backbones together exceeded the available memory).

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

### S6d. Resident scoring and the cost of staging

All four models and the feature encoder stayed on one 48 GB L40S. Each row uses the original 20 prelocalized inputs, one warm-up and three synchronized runs. Map time starts at registered inputs. Full time starts at prelocalized pixels and ends at the pooled mark list. Online hours project the median to 179,927 blocks. The last column adds estimated full-roll localization and, for the tiers, column MAD preparation.

| Method | Maps (ms/block) | Full (ms/block) | Marks /20 | Online (h) | With preparation (h) |
|---|---:|---:|---:|---:|---:|
| D ‖ LF | 65.24 | 77.13 | 13 | 3.855 | 4.446 |
| D+INP ‖ LF | 90.85 | 102.73 | 14 | 5.134 | 5.725 |
| D+Di ‖ LF | 166.64 | 178.51 | 12 | 8.922 | 9.513 |
| INP+E ‖ P+Di | 192.07 | 194.28 | 15 | 9.710 | 10.282 |

Peak tensor allocation was 2.171 GiB (2.707 GiB reserved). Device-wide sampling every 20 ms on a second L40S instance peaked at 3.781 GiB from a 0.555 GiB baseline. Estimated offline costs use one measured strip and historical times for all 21 strips. Full-roll scanner throughput was not measured.

A separate within-device L40S test held weights, inputs, cuts and outputs fixed. The ensemble took 214.84 ms/block resident and 498.02 staged, with 285.12 ms/block spent loading, unloading and rebuilding the PatchCore bank. Both regimes produced the same 15 marks in all runs. This comparison isolates staging; comparing different GPUs also changes the host and execution environment.

| Device and scoring boundary | Method | Naive (ms/block) | Cached (ms/block) |
|---|---|---:|---:|
| L40S, pixels to list | diff(P+Di) ‖ LF | 817.4 | 158.1 |
| L40S, pixels to list | diff(E+Di) ‖ LF | 940.2 | 180.2 |
| RTX 5060, registered inputs, standalone | diff(P+Di) | 1340.4 | 200.9 |

The L40S cache starts with 16 halo rows and writes both new query maps. Naive and cached procedures gave identical marks within each method. The standalone RTX timer used 20 registered blocks and returned 13 marks in each regime. A two-model full-roll FP32 map cache occupies 20.40 GiB.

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

At the calibrated cut, all three paired 95% intervals comparing D_pub+INP with P_4x+INP include zero. Against DoG+INP the intervals exclude zero on both fabrics. The common caps apply to the three sums in Table VIII: D_pub+INP found the most components on both fabrics, tied P_4x+INP on grid at 32 marks/MP, and led by three components at 16. Discrete thresholds realize at most the cap (on grid, 12.44-15.49 marks/MP under the 16 cap). On AITEX the best split of the same two scores into two queues, D_pub ‖ INP, found 63 components at 41.5 marks/MP against 72 at 40.8 for the sum, as expected when both scores respond to the same small defects. On grid, calibrated on five normal images, D_pub+INP realized 191.8 marks/MP on normal test images, six times the budget, so realized workload must be reported with every calibrated cut.

LangFabric: Y.-Q. Ni et al., *Sci. Data*, 2026, doi: [10.1038/s41597-026-08651-9](https://doi.org/10.1038/s41597-026-08651-9).

<a id="s8-repeat-differenced-and-bank-ablations"></a>

## Table S8. Repeat-differenced learned detectors and bank ablations

**S8a. Same-column repeat differencing of the learned detectors.** For each learned detector, the raw score field of a block is reduced by the pixelwise median of the raw score fields of its six physically distinct, registered same-column repeats, using the donors and registration of D. Negative values are kept. Each differenced field receives its own empirical upper-tail calibration per domain and parity, and sums add the separately calibrated fields. Cutoffs are fitted on calibration data only (all 760 guarded Q1 calibration blocks per parity; 256 of the 1,024 P1 calibration blocks at evenly spaced indices), applied at 32 marks/MP and followed by the unified r = 8 merge. Each matched undifferenced control uses the same raw model run, calibration blocks, fit convention and merge, so it differs slightly from the deployment rows of Table S4. Fixed before computing either experiment: subtracting the median raw score field of the six physically distinct, registered same-column repeats will reduce the wrong-object match rate of each learned detector on Q1 and may remove broad or common wall responses; the differenced learned detectors will not jointly exceed pixel D on the paired re-scan contrast and D+INP or D+Di on weak Ladder-170 recovery. No alternative transform is selected from test outcomes.

All eight differenced configurations lowered the wrong-object rate on Q1, from 13.0-27.1% for the matched undifferenced detectors to 0.0-2.0%. Differenced P+Di reached a corrected rate of 82.7 pp (254 same, 1 wrong, 306 marks), 13.7 pp above D+Di ‖ LF (rotation-group 95% [7.8, 20.2]). On Ladder-170 at the matched 256-block calibration, differenced E+Di recovered 99 of 170 half-contrast placements against 95 for D+Di (+2.4 pp, [-4.2, 8.8]) and 83 for D+INP (+9.4 pp, [1.2, 17.4]), while its sham hits rose from 21 for D+Di to 35 (+8.2 pp, [1.7, 15.1]). Natural touching recovery (Touch-28, Fresh-31) was not evaluated for the differenced detectors; their P1 results concern the known transplant positions.

*Q1 one-revolution re-scan, 707 pairs, 32 marks/MP, unified r = 8.* Corrected = 100 × (same − wrong) / first-pass marks; 95% intervals from 2,000 paired-block resamples.

| Learned detector | Diff. marks | Diff. same (%) | Diff. wrong (%) | Diff. corrected pp | Undiff. marks | Undiff. wrong (%) | Undiff. corrected pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| INP | 303 | 153 (50.5) | 6 (2.0) | 48.5 [42.7, 54.4] | 306 | 60 (19.6) | 33.7 [26.6, 40.6] |
| P | 302 | 235 (77.8) | 1 (0.3) | 77.5 [72.4, 82.5] | 251 | 68 (27.1) | 49.8 [41.8, 58.7] |
| E | 401 | 299 (74.6) | 1 (0.2) | 74.3 [65.9, 80.4] | 393 | 81 (20.6) | 36.4 [28.6, 44.3] |
| Di | 304 | 226 (74.3) | 0 (0.0) | 74.3 [68.9, 79.5] | 301 | 56 (18.6) | 52.5 [45.5, 59.7] |
| INP+E | 331 | 248 (74.9) | 2 (0.6) | 74.3 [69.6, 79.1] | 318 | 63 (19.8) | 43.4 [35.9, 51.1] |
| P+Di | 306 | 254 (83.0) | 1 (0.3) | 82.7 [78.4, 87.0] | 294 | 72 (24.5) | 54.4 [47.6, 62.0] |
| E+Di | 311 | 255 (82.0) | 0 (0.0) | 82.0 [77.1, 86.8] | 317 | 43 (13.6) | 61.5 [54.7, 68.6] |
| INP+E ‖ P+Di | 238 | 181 (76.1) | 0 (0.0) | 76.1 [70.3, 81.3] | 246 | 32 (13.0) | 63.8 [56.7, 71.0] |

*Paired corrected-rate differences against the pixel hybrids (pp).* The 707-pair bootstrap uses 20,000 shared resamples conditional on the fixed calibration; the rotation-group bootstrap resamples the 280 strip/column rotation groups together.

| Detector − hybrid | Diff. Δ | 707-pair 95% | Rotation-group 95% | Undiff. Δ | Undiff. rotation-group 95% |
|---|---:|---:|---:|---:|---:|
| INP − D+INP ‖ LF | -16.5 | [-23.6, -8.4] | [-23.3, -8.6] | -31.3 | [-38.5, -23.4] |
| INP − D+Di ‖ LF | -20.5 | [-27.0, -13.0] | [-26.7, -13.3] | -35.3 | [-41.9, -28.0] |
| P − D+INP ‖ LF | +12.5 | [5.4, 20.6] | [5.5, 20.3] | -15.2 | [-25.3, -2.8] |
| P − D+Di ‖ LF | +8.5 | [2.1, 15.8] | [2.0, 15.6] | -19.2 | [-28.7, -7.4] |
| E − D+INP ‖ LF | +9.3 | [1.4, 15.5] | [0.7, 15.6] | -28.6 | [-36.0, -21.3] |
| E − D+Di ‖ LF | +5.3 | [-2.7, 11.2] | [-3.5, 11.5] | -32.6 | [-40.4, -25.1] |
| Di − D+INP ‖ LF | +9.4 | [2.0, 17.7] | [2.3, 17.1] | -12.5 | [-20.7, -3.3] |
| Di − D+Di ‖ LF | +5.4 | [-1.3, 12.8] | [-1.1, 12.5] | -16.5 | [-24.5, -7.5] |
| INP+E − D+INP ‖ LF | +9.4 | [2.3, 17.7] | [2.5, 17.3] | -21.6 | [-29.2, -13.0] |
| INP+E − D+Di ‖ LF | +5.3 | [-1.0, 12.7] | [-0.9, 12.5] | -25.6 | [-32.9, -17.4] |
| P+Di − D+INP ‖ LF | +17.7 | [11.1, 25.3] | [11.3, 24.9] | -10.5 | [-19.9, 0.4] |
| P+Di − D+Di ‖ LF | +13.7 | [7.8, 20.6] | [7.8, 20.2] | -14.6 | [-23.3, -4.3] |
| E+Di − D+INP ‖ LF | +17.0 | [9.8, 25.4] | [9.9, 25.2] | -3.5 | [-11.9, 5.8] |
| E+Di − D+Di ‖ LF | +13.0 | [6.5, 20.8] | [6.5, 20.5] | -7.5 | [-15.6, 1.3] |
| INP+E ‖ P+Di − D+INP ‖ LF | +11.1 | [3.8, 19.3] | [4.0, 19.0] | -1.1 | [-9.8, 8.1] |
| INP+E ‖ P+Di − D+Di ‖ LF | +7.1 | [0.1, 15.0] | [0.5, 14.3] | -5.2 | [-14.0, 4.0] |

*Ladder-170 hits at 32 marks/MP, unified r = 8 (differenced / matched undifferenced).*

| Learned detector | Half contrast | Full contrast | Sham |
|---|---:|---:|---:|
| INP | 58 / 16 | 162 / 133 | 16 / 8 |
| P | 22 / 5 | 147 / 90 | 21 / 5 |
| E | 72 / 24 | 160 / 150 | 27 / 13 |
| Di | 83 / 43 | 165 / 153 | 29 / 20 |
| INP+E | 80 / 34 | 166 / 162 | 25 / 16 |
| P+Di | 54 / 18 | 163 / 143 | 24 / 12 |
| E+Di | 99 / 55 | 165 / 165 | 35 / 20 |
| INP+E ‖ P+Di | 55 / 33 | 166 / 162 | 27 / 16 |

*Pixel comparators at the same 256-block P1 calibration (refitted control / original 1,024-block deployment).*

| Method | Half contrast | Full contrast | Sham |
|---|---:|---:|---:|
| D | 70 / 60 | 147 / 145 | 19 / 15 |
| D+INP | 83 / 73 | 164 / 164 | 17 / 18 |
| D+Di | 95 / 92 | 161 / 161 | 21 / 20 |

*Paired P1 differences, differenced detector minus comparator.* Cells give differenced-only : comparator-only placements, Δ in pp and a 95% interval from 20,000 resamples of the 79 donor source blocks that keep destinations and contrast conditions together. Sham counts measure firing at a transplanted defect-free comparison patch.

| Learned detector | Condition | vs matched undiff. | vs D | vs D+INP | vs D+Di |
|---|---:|---:|---:|---:|---:|
| INP | half | 42 : 0, +24.7 [17.4, 32.6] | 30 : 42, -7.1 [-19.0, 4.7] | 12 : 37, -14.7 [-23.8, -5.7] | 13 : 50, -21.8 [-32.1, -11.3] |
| INP | full | 29 : 0, +17.1 [10.1, 24.7] | 19 : 4, +8.8 [2.9, 15.3] | 2 : 4, -1.2 [-3.6, 1.1] | 5 : 4, +0.6 [-2.8, 4.2] |
| INP | sham | 9 : 1, +4.7 [0.6, 9.2] | 7 : 10, -1.8 [-7.0, 3.6] | 6 : 7, -0.6 [-5.7, 4.3] | 7 : 12, -2.9 [-8.5, 2.4] |
| P | half | 17 : 0, +10.0 [5.5, 15.0] | 11 : 59, -28.2 [-39.0, -17.4] | 7 : 68, -35.9 [-46.5, -25.3] | 3 : 76, -42.9 [-53.0, -32.8] |
| P | full | 57 : 0, +33.5 [25.0, 42.1] | 15 : 15, +0.0 [-6.4, 6.4] | 2 : 19, -10.0 [-16.5, -4.2] | 3 : 17, -8.2 [-14.4, -2.5] |
| P | sham | 16 : 0, +9.4 [4.7, 14.9] | 16 : 14, +1.2 [-6.2, 8.8] | 15 : 11, +2.4 [-4.7, 9.6] | 12 : 12, +0.0 [-6.5, 7.0] |
| E | half | 48 : 0, +28.2 [20.6, 36.2] | 29 : 27, +1.2 [-8.9, 11.0] | 16 : 27, -6.5 [-15.4, 1.8] | 10 : 33, -13.5 [-21.9, -5.6] |
| E | full | 10 : 0, +5.9 [2.3, 10.1] | 15 : 2, +7.6 [2.3, 13.6] | 1 : 5, -2.4 [-6.0, 0.6] | 4 : 5, -0.6 [-4.8, 3.6] |
| E | sham | 14 : 0, +8.2 [4.6, 12.4] | 18 : 10, +4.7 [-1.2, 11.2] | 17 : 7, +5.9 [-0.6, 12.5] | 16 : 10, +3.5 [-3.0, 10.4] |
| Di | half | 41 : 1, +23.5 [16.5, 31.0] | 37 : 24, +7.6 [-2.4, 17.9] | 22 : 22, +0.0 [-8.5, 8.1] | 15 : 27, -7.1 [-15.5, 1.2] |
| Di | full | 13 : 1, +7.1 [2.3, 12.4] | 20 : 2, +10.6 [4.3, 17.4] | 3 : 2, +0.6 [-2.4, 4.0] | 6 : 2, +2.4 [-1.2, 6.6] |
| Di | sham | 13 : 4, +5.3 [0.0, 11.0] | 22 : 12, +5.9 [-2.3, 14.3] | 21 : 9, +7.1 [-0.6, 15.1] | 15 : 7, +4.7 [-1.8, 11.1] |
| INP+E | half | 47 : 1, +27.1 [19.6, 34.9] | 34 : 24, +5.9 [-4.3, 16.1] | 18 : 21, -1.8 [-10.2, 6.2] | 12 : 27, -8.8 [-17.1, -1.1] |
| INP+E | full | 4 : 0, +2.4 [0.6, 4.8] | 19 : 0, +11.2 [5.5, 17.4] | 2 : 0, +1.2 [0.0, 2.9] | 5 : 0, +2.9 [0.6, 6.3] |
| INP+E | sham | 12 : 3, +5.3 [1.2, 9.8] | 15 : 9, +3.5 [-2.3, 9.9] | 14 : 6, +4.7 [-1.1, 11.0] | 12 : 8, +2.4 [-3.4, 8.4] |
| P+Di | half | 37 : 1, +21.2 [13.8, 29.2] | 23 : 39, -9.4 [-20.0, 1.2] | 14 : 43, -17.1 [-27.1, -7.4] | 8 : 49, -24.1 [-33.5, -15.1] |
| P+Di | full | 20 : 0, +11.8 [5.4, 18.8] | 19 : 3, +9.4 [3.6, 15.7] | 2 : 3, -0.6 [-3.1, 1.8] | 5 : 3, +1.2 [-2.4, 5.1] |
| P+Di | sham | 15 : 3, +7.1 [2.4, 12.1] | 19 : 14, +2.9 [-5.7, 11.3] | 17 : 10, +4.1 [-4.0, 11.8] | 13 : 10, +1.8 [-5.9, 8.7] |
| E+Di | half | 45 : 1, +25.9 [18.2, 34.1] | 41 : 12, +17.1 [8.3, 26.1] | 28 : 12, +9.4 [1.2, 17.4] | 17 : 13, +2.4 [-4.2, 8.8] |
| E+Di | full | 1 : 1, +0.0 [-1.8, 1.8] | 19 : 1, +10.6 [4.8, 16.9] | 2 : 1, +0.6 [-1.2, 2.5] | 5 : 1, +2.4 [-0.6, 5.9] |
| E+Di | sham | 15 : 0, +8.8 [4.5, 13.7] | 24 : 8, +9.4 [2.3, 16.9] | 23 : 5, +10.6 [3.7, 17.8] | 20 : 6, +8.2 [1.7, 15.1] |
| INP+E ‖ P+Di | half | 23 : 1, +12.9 [7.0, 19.6] | 21 : 36, -8.8 [-19.3, 1.7] | 6 : 34, -16.5 [-24.7, -8.5] | 3 : 43, -23.5 [-32.3, -15.3] |
| INP+E ‖ P+Di | full | 4 : 0, +2.4 [0.0, 5.4] | 19 : 0, +11.2 [5.6, 17.4] | 2 : 0, +1.2 [0.0, 2.9] | 5 : 0, +2.9 [0.6, 6.3] |
| INP+E ‖ P+Di | sham | 13 : 2, +6.5 [1.8, 11.4] | 18 : 10, +4.7 [-1.8, 11.5] | 16 : 6, +5.9 [0.0, 12.2] | 13 : 7, +3.5 [-2.3, 9.5] |

*Execution checks.* Raw score maps were recomputed for every donor block. On a 50-block pilot per model, a block batch was accepted only if its maximum absolute raw-score error against batch 1 stayed below 1e-5; archived score maps exceeded that tolerance and were not reused.

| Model | Batch 1 (s) | Batch 8 (s) | Batch 8 max abs error | Chosen batch | Archived max abs error | Archived median r |
|---|---:|---:|---:|---:|---:|---:|
| E | 4.02 | 4.02 | 0 | 1 | 0.00682 | 0.9990 |
| INP | 4.36 | GPU memory limit | — | 1 | 0.0855 | 0.9995 |
| Di | 8.67 | 8.64 | 0 | 8 | 0.0008 | 0.9999 |
| P | 0.88 | 0.82 | 0.0384 | 1 | 0.0382 | 0.9998 |

**S8b. Bank ablations of LF and D.** Each variant refits its own score transforms and cutoffs on the same calibration blocks; about 1,950 px corresponds to half the sensor width. For Q1, LF was refitted on the 760 guarded calibration blocks per relative parity, and Q1 intervals use 2,000 paired-block percentile draws (seed 20261205). Fixed before computing either experiment: same-column six-repeat LF with a one-token local search will recover more clear touching sites at equal workload and give a higher same-minus-wrong re-scan rate than a same-strip bank about 1,950 px away; removing the search or reducing the donor count may increase background responses; a distant bank may keep apparent Wall-85 sensitivity in the hybrid yet increase sham responses or wrong-object repetitions, or reduce weak-contrast recovery. Cutoffs are calibrated separately for each bank, and every variant is reported.

*LF bank variants.* Touch-28 and Fresh-31 cells give clear-site hits (realized marks). Q1 counts use maximum-cardinality one-to-one matching within 6 px.

| Bank | Repeats | Touch-28 @32 | Touch-28 Exact 138 | Fresh-31 @32 | Fresh-31 K=243 | Q1 marks | Same | Wrong | Corrected pp |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| base | six same-column repeats, ±1-token search (default) | 21 (332) | 15 (138) | 21 (420) | 15 (243) | 291 | 195 | 6 | 64.9 [59.4, 70.2] |
| noshift | the same six repeats, no search | 21 (315) | 15 (138) | 19 (364) | 15 (243) | 291 | 195 | 6 | 64.9 [59.4, 70.1] |
| k3 | three of the same-column repeats, ±1-token search | 21 (328) | 15 (138) | 18 (411) | 15 (243) | 300 | 173 | 6 | 55.7 [49.5, 61.5] |
| same_other | six repeats about 1,950 px away, same strip | 12 (241) | 8 (138) | 10 (318) | 7 (243) | 202 | 133 | 77 | 27.7 [20.5, 36.3] |
| cross_other | six repeats about 1,950 px away, other strip | 15 (273) | 9 (138) | 7 (303) | 6 (243) | 251 | 145 | 92 | 21.1 [13.4, 29.5] |

*D and D+INP bank variants on Ladder-170 at 32 marks/MP (unified r = 8).* Half and full contrast were run for the default bank and the same-strip distant bank; the other variants measured the sham only (—: not part of this run).

| Bank | D half | D full | D sham | D+INP half | D+INP full | D+INP sham |
|---|---:|---:|---:|---:|---:|---:|
| Same column, six repeats (default) | 60 | 145 | 15 | 73 | 164 | 18 |
| Same column, three repeats | — | — | 13 | — | — | — |
| Same column, twelve repeats | — | — | 12 | — | — | — |
| Same strip, about 1,950 px away | 19 | 92 | 6 | 46 | 160 | 12 |
| Other strip, nearest column | — | — | 6 | — | — | — |
| Other strip, about 1,950 px away | — | — | 2 | — | — | — |
| Global scale, no per-site MAD | — | — | 2 | — | — | — |
| Integer-pixel crops | — | — | 0 | — | — | — |

*D+INP on Q1 with a same-column versus a distant-column bank (707 pairs).* The distant bank uses separate physical ordinal parities in a distant certified column, removes all sampled centers and fits the positional MAD on up to 32 anchors in disjoint guarded halves.

| D+INP bank | Marks | Same | Wrong | Wrong % | Corrected pp |
|---|---:|---:|---:|---:|---:|
| Same column | 345 | 187 | 5 | 1.45 | 52.8 [40.1, 62.9] |
| Distant column | 255 | 85 | 21 | 8.24 | 25.1 [17.0, 34.7] |

Moving the D+INP bank to a column group about 1,950 px away in the same strip lowered half-contrast Ladder-170 hits from 73 to 46; on Q1 a distant-column bank raised the wrong-object rate from 1.45% to 8.24% and lowered the corrected rate from 52.8 to 25.1 pp. For LF, removing the search left Touch-28 and Q1 unchanged (21 of 28; 64.9 pp) and lowered Fresh-31 at 32 marks/MP from 21 to 19; three repeats lowered the Q1 corrected rate to 55.7 pp; and the two distant banks raised wrong-object re-fires from 6 to 77 and 92.

<a id="s9-mad-and-paired"></a>

## Table S9. MAD support, deployment ranks and paired differences

On the 720 eligible groups, full MAD support covers 238–267 blocks (median 266). The evaluation protocols, thresholds, matching and calibration are unchanged. The 40 calibration blocks in the first read set retain their role in score and threshold fitting. For the two leave-outs, an anchor is eligible only if the block and all six reference inputs survive the physical exclusion.

| Condition | Groups | Min | Median | Max |
| --- | --- | --- | --- | --- |
| full | 720 | 238 | 266.0 | 267 |
| strict_all | 720 | 161 | 241.0 | 267 |
| strict_read | 720 | 198 | 266.0 | 267 |

The 1,284 evaluation blocks or 408 read blocks and their six-repeat inputs are excluded in the respective leave-outs. The fast estimates use 128 eligible repeat centers per group drawn from guarded blocks. Timing starts with registered images available; arcs give the fraction of a revolution.

| MAD condition | Preparation (s), archived | Median column arc | Union arc across columns |
| --- | --- | --- | --- |
| whole | 48.19 | — | — |
| r1_n128 | 22.76 | 0.66 | 0.97 |
| r2_n128 | 22.56 | 0.65 | 0.97 |
| r3_n128 | 22.58 | 0.63 | 0.90 |

### Full support

| Method | First T | First W | Hold. T | Hold. W | Fresh clear | Clear + faint | Fresh W | Wall-113 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | 12 | 69 | 13 | 68 | 11 | 27 | 15 | 83 |
| D+INP | 17 | 81 | 17 | 80 | 16 | 37 | 17 | 97 |
| D+Di | 20 | 80 | 19 | 80 | 20 | 45 | 21 | 101 |
| D+INP+LF | 22 | 80 | 23 | 80 | 21 | 48 | 16 | 96 |
| D ‖ LF | 22 | 67 | 22 | 65 | 21 | 50 | 15 | 80 |
| D+INP ‖ LF | 23 | 79 | 23 | 77 | 26 | 58 | 17 | 94 |
| D+Di ‖ LF | 26 | 77 | 26 | 77 | 26 | 57 | 19 | 96 |
| D+Di+LF | 25 | 78 | 23 | 77 | 24 | 54 | 21 | 98 |
| D+LF | 20 | 73 | 21 | 75 | 19 | 46 | 18 | 93 |

### All evaluation blocks excluded (strict_all)

| Method | First T | First W | Hold. T | Hold. W | Fresh clear | Clear + faint | Fresh W | Wall-113 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | 12 | 67 | 13 | 67 | 10 | 26 | 15 | 82 |
| D+INP | 16 | 81 | 17 | 80 | 16 | 37 | 17 | 97 |
| D+Di | 20 | 80 | 20 | 80 | 20 | 44 | 21 | 101 |
| D+INP+LF | 23 | 80 | 24 | 80 | 21 | 48 | 16 | 96 |
| D ‖ LF | 22 | 66 | 22 | 64 | 20 | 50 | 14 | 78 |
| D+INP ‖ LF | 23 | 78 | 23 | 77 | 26 | 58 | 18 | 95 |
| D+Di ‖ LF | 26 | 77 | 25 | 78 | 26 | 57 | 19 | 97 |
| D+Di+LF | 24 | 77 | 23 | 77 | 23 | 52 | 21 | 98 |
| D+LF | 20 | 72 | 21 | 74 | 18 | 45 | 17 | 91 |

### Read blocks excluded (strict_read)

| Method | First T | First W | Hold. T | Hold. W | Fresh clear | Clear + faint | Fresh W | Wall-113 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | 12 | 68 | 13 | 68 | 11 | 27 | 15 | 83 |
| D+INP | 17 | 81 | 17 | 80 | 16 | 37 | 17 | 97 |
| D+Di | 19 | 80 | 20 | 80 | 20 | 46 | 21 | 101 |
| D+INP+LF | 22 | 80 | 23 | 80 | 21 | 48 | 16 | 96 |
| D ‖ LF | 22 | 66 | 22 | 65 | 20 | 50 | 14 | 79 |
| D+INP ‖ LF | 23 | 78 | 23 | 77 | 26 | 58 | 18 | 95 |
| D+Di ‖ LF | 26 | 77 | 26 | 78 | 26 | 57 | 19 | 97 |
| D+Di+LF | 24 | 78 | 23 | 77 | 23 | 53 | 21 | 98 |
| D+LF | 21 | 72 | 22 | 74 | 18 | 45 | 18 | 92 |

### 128 anchors, draw 1

| Method | First T | First W | Hold. T | Hold. W | Fresh clear | Clear + faint | Fresh W | Wall-113 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | 12 | 70 | 13 | 69 | 10 | 25 | 14 | 83 |
| D+INP | 17 | 82 | 17 | 82 | 16 | 37 | 18 | 100 |
| D+Di | 19 | 80 | 20 | 80 | 19 | 42 | 20 | 100 |
| D+INP+LF | 22 | 80 | 24 | 80 | 21 | 47 | 17 | 97 |
| D ‖ LF | 22 | 67 | 22 | 66 | 21 | 49 | 15 | 81 |
| D+INP ‖ LF | 23 | 78 | 23 | 78 | 26 | 58 | 17 | 95 |
| D+Di ‖ LF | 26 | 77 | 26 | 79 | 26 | 57 | 20 | 99 |
| D+Di+LF | 25 | 78 | 25 | 78 | 24 | 52 | 21 | 99 |
| D+LF | 21 | 73 | 22 | 74 | 19 | 43 | 17 | 91 |

### 128 anchors, draw 2

| Method | First T | First W | Hold. T | Hold. W | Fresh clear | Clear + faint | Fresh W | Wall-113 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | 12 | 68 | 12 | 69 | 11 | 26 | 15 | 84 |
| D+INP | 18 | 82 | 17 | 81 | 17 | 38 | 18 | 99 |
| D+Di | 20 | 79 | 19 | 80 | 19 | 42 | 21 | 101 |
| D+INP+LF | 23 | 80 | 22 | 80 | 21 | 48 | 16 | 96 |
| D ‖ LF | 22 | 68 | 22 | 66 | 21 | 49 | 15 | 81 |
| D+INP ‖ LF | 23 | 78 | 23 | 78 | 26 | 58 | 18 | 96 |
| D+Di ‖ LF | 26 | 77 | 25 | 78 | 26 | 57 | 20 | 98 |
| D+Di+LF | 25 | 78 | 25 | 78 | 24 | 52 | 22 | 100 |
| D+LF | 23 | 73 | 22 | 73 | 19 | 43 | 16 | 89 |

### 128 anchors, draw 3

| Method | First T | First W | Hold. T | Hold. W | Fresh clear | Clear + faint | Fresh W | Wall-113 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | 12 | 69 | 12 | 69 | 10 | 24 | 13 | 82 |
| D+INP | 16 | 80 | 17 | 80 | 16 | 36 | 18 | 98 |
| D+Di | 19 | 79 | 19 | 80 | 19 | 43 | 20 | 100 |
| D+INP+LF | 22 | 79 | 23 | 80 | 23 | 49 | 17 | 97 |
| D ‖ LF | 23 | 65 | 23 | 67 | 21 | 49 | 16 | 83 |
| D+INP ‖ LF | 23 | 77 | 23 | 78 | 26 | 58 | 17 | 95 |
| D+Di ‖ LF | 25 | 76 | 23 | 77 | 26 | 57 | 19 | 96 |
| D+Di+LF | 23 | 76 | 23 | 76 | 24 | 54 | 22 | 98 |
| D+LF | 20 | 73 | 21 | 73 | 18 | 44 | 16 | 89 |

### Rank sensitivity among the 16 main-table methods

Every full-support leader under exact-coordinate merging retains first place at deployment. The new ties concern holdout wall and fresh clear touching sites. The following rows list all leaders in each condition.

| Endpoint | Full support, r = 0 | Full support, r = 8 |
| --- | --- | --- |
| First touch | D+Di ‖ LF | D+Di ‖ LF |
| First wall | D+INP | D+INP |
| Holdout touch | D+Di ‖ LF | D+Di ‖ LF |
| Holdout wall | D+INP | D+INP, D+INP+LF, D+Di |
| Fresh clear | D+INP ‖ LF | D+INP ‖ LF, D+Di ‖ LF |
| Fresh clear + faint | D+INP ‖ LF | D+INP ‖ LF |
| Fresh wall | D+Di | D+Di |
| Wall-113 | D+Di | D+Di |

**All evaluation blocks excluded (strict_all) (r = 8).** First touch, D+Di ‖ LF; First wall, D+INP; Holdout touch, D+Di ‖ LF; Holdout wall, D+INP, D+INP+LF, D+Di; Fresh clear, D+INP ‖ LF, D+Di ‖ LF; Fresh clear + faint, D+INP ‖ LF; Fresh wall, D+Di; Wall-113, D+Di.

**Read blocks excluded (strict_read) (r = 8).** First touch, D+Di ‖ LF; First wall, D+INP; Holdout touch, D+Di ‖ LF; Holdout wall, D+INP, D+INP+LF, D+Di; Fresh clear, D+INP ‖ LF, D+Di ‖ LF; Fresh clear + faint, D+INP ‖ LF; Fresh wall, D+Di; Wall-113, D+Di.

**128 anchors, draw 1 (r = 8).** First touch, D+Di ‖ LF; First wall, D+INP; Holdout touch, D+Di ‖ LF; Holdout wall, D+INP; Fresh clear, D+INP ‖ LF, D+Di ‖ LF; Fresh clear + faint, D+INP ‖ LF; Fresh wall, D+Di, D+Di ‖ LF; Wall-113, D+INP, D+Di.

**128 anchors, draw 2 (r = 8).** First touch, D+Di ‖ LF; First wall, D+INP; Holdout touch, D+Di ‖ LF; Holdout wall, D+INP; Fresh clear, D+INP ‖ LF, D+Di ‖ LF; Fresh clear + faint, D+INP ‖ LF; Fresh wall, D+Di; Wall-113, D+Di.

**128 anchors, draw 3 (r = 8).** First touch, D+Di ‖ LF; First wall, D+INP; Holdout touch, INP+E ‖ P+Di; Holdout wall, D+INP, D+INP+LF, D+Di; Fresh clear, D+INP ‖ LF, D+Di ‖ LF; Fresh clear + faint, D+INP ‖ LF; Fresh wall, D+Di; Wall-113, D+Di.

The following full-support paired differences use 20,000 resamples of survey blocks within the original draw strata, including blocks without verified positives. CI is the marginal 95% percentile interval in percentage points. Family CI uses the 98.75% per-contrast limits for a family of four comparisons. Inference is conditional on the verified frame. The aggregate JSON gives both intervals for each alternative MAD fit.

### Paired differences at r = 0

**First touch (n = 28).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 23:20 | 6:3 | 10.71 | [-12.50, 32.43] | [-19.23, 39.13] |
| D ‖ LF − INP+E ‖ P+Di | 23:24 | 2:3 | -3.57 | [-19.05, 12.50] | [-23.53, 16.67] |
| D ‖ LF − D+INP+LF | 23:22 | 4:3 | 3.57 | [-12.90, 19.35] | [-17.65, 24.14] |
| D+INP ‖ LF − D+INP+LF | 24:22 | 4:2 | 7.14 | [-6.45, 21.74] | [-10.53, 25.93] |
| D+INP ‖ LF − INP+E ‖ P+Di | 24:24 | 1:1 | 0.00 | [-9.38, 10.34] | [-11.76, 13.04] |
| D+Di ‖ LF − D+Di+LF | 26:25 | 2:1 | 3.57 | [-7.69, 16.67] | [-10.64, 20.69] |
| D+Di ‖ LF − INP+E ‖ P+Di | 26:24 | 3:1 | 7.14 | [-5.88, 22.22] | [-9.09, 26.92] |
| D+Di ‖ LF − D+INP+LF | 26:22 | 5:1 | 14.29 | [3.23, 28.57] | [0.00, 33.33] |

**First wall (n = 85).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 67:73 | 1:7 | -7.06 | [-13.70, -1.14] | [-15.71, 0.00] |
| D ‖ LF − INP+E ‖ P+Di | 67:78 | 3:14 | -12.94 | [-21.33, -4.71] | [-23.53, -2.47] |
| D ‖ LF − D+INP+LF | 67:80 | 0:13 | -15.29 | [-22.86, -8.14] | [-25.00, -6.41] |
| D+INP ‖ LF − D+INP+LF | 80:80 | 1:1 | 0.00 | [-3.41, 3.41] | [-4.48, 4.30] |
| D+INP ‖ LF − INP+E ‖ P+Di | 80:78 | 4:2 | 2.35 | [-3.30, 8.24] | [-4.76, 9.88] |
| D+Di ‖ LF − D+Di+LF | 77:78 | 1:2 | -1.18 | [-5.10, 2.60] | [-6.41, 3.85] |
| D+Di ‖ LF − INP+E ‖ P+Di | 77:78 | 4:5 | -1.18 | [-7.95, 5.75] | [-9.64, 7.69] |
| D+Di ‖ LF − D+INP+LF | 77:80 | 1:4 | -3.53 | [-8.64, 1.23] | [-10.23, 2.56] |

**Holdout touch (n = 28).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 23:22 | 5:4 | 3.57 | [-17.65, 25.00] | [-23.33, 32.00] |
| D ‖ LF − INP+E ‖ P+Di | 23:24 | 2:3 | -3.57 | [-19.05, 12.50] | [-23.81, 17.14] |
| D ‖ LF − D+INP+LF | 23:23 | 3:3 | 0.00 | [-15.00, 14.29] | [-20.00, 18.18] |
| D+INP ‖ LF − D+INP+LF | 24:23 | 3:2 | 3.57 | [-9.09, 15.79] | [-12.50, 20.00] |
| D+INP ‖ LF − INP+E ‖ P+Di | 24:24 | 1:1 | 0.00 | [-9.09, 10.00] | [-11.76, 13.04] |
| D+Di ‖ LF − D+Di+LF | 26:25 | 2:1 | 3.57 | [-7.69, 16.67] | [-10.64, 20.69] |
| D+Di ‖ LF − INP+E ‖ P+Di | 26:24 | 3:1 | 7.14 | [-5.88, 22.22] | [-9.09, 27.27] |
| D+Di ‖ LF − D+INP+LF | 26:23 | 4:1 | 10.71 | [0.00, 23.33] | [0.00, 27.78] |

**Holdout wall (n = 85).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 65:75 | 1:11 | -11.76 | [-19.57, -4.49] | [-22.08, -2.53] |
| D ‖ LF − INP+E ‖ P+Di | 65:75 | 4:14 | -11.76 | [-20.51, -3.23] | [-23.08, 0.00] |
| D ‖ LF − D+INP+LF | 65:80 | 1:16 | -17.65 | [-25.84, -10.00] | [-28.26, -8.00] |
| D+INP ‖ LF − D+INP+LF | 78:80 | 0:2 | -2.35 | [-6.10, 0.00] | [-7.50, 0.00] |
| D+INP ‖ LF − INP+E ‖ P+Di | 78:75 | 5:2 | 3.53 | [-2.41, 9.88] | [-3.95, 11.69] |
| D+Di ‖ LF − D+Di+LF | 77:77 | 2:2 | 0.00 | [-4.50, 4.65] | [-5.75, 5.95] |
| D+Di ‖ LF − INP+E ‖ P+Di | 77:75 | 6:4 | 2.35 | [-4.76, 9.78] | [-6.59, 12.00] |
| D+Di ‖ LF − D+INP+LF | 77:80 | 1:4 | -3.53 | [-8.70, 1.25] | [-10.23, 2.50] |

**Fresh clear (n = 31).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 20:19 | 6:5 | 3.23 | [-17.14, 25.93] | [-22.58, 32.35] |
| D ‖ LF − INP+E ‖ P+Di | 20:23 | 2:5 | -9.68 | [-25.00, 7.14] | [-30.00, 11.76] |
| D ‖ LF − D+INP+LF | 20:22 | 5:7 | -6.45 | [-28.12, 17.40] | [-33.33, 25.00] |
| D+INP ‖ LF − D+INP+LF | 26:22 | 5:1 | 12.90 | [0.00, 30.30] | [-4.76, 35.71] |
| D+INP ‖ LF − INP+E ‖ P+Di | 26:23 | 3:0 | 9.68 | [0.00, 21.74] | [0.00, 26.09] |
| D+Di ‖ LF − D+Di+LF | 25:23 | 4:2 | 6.45 | [-8.11, 23.81] | [-12.12, 29.17] |
| D+Di ‖ LF − INP+E ‖ P+Di | 25:23 | 3:1 | 6.45 | [-5.88, 20.00] | [-9.52, 24.14] |
| D+Di ‖ LF − D+INP+LF | 25:22 | 5:2 | 9.68 | [-6.25, 28.12] | [-10.26, 34.38] |

**Fresh clear + faint (n = 92).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 48:46 | 11:9 | 2.17 | [-7.50, 11.54] | [-10.47, 14.13] |
| D ‖ LF − INP+E ‖ P+Di | 48:51 | 12:15 | -3.26 | [-13.83, 7.14] | [-16.67, 10.23] |
| D ‖ LF − D+INP+LF | 48:49 | 12:13 | -1.09 | [-11.93, 10.00] | [-14.74, 12.90] |
| D+INP ‖ LF − D+INP+LF | 57:49 | 12:4 | 8.70 | [0.93, 17.20] | [-1.32, 19.75] |
| D+INP ‖ LF − INP+E ‖ P+Di | 57:51 | 12:6 | 6.52 | [-2.30, 15.38] | [-4.88, 17.89] |
| D+Di ‖ LF − D+Di+LF | 55:51 | 9:5 | 4.35 | [-2.15, 11.34] | [-3.80, 13.41] |
| D+Di ‖ LF − INP+E ‖ P+Di | 55:51 | 13:9 | 4.35 | [-5.21, 13.59] | [-7.77, 16.09] |
| D+Di ‖ LF − D+INP+LF | 55:49 | 12:6 | 6.52 | [-2.20, 15.73] | [-4.55, 18.28] |

**Fresh wall (n = 28).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 15:18 | 1:4 | -10.71 | [-27.27, 4.00] | [-32.00, 8.00] |
| D ‖ LF − INP+E ‖ P+Di | 15:15 | 4:4 | 0.00 | [-20.59, 20.00] | [-27.27, 25.00] |
| D ‖ LF − D+INP+LF | 15:16 | 2:3 | -3.57 | [-20.00, 11.11] | [-25.93, 15.38] |
| D+INP ‖ LF − D+INP+LF | 17:16 | 1:0 | 3.57 | [0.00, 11.11] | [0.00, 13.64] |
| D+INP ‖ LF − INP+E ‖ P+Di | 17:15 | 3:1 | 7.14 | [-6.25, 22.22] | [-10.00, 26.67] |
| D+Di ‖ LF − D+Di+LF | 19:21 | 1:3 | -7.14 | [-21.74, 6.45] | [-26.32, 10.34] |
| D+Di ‖ LF − INP+E ‖ P+Di | 19:15 | 5:1 | 14.29 | [0.00, 31.82] | [-6.25, 37.14] |
| D+Di ‖ LF − D+INP+LF | 19:16 | 3:0 | 10.71 | [0.00, 22.73] | [0.00, 26.67] |

**Wall-113 (n = 113).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 80:93 | 2:15 | -11.50 | [-18.58, -4.80] | [-20.75, -3.06] |
| D ‖ LF − INP+E ‖ P+Di | 80:90 | 8:18 | -8.85 | [-17.19, -0.83] | [-19.64, 1.82] |
| D ‖ LF − D+INP+LF | 80:96 | 3:19 | -14.16 | [-21.55, -7.07] | [-23.93, -5.22] |
| D+INP ‖ LF − D+INP+LF | 95:96 | 1:2 | -0.88 | [-4.08, 1.87] | [-5.08, 2.70] |
| D+INP ‖ LF − INP+E ‖ P+Di | 95:90 | 8:3 | 4.42 | [-0.98, 10.31] | [-2.68, 12.04] |
| D+Di ‖ LF − D+Di+LF | 96:98 | 3:5 | -1.77 | [-6.61, 3.06] | [-8.11, 4.35] |
| D+Di ‖ LF − INP+E ‖ P+Di | 96:90 | 11:5 | 5.31 | [-1.54, 12.24] | [-3.06, 14.05] |
| D+Di ‖ LF − D+INP+LF | 96:96 | 4:4 | 0.00 | [-4.81, 4.85] | [-6.19, 6.25] |

### Paired differences at r = 8

**First touch (n = 28).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 22:20 | 6:4 | 7.14 | [-17.39, 31.03] | [-25.00, 37.50] |
| D ‖ LF − INP+E ‖ P+Di | 22:22 | 3:3 | 0.00 | [-17.24, 18.18] | [-21.74, 23.08] |
| D ‖ LF − D+INP+LF | 22:22 | 4:4 | 0.00 | [-17.65, 17.86] | [-23.33, 22.73] |
| D+INP ‖ LF − D+INP+LF | 23:22 | 4:3 | 3.57 | [-12.12, 20.00] | [-16.67, 25.00] |
| D+INP ‖ LF − INP+E ‖ P+Di | 23:22 | 2:1 | 3.57 | [-8.00, 16.67] | [-10.64, 20.69] |
| D+Di ‖ LF − D+Di+LF | 26:25 | 2:1 | 3.57 | [-7.69, 16.67] | [-10.64, 20.69] |
| D+Di ‖ LF − INP+E ‖ P+Di | 26:22 | 5:1 | 14.29 | [0.00, 31.25] | [-5.88, 36.36] |
| D+Di ‖ LF − D+INP+LF | 26:22 | 5:1 | 14.29 | [3.23, 28.57] | [0.00, 33.33] |

**First wall (n = 85).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 67:73 | 1:7 | -7.06 | [-13.70, -1.14] | [-15.71, 0.00] |
| D ‖ LF − INP+E ‖ P+Di | 67:77 | 3:13 | -11.76 | [-20.00, -3.80] | [-22.34, -1.37] |
| D ‖ LF − D+INP+LF | 67:80 | 0:13 | -15.29 | [-22.86, -8.14] | [-25.00, -6.41] |
| D+INP ‖ LF − D+INP+LF | 79:80 | 1:2 | -1.18 | [-5.38, 2.56] | [-6.67, 3.75] |
| D+INP ‖ LF − INP+E ‖ P+Di | 79:77 | 4:2 | 2.35 | [-3.28, 8.05] | [-4.76, 9.76] |
| D+Di ‖ LF − D+Di+LF | 77:78 | 1:2 | -1.18 | [-5.10, 2.60] | [-6.41, 3.85] |
| D+Di ‖ LF − INP+E ‖ P+Di | 77:77 | 4:4 | 0.00 | [-6.33, 6.49] | [-8.11, 8.54] |
| D+Di ‖ LF − D+INP+LF | 77:80 | 1:4 | -3.53 | [-8.64, 1.23] | [-10.23, 2.56] |

**Holdout touch (n = 28).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 22:21 | 6:5 | 3.57 | [-19.05, 27.59] | [-25.93, 35.29] |
| D ‖ LF − INP+E ‖ P+Di | 22:24 | 1:3 | -7.14 | [-20.69, 6.90] | [-25.00, 11.54] |
| D ‖ LF − D+INP+LF | 22:23 | 3:4 | -3.57 | [-20.00, 12.12] | [-25.00, 16.67] |
| D+INP ‖ LF − D+INP+LF | 23:23 | 3:3 | 0.00 | [-14.29, 14.29] | [-18.75, 18.75] |
| D+INP ‖ LF − INP+E ‖ P+Di | 23:24 | 0:1 | -3.57 | [-10.34, 0.00] | [-12.50, 0.00] |
| D+Di ‖ LF − D+Di+LF | 26:23 | 4:1 | 10.71 | [-3.85, 27.59] | [-7.69, 33.33] |
| D+Di ‖ LF − INP+E ‖ P+Di | 26:24 | 3:1 | 7.14 | [-5.88, 22.22] | [-9.09, 27.27] |
| D+Di ‖ LF − D+INP+LF | 26:23 | 4:1 | 10.71 | [0.00, 23.33] | [0.00, 27.78] |

**Holdout wall (n = 85).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 65:75 | 1:11 | -11.76 | [-19.57, -4.49] | [-22.08, -2.53] |
| D ‖ LF − INP+E ‖ P+Di | 65:75 | 4:14 | -11.76 | [-20.51, -3.23] | [-23.08, 0.00] |
| D ‖ LF − D+INP+LF | 65:80 | 1:16 | -17.65 | [-25.84, -10.00] | [-28.26, -8.00] |
| D+INP ‖ LF − D+INP+LF | 77:80 | 0:3 | -3.53 | [-7.95, 0.00] | [-9.52, 0.00] |
| D+INP ‖ LF − INP+E ‖ P+Di | 77:75 | 5:3 | 2.35 | [-4.00, 8.97] | [-5.95, 10.99] |
| D+Di ‖ LF − D+Di+LF | 77:77 | 2:2 | 0.00 | [-4.50, 4.65] | [-5.75, 5.95] |
| D+Di ‖ LF − INP+E ‖ P+Di | 77:75 | 6:4 | 2.35 | [-4.76, 9.78] | [-6.59, 12.00] |
| D+Di ‖ LF − D+INP+LF | 77:80 | 1:4 | -3.53 | [-8.70, 1.25] | [-10.23, 2.50] |

**Fresh clear (n = 31).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 21:19 | 6:4 | 6.45 | [-13.16, 28.57] | [-17.86, 36.00] |
| D ‖ LF − INP+E ‖ P+Di | 21:23 | 3:5 | -6.45 | [-23.26, 12.12] | [-27.59, 18.18] |
| D ‖ LF − D+INP+LF | 21:21 | 5:5 | 0.00 | [-19.35, 21.43] | [-24.24, 28.21] |
| D+INP ‖ LF − D+INP+LF | 26:21 | 5:0 | 16.13 | [3.70, 31.03] | [0.00, 36.00] |
| D+INP ‖ LF − INP+E ‖ P+Di | 26:23 | 3:0 | 9.68 | [0.00, 21.74] | [0.00, 26.09] |
| D+Di ‖ LF − D+Di+LF | 26:24 | 4:2 | 6.45 | [-8.82, 22.73] | [-13.04, 28.00] |
| D+Di ‖ LF − INP+E ‖ P+Di | 26:23 | 4:1 | 9.68 | [-3.85, 22.58] | [-8.00, 26.32] |
| D+Di ‖ LF − D+INP+LF | 26:21 | 6:1 | 16.13 | [0.00, 31.43] | [-4.00, 36.36] |

**Fresh clear + faint (n = 92).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 50:46 | 12:8 | 4.35 | [-5.32, 13.73] | [-8.05, 16.44] |
| D ‖ LF − INP+E ‖ P+Di | 50:54 | 13:17 | -4.35 | [-16.22, 6.96] | [-19.28, 10.00] |
| D ‖ LF − D+INP+LF | 50:48 | 13:11 | 2.17 | [-8.08, 12.82] | [-10.87, 15.73] |
| D+INP ‖ LF − D+INP+LF | 58:48 | 13:3 | 10.87 | [3.03, 19.10] | [1.00, 21.43] |
| D+INP ‖ LF − INP+E ‖ P+Di | 58:54 | 12:8 | 4.35 | [-5.32, 13.64] | [-7.97, 16.19] |
| D+Di ‖ LF − D+Di+LF | 57:54 | 10:7 | 3.26 | [-4.30, 11.11] | [-6.19, 13.41] |
| D+Di ‖ LF − INP+E ‖ P+Di | 57:54 | 14:11 | 3.26 | [-7.00, 13.04] | [-10.00, 15.66] |
| D+Di ‖ LF − D+INP+LF | 57:48 | 14:5 | 9.78 | [1.06, 18.82] | [-1.20, 21.18] |

**Fresh wall (n = 28).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 15:18 | 1:4 | -10.71 | [-27.27, 4.00] | [-32.00, 8.00] |
| D ‖ LF − INP+E ‖ P+Di | 15:15 | 4:4 | 0.00 | [-20.59, 20.00] | [-27.27, 25.00] |
| D ‖ LF − D+INP+LF | 15:16 | 2:3 | -3.57 | [-20.00, 11.11] | [-25.93, 15.38] |
| D+INP ‖ LF − D+INP+LF | 17:16 | 1:0 | 3.57 | [0.00, 11.11] | [0.00, 13.64] |
| D+INP ‖ LF − INP+E ‖ P+Di | 17:15 | 3:1 | 7.14 | [-6.25, 22.22] | [-10.00, 26.67] |
| D+Di ‖ LF − D+Di+LF | 19:21 | 1:3 | -7.14 | [-21.74, 6.45] | [-26.32, 10.34] |
| D+Di ‖ LF − INP+E ‖ P+Di | 19:15 | 5:1 | 14.29 | [0.00, 31.82] | [-6.25, 37.14] |
| D+Di ‖ LF − D+INP+LF | 19:16 | 3:0 | 10.71 | [0.00, 22.73] | [0.00, 26.67] |

**Wall-113 (n = 113).**

| Split minus comparator | Hits A:B | A:B only | Δ pp | 95% CI | Family CI |
| --- | --- | --- | --- | --- | --- |
| D ‖ LF − D+LF | 80:93 | 2:15 | -11.50 | [-18.58, -4.80] | [-20.75, -3.06] |
| D ‖ LF − INP+E ‖ P+Di | 80:90 | 8:18 | -8.85 | [-17.19, -0.83] | [-19.64, 1.82] |
| D ‖ LF − D+INP+LF | 80:96 | 3:19 | -14.16 | [-21.55, -7.07] | [-23.93, -5.22] |
| D+INP ‖ LF − D+INP+LF | 94:96 | 1:3 | -1.77 | [-5.56, 1.59] | [-6.80, 2.20] |
| D+INP ‖ LF − INP+E ‖ P+Di | 94:90 | 8:4 | 3.54 | [-2.50, 9.60] | [-4.03, 11.40] |
| D+Di ‖ LF − D+Di+LF | 96:98 | 3:5 | -1.77 | [-6.61, 3.06] | [-8.11, 4.35] |
| D+Di ‖ LF − INP+E ‖ P+Di | 96:90 | 11:5 | 5.31 | [-1.54, 12.24] | [-3.06, 14.05] |
| D+Di ‖ LF − D+INP+LF | 96:96 | 4:4 | 0.00 | [-4.81, 4.85] | [-6.19, 6.25] |

<a id="s10-nomination"></a>

## Table S10. Provenance of the 28 fresh wall sites

The original pool retained 207 centers from four methods; expansion added 166 centers using 18 methods. Blinded reads confirmed 20 and 8 sites in the two draws. Coordinates emitted by multiple detectors have no first-detector ordering. Including the originating 8-px suppression neighborhood broadens overlap further; none of its rejected neighbors had multiple previously retained owners among these sites. All counts below partition the original one-to-one matches.

### Exact originating coordinate

| Method | Joint / 7 | D only / 13 | Non-D only / 8 |
| --- | --- | --- | --- |
| D | 7 | 5 | 3 |
| LF | 3 | 3 | 5 |
| INP | 5 | 3 | 2 |
| P | 3 | 1 | 3 |
| E | 6 | 5 | 5 |
| Di | 6 | 5 | 8 |
| INP+E | 7 | 4 | 5 |
| P+Di | 4 | 4 | 5 |
| E+Di | 7 | 6 | 6 |
| D+INP | 7 | 7 | 3 |
| D+Di | 7 | 10 | 4 |
| D+INP+LF | 7 | 5 | 4 |
| INP+E ‖ P+Di | 6 | 4 | 5 |
| D ‖ LF | 4 | 6 | 5 |
| D+INP ‖ LF | 7 | 5 | 5 |
| D+Di ‖ LF | 7 | 7 | 5 |
| D+Di+LF | 7 | 8 | 6 |
| P+INP | 5 | 3 | 1 |
| D+LF | 6 | 7 | 5 |
| P+INP+Di+E | 6 | 5 | 6 |

### Recovery by nomination source at 32 marks/MP

At the exact originating coordinate, 13 fresh wall sites had only D-containing proposers, seven had both kinds, and eight had only non-D proposers. Entries are hit counts in the three matched fits. Historical Wall-85 nominations use an 8-px cluster definition. Of 85 sites, one was nominated by the prototype same-column residual alone, 68 jointly and 16 by other sources only. Of the latter, nine included another detector, five were rule-only and two were random-only.

| Method | Fresh, non-D only /8 | Fresh, D-proposed /20 | Fresh, all /28 | Historical, no prototype /16 |
|---|---:|---:|---:|---:|
| D+INP ‖ LF | 5/5/5 | 12/12/13 | 17/17/18 | 10/12/8 |
| D+Di ‖ LF | 5/5/5 | 14/13/14 | 19/18/19 | 9/10/9 |
| INP+E ‖ P+Di | 5/4/5 | 10/11/10 | 15/15/15 | 11/11/8 |

Against the ensemble on the eight non-D-only sites, either hybrid had paired differences of 0.0 pp [−40.0, 40.0], +12.5 pp [−33.3, 60.0] and 0.0 pp [−40.0, 40.0], with discordances 1:1, 2:1 and 1:1. The stratified bootstrap retained all 124 surveyed blocks; 19,985 of 20,000 draws contained a positive. These data do not establish equivalence.

### Same-stage suppression neighborhood

| Method | Joint / 17 | D only / 7 | Non-D only / 4 |
| --- | --- | --- | --- |
| D | 12 | 3 | 0 |
| LF | 8 | 0 | 3 |
| INP | 10 | 0 | 0 |
| P | 5 | 0 | 2 |
| E | 13 | 1 | 2 |
| Di | 14 | 1 | 4 |
| INP+E | 14 | 0 | 2 |
| P+Di | 10 | 0 | 3 |
| E+Di | 15 | 1 | 3 |
| D+INP | 15 | 2 | 0 |
| D+Di | 15 | 6 | 0 |
| D+INP+LF | 14 | 1 | 1 |
| INP+E ‖ P+Di | 12 | 0 | 3 |
| D ‖ LF | 11 | 2 | 2 |
| D+INP ‖ LF | 14 | 1 | 2 |
| D+Di ‖ LF | 14 | 3 | 2 |
| D+Di+LF | 14 | 4 | 3 |
| P+INP | 9 | 0 | 0 |
| D+LF | 13 | 3 | 2 |
| P+INP+Di+E | 13 | 1 | 3 |

### Expanded 18-method neighborhood

| Method | Joint / 20 | D only / 6 | Non-D only / 2 |
| --- | --- | --- | --- |
| D | 13 | 2 | 0 |
| LF | 10 | 0 | 1 |
| INP | 10 | 0 | 0 |
| P | 6 | 0 | 1 |
| E | 16 | 0 | 0 |
| Di | 17 | 0 | 2 |
| INP+E | 16 | 0 | 0 |
| P+Di | 12 | 0 | 1 |
| E+Di | 18 | 0 | 1 |
| D+INP | 16 | 1 | 0 |
| D+Di | 16 | 5 | 0 |
| D+INP+LF | 16 | 0 | 0 |
| INP+E ‖ P+Di | 14 | 0 | 1 |
| D ‖ LF | 14 | 1 | 0 |
| D+INP ‖ LF | 17 | 0 | 0 |
| D+Di ‖ LF | 17 | 2 | 0 |
| D+Di+LF | 17 | 3 | 1 |
| P+INP | 9 | 0 | 0 |
| D+LF | 16 | 2 | 0 |
| P+INP+Di+E | 16 | 0 | 1 |

### Overlap among detections in the main evaluation

| Method | Joint / 19 | D only / 5 | Non-D only / 3 | none / 1 |
| --- | --- | --- | --- | --- |
| D | 13 | 2 | 0 | 0 |
| LF | 10 | 0 | 1 | 0 |
| INP | 10 | 0 | 0 | 0 |
| P | 6 | 0 | 1 | 0 |
| E | 16 | 0 | 0 | 0 |
| Di | 17 | 0 | 2 | 0 |
| INP+E | 16 | 0 | 0 | 0 |
| P+Di | 12 | 0 | 1 | 0 |
| E+Di | 17 | 0 | 2 | 0 |
| D+INP | 16 | 1 | 0 | 0 |
| D+Di | 16 | 5 | 0 | 0 |
| D+INP+LF | 16 | 0 | 0 | 0 |
| INP+E ‖ P+Di | 14 | 0 | 1 | 0 |
| D ‖ LF | 14 | 1 | 0 | 0 |
| D+INP ‖ LF | 17 | 0 | 0 | 0 |
| D+Di ‖ LF | 17 | 2 | 0 | 0 |
| D+Di+LF | 17 | 3 | 1 | 0 |
| P+INP | 9 | 0 | 0 | 0 |
| D+LF | 16 | 2 | 0 | 0 |
| P+INP+Di+E | 16 | 0 | 1 | 0 |

### Original draw and expansion draw

| Method | Expansion / 8 | Original / 20 |
| --- | --- | --- |
| D | 0 | 15 |
| LF | 1 | 10 |
| INP | 0 | 10 |
| P | 1 | 6 |
| E | 0 | 16 |
| Di | 3 | 16 |
| INP+E | 0 | 16 |
| P+Di | 1 | 12 |
| E+Di | 2 | 17 |
| D+INP | 0 | 17 |
| D+Di | 4 | 17 |
| D+INP+LF | 0 | 16 |
| INP+E ‖ P+Di | 1 | 14 |
| D ‖ LF | 0 | 15 |
| D+INP ‖ LF | 0 | 17 |
| D+Di ‖ LF | 0 | 19 |
| D+Di+LF | 3 | 18 |
| P+INP | 0 | 9 |
| D+LF | 2 | 16 |
| P+INP+Di+E | 1 | 16 |

<a id="s11-failure-modes"></a>

## Table S11. Failure modes and calibration alarm concentration

Each hybrid missed five clear touching sites at 243 marks. Four per hybrid appeared when their respective lists continued; the other site shared a mark with a positive closer to it.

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

The four continued ranks were 248, 472, 512 and 704 for the INP hybrid and 347, 450, 488 and 672 for the Di hybrid. In both lists, rank 4 matched the nearer positive t27, leaving t28 without a mark.

### Concentration of D calibration alarms

| Anonymized block | r = 0 marks | r = 8 marks | Median absolute residual | Gradient-associated marks |
| --- | --- | --- | --- | --- |
| Burst Block #1 | 145 | 114 | 6.76 | 145 |
| Burst Block #2 | 60 | 54 | 4.14 | 60 |
| Burst Block #3 | 49 | 45 | 4.06 | 49 |
| Burst Block #4 | 33 | 32 | 5.03 | 33 |
| Burst Block #5 | 27 | 23 | 4.49 | 26 |

The top five account for 314/498 marks (63.1%) at r = 0 and 268/450 (59.6%) at r = 8. Adding reference gradients to a fit outside the held-out center at least halved central residual energy versus both uncorrected and intensity-only comparisons for 313/314 raw marks. This displacement-like signature does not identify a physical cause. Individual burst marks were not reader-adjudicated as false positives.

Representative crops appear in Fig. S1 of the PDF Supplementary Material and are omitted from the public repository due to proprietary-data restrictions.

<a id="s12-model-fits-and-q1"></a>

## Table S12. Three-seed replication, guarded re-fire and repeat-differenced controls

The three fits pair PatchCore (P), EfficientAD-S (E), INP-Former (I) and Dinomaly (Di) as P11/E647/I631/Di647, P12/E648/I632/Di648 and P13/E649/I633/Di649. Triplets 1, 2 and 3 follow this order throughout. All four constituents of INP+E ‖ P+Di vary together. Every INP-Former fit in these triplets uses a four-block hard-mining microbatch. The later global and strip-excluding fits were trained independently.

Cells give the mean ± sample SD across the three fitted triplets, followed by the observed range. The same verified sites enter all three evaluations. The machine-readable table also provides the three fit-specific observations.

### First and holdout site recovery

| Method | First touch | First wall | Holdout touch | Holdout wall |
| --- | --- | --- | --- | --- |
| P | 18.00 ± 0.00 [18, 18] | 34.67 ± 1.15 [34, 36] | 17.67 ± 1.15 [17, 19] | 31.00 ± 1.00 [30, 32] |
| E | 13.67 ± 0.58 [13, 14] | 69.00 ± 1.73 [68, 71] | 13.33 ± 0.58 [13, 14] | 68.33 ± 1.15 [67, 69] |
| INP | 13.67 ± 1.53 [12, 15] | 68.33 ± 2.52 [66, 71] | 12.00 ± 1.00 [11, 13] | 61.33 ± 7.37 [53, 67] |
| Di | 21.00 ± 0.00 [21, 21] | 73.67 ± 0.58 [73, 74] | 21.67 ± 1.15 [21, 23] | 72.33 ± 0.58 [72, 73] |
| D+INP ‖ LF | 23.00 ± 0.00 [23, 23] | 77.33 ± 2.08 [75, 79] | 23.33 ± 0.58 [23, 24] | 76.67 ± 2.52 [74, 79] |
| D+INP+LF | 21.33 ± 0.58 [21, 22] | 79.33 ± 1.15 [78, 80] | 22.67 ± 0.58 [22, 23] | 79.00 ± 1.73 [77, 80] |
| D+Di ‖ LF | 26.00 ± 0.00 [26, 26] | 77.33 ± 0.58 [77, 78] | 25.33 ± 0.58 [25, 26] | 77.33 ± 0.58 [77, 78] |
| D+Di+LF | 24.67 ± 0.58 [24, 25] | 78.00 ± 0.00 [78, 78] | 23.33 ± 0.58 [23, 24] | 77.33 ± 0.58 [77, 78] |
| D+INP | 16.67 ± 0.58 [16, 17] | 80.33 ± 0.58 [80, 81] | 17.33 ± 0.58 [17, 18] | 79.00 ± 1.73 [77, 80] |
| D+Di | 20.00 ± 0.00 [20, 20] | 80.00 ± 0.00 [80, 80] | 19.00 ± 0.00 [19, 19] | 80.00 ± 0.00 [80, 80] |
| INP+E | 16.67 ± 0.58 [16, 17] | 78.00 ± 1.00 [77, 79] | 17.00 ± 1.00 [16, 18] | 75.67 ± 1.15 [75, 77] |
| P+Di | 20.67 ± 1.53 [19, 22] | 66.67 ± 1.53 [65, 68] | 20.33 ± 0.58 [20, 21] | 62.33 ± 0.58 [62, 63] |
| E+Di | 19.33 ± 0.58 [19, 20] | 77.33 ± 0.58 [77, 78] | 19.33 ± 1.15 [18, 20] | 76.00 ± 0.00 [76, 76] |
| INP+E ‖ P+Di | 21.33 ± 2.08 [19, 23] | 75.00 ± 2.00 [73, 77] | 23.00 ± 1.00 [22, 24] | 72.67 ± 2.08 [71, 75] |

### Fresh sites and Wall-113

| Method | Fresh clear | Fresh clear + faint | Fresh-28 wall | Wall-113 |
| --- | --- | --- | --- | --- |
| P | 14.00 ± 1.00 [13, 15] | 30.00 ± 1.00 [29, 31] | 6.00 ± 1.00 [5, 7] | 37.00 ± 1.73 [36, 39] |
| E | 11.00 ± 0.00 [11, 11] | 29.67 ± 0.58 [29, 30] | 16.33 ± 1.53 [15, 18] | 84.67 ± 0.58 [84, 85] |
| INP | 11.67 ± 1.15 [11, 13] | 24.33 ± 2.89 [21, 26] | 10.00 ± 0.00 [10, 10] | 71.33 ± 7.37 [63, 77] |
| Di | 21.00 ± 1.00 [20, 22] | 53.67 ± 1.15 [53, 55] | 18.67 ± 0.58 [18, 19] | 91.00 ± 1.00 [90, 92] |
| D+INP ‖ LF | 26.00 ± 0.00 [26, 26] | 56.33 ± 2.08 [54, 58] | 17.33 ± 0.58 [17, 18] | 94.00 ± 2.00 [92, 96] |
| D+INP+LF | 21.33 ± 0.58 [21, 22] | 49.00 ± 1.00 [48, 50] | 17.00 ± 1.00 [16, 18] | 96.00 ± 1.00 [95, 97] |
| D+Di ‖ LF | 26.00 ± 0.00 [26, 26] | 57.00 ± 0.00 [57, 57] | 18.67 ± 0.58 [18, 19] | 96.00 ± 0.00 [96, 96] |
| D+Di+LF | 24.00 ± 0.00 [24, 24] | 53.33 ± 0.58 [53, 54] | 21.00 ± 0.00 [21, 21] | 98.33 ± 0.58 [98, 99] |
| D+INP | 15.67 ± 0.58 [15, 16] | 35.33 ± 1.53 [34, 37] | 17.67 ± 1.15 [17, 19] | 96.67 ± 0.58 [96, 97] |
| D+Di | 19.33 ± 0.58 [19, 20] | 44.67 ± 0.58 [44, 45] | 21.00 ± 0.00 [21, 21] | 101.00 ± 0.00 [101, 101] |
| INP+E | 13.67 ± 0.58 [13, 14] | 36.33 ± 1.15 [35, 37] | 16.67 ± 0.58 [16, 17] | 92.33 ± 0.58 [92, 93] |
| P+Di | 17.67 ± 1.53 [16, 19] | 48.00 ± 2.00 [46, 50] | 13.00 ± 0.00 [13, 13] | 75.33 ± 0.58 [75, 76] |
| E+Di | 19.67 ± 0.58 [19, 20] | 50.00 ± 1.00 [49, 51] | 19.67 ± 0.58 [19, 20] | 95.67 ± 0.58 [95, 96] |
| INP+E ‖ P+Di | 23.00 ± 1.00 [22, 24] | 52.33 ± 1.53 [51, 54] | 15.00 ± 0.00 [15, 15] | 87.67 ± 2.08 [86, 90] |

### Guarded Q1 across the three triplets

The thresholds use 760 guarded calibration blocks. The same 707 eligible overlap pairs define same-object and wrong-object re-fire. ΔR is the same-object percentage minus the wrong-object percentage.

| Method | Marks | Same % | Wrong % | ΔR (pp) |
| --- | --- | --- | --- | --- |
| P | 259.33 ± 8.50 [251, 268] | 77.24 ± 0.65 [76.83, 77.99] | 28.03 ± 2.52 [26.12, 30.89] | 49.20 ± 3.00 [45.95, 51.87] |
| E | 401.67 ± 7.51 [393, 406] | 57.34 ± 0.32 [57.00, 57.64] | 16.64 ± 3.61 [13.55, 20.61] | 40.70 ± 3.86 [36.39, 43.84] |
| INP | 321.67 ± 23.76 [306, 349] | 51.48 ± 2.19 [49.03, 53.27] | 20.77 ± 3.44 [18.06, 24.64] | 30.71 ± 3.08 [27.51, 33.66] |
| Di | 304.67 ± 4.73 [301, 310] | 70.47 ± 1.25 [69.03, 71.29] | 17.73 ± 0.89 [16.83, 18.60] | 52.75 ± 1.60 [51.29, 54.46] |
| D+INP ‖ LF | 311.00 ± 12.49 [301, 325] | 65.69 ± 0.84 [64.78, 66.45] | 1.71 ± 0.12 [1.63, 1.85] | 63.98 ± 0.85 [63.12, 64.82] |
| D+INP+LF | 316.00 ± 9.85 [308, 327] | 67.20 ± 0.71 [66.45, 67.86] | 0.53 ± 0.17 [0.32, 0.64] | 66.67 ± 0.86 [65.81, 67.53] |
| D+Di ‖ LF | 319.00 ± 12.49 [309, 333] | 71.17 ± 0.52 [70.57, 71.52] | 1.67 ± 0.12 [1.59, 1.80] | 69.50 ± 0.64 [68.77, 69.90] |
| D+Di+LF | 320.33 ± 2.89 [317, 322] | 73.99 ± 0.95 [73.29, 75.08] | 0.10 ± 0.18 [0.00, 0.31] | 73.89 ± 1.03 [73.29, 75.08] |
| D+INP | 347.33 ± 15.37 [337, 365] | 56.24 ± 3.28 [54.01, 60.00] | 1.44 ± 0.06 [1.37, 1.48] | 54.80 ± 3.34 [52.52, 58.63] |
| D+Di | 360.67 ± 1.15 [360, 362] | 68.39 ± 0.92 [67.78, 69.44] | 0.28 ± 0.00 [0.28, 0.28] | 68.12 ± 0.91 [67.50, 69.17] |
| INP+E | 345.00 ± 31.76 [318, 380] | 61.80 ± 1.22 [61.05, 63.21] | 19.99 ± 0.24 [19.81, 20.26] | 41.81 ± 1.39 [40.79, 43.40] |
| P+Di | 280.67 ± 13.50 [267, 294] | 79.12 ± 0.95 [78.29, 80.15] | 21.93 ± 2.46 [19.57, 24.49] | 57.19 ± 2.40 [54.42, 58.72] |
| E+Di | 325.33 ± 7.23 [317, 330] | 74.50 ± 0.51 [74.16, 75.08] | 13.63 ± 0.06 [13.56, 13.68] | 60.87 ± 0.56 [60.49, 61.51] |
| INP+E ‖ P+Di | 265.67 ± 20.55 [246, 287] | 73.61 ± 3.02 [70.83, 76.83] | 13.71 ± 2.40 [11.74, 16.38] | 59.90 ± 3.58 [56.79, 63.82] |

### Split minus sum within each fitted triplet

Each dual queue is paired with the sum of the same three components. Intervals use 20,000 paired percentile resamples of survey blocks within draw strata, including blocks with no verified positives. They condition on the fit and the verified sites. Fresh clear and clear-or-faint use K = 243 marks (31 and 92 sites); Wall-113 uses the 32 marks/MP cut (113 sites).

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

The means and their intervals condition on these three fitted models. The fit range describes variation across fits. The interval measures uncertainty from resampling evaluation blocks.

| Endpoint | Split minus sum | Three-fit mean (pp) | Conditional 95% |
| --- | --- | --- | --- |
| Fresh clear | D+INP ‖ LF − D+INP+LF | +15.05 | [2.15, 31.03] |
| Fresh clear | D+Di ‖ LF − D+Di+LF | +6.45 | [-8.82, 22.73] |
| Clear or faint | D+INP ‖ LF − D+INP+LF | +7.97 | [0.00, 16.45] |
| Clear or faint | D+Di ‖ LF − D+Di+LF | +3.99 | [-2.93, 11.24] |
| Wall-113 | D+INP ‖ LF − D+INP+LF | -1.77 | [-5.06, 1.31] |
| Wall-113 | D+Di ‖ LF − D+Di+LF | -2.06 | [-6.42, 2.19] |

### Hybrid minus four-model ensemble

Each cell gives the hybrid minus INP+E ‖ P+Di in triplet order. Positive hit differences favor the hybrid. Q1 mark differences are counts, and the three re-fire differences are percentage points.

| Endpoint | D+INP ‖ LF | D+Di ‖ LF |
| --- | --- | --- |
| First touch | +1, +0, +4 | +4, +3, +7 |
| First wall | +2, +3, +2 | +0, +2, +5 |
| Holdout touch | -1, +1, +1 | +2, +2, +3 |
| Holdout wall | +2, +7, +3 | +2, +6, +6 |
| Fresh clear | +3, +4, +2 | +3, +4, +2 |
| Fresh clear + faint | +4, +6, +2 | +3, +6, +5 |
| Fresh-28 wall | +2, +2, +3 | +4, +3, +4 |
| Wall-113 | +4, +9, +6 | +6, +9, +10 |

| Endpoint | D+INP ‖ LF | D+Di ‖ LF |
| --- | --- | --- |
| Δ Marks | +61, +38, +37 | +87, +28, +45 |
| Δ same-object rate | -10.38, -7.32, -6.05 | -6.26, -1.74, +0.69 |
| Δ wrong-object rate | -11.38, -14.53, -10.08 | -11.21, -14.79, -10.12 |
| Δ net re-fire | +1.00, +7.21, +4.03 | +4.95, +13.05, +10.81 |

### Hybrid minus four-model ensemble: paired intervals by fit

A denotes the hybrid and B the four-model ensemble. Differences and intervals are percentage points. Marginal intervals use 20,000 stratified block resamples. The last column adjusts for four comparisons.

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

The means and their intervals condition on these three fitted models. The fit range describes variation across fits. The interval measures uncertainty from resampling evaluation blocks.

| Endpoint | Hybrid | Three-fit mean (pp) | Conditional 95% |
| --- | --- | --- | --- |
| Wall-113 | D+INP ‖ LF | +5.60 | [0.88, 10.59] |
| Wall-113 | D+Di ‖ LF | +7.37 | [1.41, 13.71] |
| Fresh clear | D+INP ‖ LF | +9.68 | [1.90, 19.23] |
| Fresh clear | D+Di ‖ LF | +9.68 | [-3.70, 21.43] |
| Clear or faint | D+INP ‖ LF | +4.35 | [-4.47, 12.88] |
| Clear or faint | D+Di ‖ LF | +5.07 | [-4.49, 14.13] |

### Repeat-differenced learned maps with an LF queue

Each learned map is differenced against its six donors before fitting its empirical tail. The learned sum and LF each receive 16 marks/MP before pooled 8-pixel suppression. The guarded Q1 control uses 760 calibration blocks and 707 eligible pairs. Paired differences in net re-fire use 20,000 resamples of 280 rotation groups. The comparators are the Table S4 deployment rows.

| Method | Marks | Same | Wrong | Same % | Wrong % | ΔR (pp) |
| --- | --- | --- | --- | --- | --- | --- |
| D+INP ‖ LF | 314 | 209 | 5 | 66.56 | 1.59 | 64.97 |
| D+Di ‖ LF | 332 | 235 | 6 | 70.78 | 1.81 | 68.98 |
| diff(E+Di) ‖ LF | 256 | 193 | 3 | 75.39 | 1.17 | 74.22 |
| diff(P+Di) ‖ LF | 201 | 149 | 3 | 74.13 | 1.49 | 72.64 |

| Learned queues | Deployment comparator | Δ net re-fire (pp) | Rotation-group 95% CI (pp) |
| --- | --- | --- | --- |
| diff(E+Di) ‖ LF | D+INP ‖ LF | +9.25 | [4.63, 14.63] |
| diff(E+Di) ‖ LF | D+Di ‖ LF | +5.24 | [1.33, 9.72] |
| diff(P+Di) ‖ LF | D+INP ‖ LF | +7.67 | [1.71, 14.08] |
| diff(P+Di) ‖ LF | D+Di ‖ LF | +3.66 | [-1.75, 9.18] |

### Matched P1 contrast control

Both branch thresholds were refitted on the same 256 registered blocks for each method. Half contrast, full contrast and sham use the same 170 placements from 79 source blocks. Differences are relative to the refitted D+Di ‖ LF. The paired 95% intervals resample source blocks 20,000 times.

| Method | Half /170 | Full /170 | Sham /170 |
| --- | --- | --- | --- |
| D+Di ‖ LF | 70 | 159 | 18 |
| diff(E+Di) ‖ LF | 50 | 163 | 21 |
| diff(P+Di) ‖ LF | 20 | 153 | 15 |

| Learned queues | Contrast | Learned only | Comparator only | Δ hits (pp) | Source-block 95% CI (pp) |
| --- | --- | --- | --- | --- | --- |
| diff(E+Di) ‖ LF | Half | 8 | 28 | -11.8 | [-19.9, -3.8] |
| diff(E+Di) ‖ LF | Full | 6 | 2 | +2.4 | [-1.2, 6.6] |
| diff(E+Di) ‖ LF | Sham | 10 | 7 | +1.8 | [-3.8, 7.3] |
| diff(P+Di) ‖ LF | Half | 1 | 51 | -29.4 | [-38.1, -21.2] |
| diff(P+Di) ‖ LF | Full | 4 | 10 | -3.5 | [-8.9, 1.7] |
| diff(P+Di) ‖ LF | Sham | 9 | 12 | -1.8 | [-8.9, 4.7] |

### Resident RTX 5060 wall-clock timing

Three warm trials used 20 adjacent registered queries with both learned networks and the LF encoder resident. Timing runs from registered input to the final queue merge. Naive scoring recomputes the query and six donor maps. The cached path starts with six boundary blocks, writes one new pair of maps per query and reads seven maps per model. Decoding, registration, model loading and offline fitting are excluded. Disk reads can use the operating system cache. The final marks and scores agreed on all 20 queries.

| Learned queues | Mode | Trials (ms/block) | Median (ms/block) | Projected hours | Marks |
| --- | --- | --- | --- | --- | --- |
| diff(E+Di) ‖ LF | naive | 1926.75, 1933.42, 1945.88 | 1933.42 | 96.63 | 10 |
| diff(E+Di) ‖ LF | cached | 322.30, 317.89, 325.20 | 322.30 | 16.11 | 10 |
| diff(P+Di) ‖ LF | naive | 1472.21, 1473.16, 1471.65 | 1472.21 | 73.58 | 9 |
| diff(P+Di) ‖ LF | cached | 258.33, 264.40, 258.85 | 258.85 | 12.94 | 9 |

Hours project the median to 179,927 registered blocks. Two float32 maps per block require 21,899,275,024 bytes (20.40 GiB) for the full-roll cache. The seven maps per model occupy 851,984 bytes for both models before temporary arrays.

### L40S fitting and numerical stability

The BF16 Dinomaly fit at seed 648 first produced a nonfinite gradient before update 1,406. The safeguarded decoder replays rejected updates in FP32 with the same four inputs and saved dropout state. Each fit uses StableAdamW, the cosine hard-mining loss and 4,096 scheduled updates. Four of eight new Dinomaly fits needed replay. Seed 648 required 46, 82 and 247 retries for the global, B and C fits. Seed 649 required three for holdout A. The other four fits completed with zero retries.

The original seed-647 reference uses the archived H100 head. An L40S same-seed control required zero retries. Across 1,268 archived blocks the median within-block score-map correlation was 0.9917 (minimum 0.9832). The median block mean absolute score difference was 0.000618.

| Model | Seed | Fit | Fit s | Inference s | Blocks | Fit GiB | Inference GiB | FP32 retries |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E | 648 | A | 137.79 | 12.54 | 790 | 1.04 | 0.90 | 0 |
| E | 648 | B | 140.94 | 12.13 | 777 | 1.04 | 0.90 | 0 |
| E | 648 | C | 136.73 | 12.01 | 765 | 1.04 | 0.90 | 0 |
| E | 649 | A | 136.82 | 11.99 | 790 | 1.04 | 0.90 | 0 |
| E | 649 | B | 137.84 | 12.00 | 777 | 1.04 | 0.90 | 0 |
| E | 649 | C | 141.16 | 12.06 | 765 | 1.04 | 0.90 | 0 |
| INP | 632 | global | 138.71 | 78.70 | 4257 | 25.22 | 4.10 | 0 |
| INP | 632 | A | 139.37 | 15.83 | 790 | 25.22 | 4.10 | 0 |
| INP | 632 | B | 140.80 | 15.34 | 777 | 25.22 | 4.10 | 0 |
| INP | 632 | C | 129.24 | 15.63 | 765 | 25.22 | 4.10 | 0 |
| INP | 633 | global | 136.89 | 75.76 | 4257 | 25.22 | 4.10 | 0 |
| INP | 633 | A | 137.46 | 15.83 | 790 | 25.22 | 4.10 | 0 |
| INP | 633 | B | 139.25 | 15.71 | 777 | 25.22 | 4.10 | 0 |
| INP | 633 | C | 131.90 | 15.40 | 765 | 25.22 | 4.10 | 0 |
| Di | 647 | global | 203.00 | 206.45 | 4257 | 33.91 | 3.07 | 0 |
| Di | 648 | global | 209.13 | 204.19 | 4257 | 34.53 | 3.08 | 46 |
| Di | 648 | A | 214.73 | 37.42 | 790 | 33.91 | 3.07 | 0 |
| Di | 648 | B | 213.95 | 38.48 | 777 | 34.53 | 3.08 | 82 |
| Di | 648 | C | 215.96 | 36.87 | 765 | 34.53 | 3.08 | 247 |
| Di | 649 | global | 211.75 | 204.48 | 4257 | 33.91 | 3.07 | 0 |
| Di | 649 | A | 206.33 | 37.89 | 790 | 34.52 | 3.08 | 3 |
| Di | 649 | B | 213.11 | 38.11 | 777 | 33.91 | 3.07 | 0 |
| Di | 649 | C | 207.84 | 36.44 | 765 | 33.91 | 3.07 | 0 |

### Earlier conditional and hardware comparisons

The earlier sensitivity checks below used the training schedules stated in each subsection. PatchCore varied its sampled memory (50,000 entries across 512 blocks) with the projection and encoder held fixed. Each new seed covers one global and three strip-excluding fits. EfficientAD-S and INP-Former cover global First/Fresh and guarded Q1 only. Di remains fixed in the conditional ensemble results.

### Earlier PatchCore fits · seeds 11, 12, 13

| Method | Table V endpoint | Three counts | Mean ± SD [min, max] |
| --- | --- | --- | --- |
| P | First touch | 18,18,18 | 18.00 ± 0.00 [18.00, 18.00] |
| P | First wall | 34,34,36 | 34.67 ± 1.15 [34.00, 36.00] |
| P | Holdout touch | 17,19,17 | 17.67 ± 1.15 [17.00, 19.00] |
| P | Holdout wall | 32,31,30 | 31.00 ± 1.00 [30.00, 32.00] |
| P | Fresh clear | 13,14,15 | 14.00 ± 1.00 [13.00, 15.00] |
| P | Fresh clear + faint | 29,30,31 | 30.00 ± 1.00 [29.00, 31.00] |
| P | Fresh wall | 7,5,6 | 6.00 ± 1.00 [5.00, 7.00] |
| P | Wall-113 | 39,36,36 | 37.00 ± 1.73 [36.00, 39.00] |

| Q1 outcome | Three values | Mean ± SD [min, max] |
| --- | --- | --- |
| marks | 251.00, 259.00, 268.00 | 259.33 ± 8.50 [251.00, 268.00] |
| same | 193.00, 199.00, 209.00 | 200.33 ± 8.08 [193.00, 209.00] |
| same (%) | 76.89, 76.83, 77.99 | 77.24 ± 0.65 [76.83, 77.99] |
| wrong | 68.00, 80.00, 70.00 | 72.67 ± 6.43 [68.00, 80.00] |
| wrong (%) | 27.09, 30.89, 26.12 | 28.03 ± 2.52 [26.12, 30.89] |
| ΔR (pp) | 49.80, 45.95, 51.87 | 49.20 ± 3.00 [45.95, 51.87] |

### Earlier INP-Former fits · seeds 631, 632, 633

| Method | Table V endpoint | Three counts | Mean ± SD [min, max] |
| --- | --- | --- | --- |
| INP | First touch | 14,9,14 | 12.33 ± 2.89 [9.00, 14.00] |
| INP | First wall | 68,53,65 | 62.00 ± 7.94 [53.00, 68.00] |
| INP | Fresh clear | 11,12,9 | 10.67 ± 1.53 [9.00, 12.00] |
| INP | Fresh clear + faint | 26,16,23 | 21.67 ± 5.13 [16.00, 26.00] |
| INP | Fresh wall | 10,5,11 | 8.67 ± 3.21 [5.00, 11.00] |
| D+INP ‖ LF | First touch | 23,23,23 | 23.00 ± 0.00 [23.00, 23.00] |
| D+INP ‖ LF | First wall | 79,73,76 | 76.00 ± 3.00 [73.00, 79.00] |
| D+INP ‖ LF | Fresh clear | 26,26,26 | 26.00 ± 0.00 [26.00, 26.00] |
| D+INP ‖ LF | Fresh clear + faint | 58,52,56 | 55.33 ± 3.06 [52.00, 58.00] |
| D+INP ‖ LF | Fresh wall | 17,15,19 | 17.00 ± 2.00 [15.00, 19.00] |
| D+INP+LF | First touch | 22,21,24 | 22.33 ± 1.53 [21.00, 24.00] |
| D+INP+LF | First wall | 80,78,78 | 78.67 ± 1.15 [78.00, 80.00] |
| D+INP+LF | Fresh clear | 21,24,22 | 22.33 ± 1.53 [21.00, 24.00] |
| D+INP+LF | Fresh clear + faint | 48,49,50 | 49.00 ± 1.00 [48.00, 50.00] |
| D+INP+LF | Fresh wall | 16,17,17 | 16.67 ± 0.58 [16.00, 17.00] |

### Earlier EfficientAD-S fits · seeds 647, 648, 649

| Method | Table V endpoint | Three counts | Mean ± SD [min, max] |
| --- | --- | --- | --- |
| E | First touch | 14,14,13 | 13.67 ± 0.58 [13.00, 14.00] |
| E | First wall | 68,68,71 | 69.00 ± 1.73 [68.00, 71.00] |
| E | Fresh clear | 11,11,11 | 11.00 ± 0.00 [11.00, 11.00] |
| E | Fresh clear + faint | 29,30,30 | 29.67 ± 0.58 [29.00, 30.00] |
| E | Fresh wall | 16,15,18 | 16.33 ± 1.53 [15.00, 18.00] |

| Q1 outcome | Three values | Mean ± SD [min, max] |
| --- | --- | --- |
| marks | 393.00, 406.00, 406.00 | 401.67 ± 7.51 [393.00, 406.00] |
| same | 224.00, 233.00, 234.00 | 230.33 ± 5.51 [224.00, 234.00] |
| same (%) | 57.00, 57.39, 57.64 | 57.34 ± 0.32 [57.00, 57.64] |
| wrong | 81.00, 55.00, 64.00 | 66.67 ± 13.20 [55.00, 81.00] |
| wrong (%) | 20.61, 13.55, 15.76 | 16.64 ± 3.61 [13.55, 20.61] |
| ΔR (pp) | 36.39, 43.84, 41.87 | 40.70 ± 3.86 [36.39, 43.84] |

### Earlier RTX 5060 fits and timing

| Run (RTX 5060) | Fit (s) | Inference (s) | Inferred blocks | Peak fit allocated GiB | Peak inference allocated GiB |
| --- | --- | --- | --- | --- | --- |
| P 12 pilot | 4.09 | 1.23 | 64 | 0.43 | 0.44 |
| P 11 global | 7.83 | 159.67 | 4257 | 0.43 | 0.44 |
| P 11 holdout A | 7.44 | 29.85 | 790 | 0.44 | 0.44 |
| P 11 holdout B | 7.41 | 29.12 | 777 | 0.44 | 0.44 |
| P 11 holdout C | 7.38 | 28.60 | 765 | 0.44 | 0.44 |
| P 12 global | 3.49 | 73.33 | 4257 | 0.43 | 0.44 |
| P 12 holdout A | 3.80 | 13.92 | 790 | 0.43 | 0.44 |
| P 12 holdout B | 3.44 | 13.44 | 777 | 0.44 | 0.44 |
| P 12 holdout C | 3.35 | 13.70 | 765 | 0.44 | 0.44 |
| P 13 global | 3.29 | 82.58 | 4257 | 0.44 | 0.44 |
| P 13 holdout A | 3.81 | 14.75 | 790 | 0.44 | 0.44 |
| P 13 holdout B | 3.79 | 14.45 | 777 | 0.44 | 0.44 |
| P 13 holdout C | 3.58 | 14.20 | 765 | 0.44 | 0.44 |
| INP 632 global | 618.43 | 322.94 | 4257 | 2.86 | 0.96 |
| INP 633 global | 635.01 | 325.64 | 4257 | 2.86 | 0.96 |
| E 648 global | 516.92 | 233.16 | 4257 | 1.04 | 0.38 |
| E 649 global | 667.68 | 241.59 | 4257 | 1.04 | 0.38 |

GPU peaks are PyTorch allocator measurements. The H100 and RTX 5060 timing boundaries differ as detailed below.

Completed local fits plus model inference total 68.46 run-minutes across processes (including the original-seed PatchCore control; excluding pilots, rank fitting, map replays and waiting). Model-specific measured totals in minutes: P 9.10, E 27.66, I 31.70.

The INP pilot completed 16 updates in 9.07 s (2.86 GiB peak); the EfficientAD-S pilot completed 64 in 7.58 s (1.04 GiB peak). The unchanged Dinomaly cache requested a single 9.25-GiB allocation on the 7.96-GiB RTX 5060 (5.72 GiB free, 3.50 GiB allocator limit). It failed before the first update, 4.89 s into the pilot, at a measured 1.78 GiB peak. The later L40S fits are reported above.

### Four-model conditional reruns

P and E varied with INP and Di fixed. Treat this as conditional model-seed sensitivity.

| Endpoint | Three outcomes | Mean ± SD [min, max] |
| --- | --- | --- |
| First touch | 22.00, 24.00, 20.00 | 22.00 ± 2.00 [20.00, 24.00] |
| First wall | 77.00, 77.00, 77.00 | 77.00 ± 0.00 [77.00, 77.00] |
| Fresh clear | 23.00, 22.00, 23.00 | 22.67 ± 0.58 [22.00, 23.00] |
| Fresh clear + faint | 54.00, 52.00, 51.00 | 52.33 ± 1.53 [51.00, 54.00] |
| Fresh wall | 15.00, 14.00, 15.00 | 14.67 ± 0.58 [14.00, 15.00] |
| marks | 246.00, 257.00, 264.00 | 255.67 ± 9.07 [246.00, 264.00] |
| same | 189.00, 189.00, 192.00 | 190.00 ± 1.73 [189.00, 192.00] |
| wrong | 32.00, 37.00, 39.00 | 36.00 ± 3.61 [32.00, 39.00] |
| same (%) | 76.83, 73.54, 72.73 | 74.37 ± 2.17 [72.73, 76.83] |
| wrong (%) | 13.01, 14.40, 14.77 | 14.06 ± 0.93 [13.01, 14.77] |
| ΔR (pp) | 63.82, 59.14, 57.95 | 60.31 ± 3.10 [57.95, 63.82] |

### Earlier INP-Former microbatch comparison

All fits used the same 512 training blocks, 64 validation blocks, frozen encoder checkpoint, effective batch of four, optimizer and stopping rule. Seed 631 ran on an H100 with cached encoder features and a four-block microbatch. Seeds 632 and 633 ran on the RTX 5060 with four single-block backward passes per update. The official gradient hook normalizes the hard-mining weights over its current microbatch. This changes the gradient weighting as well as the execution hardware. Only the two local fits isolate the seed under one implementation.

| INP seed | Updates | Training loss, first / last 32 | Validation at 0 / 128 / final | Plateau |
| --- | --- | --- | --- | --- |
| 631 | 1024 | 0.5282 / 0.1429 | 1.1787 / 0.2540 / 0.1395 | False |
| 632 | 1024 | 0.5256 / 0.1524 | 1.1645 / 0.2293 / 0.1472 | False |
| 633 | 1024 | 0.5338 / 0.1391 | 1.1991 / 0.2507 / 0.1362 | False |

| Update | Validation loss, 631 | 632 | 633 |
| --- | --- | --- | --- |
| 0 | 1.1787 | 1.1645 | 1.1991 |
| 128 | 0.2540 | 0.2293 | 0.2507 |
| 256 | 0.1964 | 0.1773 | 0.1911 |
| 384 | 0.1705 | 0.1658 | 0.1662 |
| 512 | 0.1571 | 0.1646 | 0.1605 |
| 640 | 0.1465 | 0.1609 | 0.1476 |
| 768 | 0.1468 | 0.1671 | 0.1397 |
| 896 | 0.1451 | 0.1502 | 0.1363 |
| 1024 | 0.1395 | 0.1472 | 0.1362 |

The archived H100 run took 239.54 s and recorded 25.27 GiB peak allocated for training plus scoring the three original evaluation arrays (19,600 blocks). The local timing table covers training and a different inference workload of 4,257 blocks.

The plateau criterion is three successive validation changes of at most 2% after update 512, measured every 128 updates.

Q1 uses 760 guarded calibration blocks and the 707 eligible same/wrong-object pairs at radius 8. For all three fits the INP ranks and queue thresholds are refitted. The released strict dual queues span 1.5-1.8% wrong-object re-fire. With the archived INP tail, the hybrid had 314 origin marks (209 same, 5 wrong; 1.6%). Refitting both the tail and hybrid cuts gave 5/307 (1.63%) for seed 631 (204 same), 8/305 for seed 632 and 6/313 for seed 633 (range 1.63-2.62%).

| Method | Guarded Q1 | 631 | 632 | 633 | Mean ± SD [min, max] |
| --- | --- | --- | --- | --- | --- |
| INP | marks | 306.00 | 338.00 | 309.00 | 317.67 ± 17.67 [306.00, 338.00] |
| INP | same | 163.00 | 108.00 | 174.00 | 148.33 ± 35.36 [108.00, 174.00] |
| INP | same (%) | 53.27 | 31.95 | 56.31 | 47.18 ± 13.27 [31.95, 56.31] |
| INP | wrong | 60.00 | 64.00 | 83.00 | 69.00 ± 12.29 [60.00, 83.00] |
| INP | wrong (%) | 19.61 | 18.93 | 26.86 | 21.80 ± 4.39 [18.93, 26.86] |
| INP | ΔR (pp) | 33.66 | 13.02 | 29.45 | 25.38 ± 10.91 [13.02, 33.66] |
| D+INP ‖ LF | marks | 307.00 | 305.00 | 313.00 | 308.33 ± 4.16 [305.00, 313.00] |
| D+INP ‖ LF | same | 204.00 | 190.00 | 213.00 | 202.33 ± 11.59 [190.00, 213.00] |
| D+INP ‖ LF | same (%) | 66.45 | 62.30 | 68.05 | 65.60 ± 2.97 [62.30, 68.05] |
| D+INP ‖ LF | wrong | 5.00 | 8.00 | 6.00 | 6.33 ± 1.53 [5.00, 8.00] |
| D+INP ‖ LF | wrong (%) | 1.63 | 2.62 | 1.92 | 2.06 ± 0.51 [1.63, 2.62] |
| D+INP ‖ LF | ΔR (pp) | 64.82 | 59.67 | 66.13 | 63.54 ± 3.42 [59.67, 66.13] |
| D+INP+LF | marks | 308.00 | 305.00 | 295.00 | 302.67 ± 6.81 [295.00, 308.00] |
| D+INP+LF | same | 209.00 | 191.00 | 199.00 | 199.67 ± 9.02 [191.00, 209.00] |
| D+INP+LF | same (%) | 67.86 | 62.62 | 67.46 | 65.98 ± 2.91 [62.62, 67.86] |
| D+INP+LF | wrong | 1.00 | 3.00 | 1.00 | 1.67 ± 1.15 [1.00, 3.00] |
| D+INP+LF | wrong (%) | 0.32 | 0.98 | 0.34 | 0.55 ± 0.38 [0.32, 0.98] |
| D+INP+LF | ΔR (pp) | 67.53 | 61.64 | 67.12 | 65.43 ± 3.29 [61.64, 67.53] |

### Earlier INP-Former comparison: split minus sum

Each interval uses 20,000 paired resamples of survey blocks within their draw strata, including blocks with no verified positives. The intervals condition on the fitted model and the verified site frame.

| Seed | Endpoint | Split hits | Sum hits | Split only | Sum only | Difference (pp) | Paired 95% CI (pp) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 631 | Fresh clear | 26 | 21 | 5 | 0 | 16.13 | [3.70, 31.03] |
| 631 | Fresh clear + faint | 58 | 48 | 13 | 3 | 10.87 | [3.03, 19.10] |
| 632 | Fresh clear | 26 | 24 | 4 | 2 | 6.45 | [-9.52, 20.69] |
| 632 | Fresh clear + faint | 52 | 49 | 13 | 10 | 3.26 | [-6.98, 13.19] |
| 633 | Fresh clear | 26 | 22 | 5 | 1 | 12.90 | [0.00, 29.17] |
| 633 | Fresh clear + faint | 56 | 50 | 12 | 6 | 6.52 | [-2.97, 15.85] |

Only the original fit placed the paired lower bound above zero for either endpoint. Its family-adjusted clear-or-faint interval was 1.0–21.4 pp.

| Same-seed PatchCore control | Published | RTX 5060 |
| --- | --- | --- |
| First touch | 18 | 18 |
| First wall | 34 | 34 |
| Holdout touch | 17 | 17 |
| Holdout wall | 32 | 32 |
| Fresh clear | 13 | 13 |
| Fresh clear + faint | 29 | 29 |
| Fresh wall | 7 | 7 |
| Wall-113 | 39 | 39 |
| Q1 marks | 251.00 | 251.00 |
| Q1 same | 193.00 | 193.00 |
| Q1 wrong | 68.00 | 68.00 |
| Q1 ΔR (pp) | 49.80 | 49.80 |

### Conditional four-model split with Dinomaly fixed

INP+EfficientAD-S and PatchCore+Dinomaly form the two queues. All three fits retain the original Dinomaly head.

| Endpoint | Original | P12/E648/INP632 | P13/E649/INP633 | Mean ± SD [min, max] |
| --- | --- | --- | --- | --- |
| First touch | 22.00 | 23.00 | 19.00 | 21.33 ± 2.08 [19.00, 23.00] |
| First wall | 77.00 | 69.00 | 74.00 | 73.33 ± 4.04 [69.00, 77.00] |
| Fresh clear | 23.00 | 21.00 | 22.00 | 22.00 ± 1.00 [21.00, 23.00] |
| Fresh clear + faint | 54.00 | 45.00 | 49.00 | 49.33 ± 4.51 [45.00, 54.00] |
| Fresh wall | 15.00 | 13.00 | 14.00 | 14.00 ± 1.00 [13.00, 15.00] |
| Q1 marks | 246.00 | 242.00 | 245.00 | 244.33 ± 2.08 [242.00, 246.00] |
| Q1 same | 189.00 | 170.00 | 191.00 | 183.33 ± 11.59 [170.00, 191.00] |
| Q1 same (%) | 76.83 | 70.25 | 77.96 | 75.01 ± 4.16 [70.25, 77.96] |
| Q1 wrong | 32.00 | 35.00 | 42.00 | 36.33 ± 5.13 [32.00, 42.00] |
| Q1 wrong (%) | 13.01 | 14.46 | 17.14 | 14.87 ± 2.10 [13.01, 17.14] |
| Q1 ΔR (pp) | 63.82 | 55.79 | 60.82 | 60.14 ± 4.06 [55.79, 63.82] |

### D re-fire by donor schedule and MAD support

Shared and separated donor schedules were independently crossed with full-support and pass-specific positionwise MAD scales. All four cells use the same 760 calibration image identities. Donor schedules govern both the calibration and query residuals; rank transformations and thresholds are refitted for each arm and parity. The 1,000-pair same-object endpoint is defined for every site; the rotated wrong-object control has 707 possible origin sites.

| r0 | Pairs | Origin marks | Same | Wrong | Same % | Wrong % | ΔR pp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Historical shared/full (1,024) | 1000 | 329 | 286 | — | 86.93 | — | — |
| Historical shared/full (1,024) | 707 | 263 | 239 | 0 | 90.87 | 0.00 | 90.87 |
| Strict separated/pass (760) | 1000 | 529 | 209 | — | 39.51 | — | — |
| Strict separated/pass (760) | 707 | 362 | 175 | 0 | 48.34 | 0.00 | 48.34 |
| Shared/full | 1000 | 521 | 389 | — | 74.66 | — | — |
| Shared/full | 707 | 373 | 291 | 0 | 78.02 | 0.00 | 78.02 |
| Shared/pass | 1000 | 548 | 227 | — | 41.42 | — | — |
| Shared/pass | 707 | 374 | 186 | 0 | 49.73 | 0.00 | 49.73 |
| Separated/full | 1000 | 522 | 360 | — | 68.97 | — | — |
| Separated/full | 707 | 372 | 280 | 0 | 75.27 | 0.00 | 75.27 |
| Separated/pass | 1000 | 529 | 209 | — | 39.51 | — | — |
| Separated/pass | 707 | 362 | 175 | 0 | 48.34 | 0.00 | 48.34 |

| r8 | Pairs | Origin marks | Same | Wrong | Same % | Wrong % | ΔR pp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Historical shared/full (1,024) | 1000 | 301 | 255 | — | 84.72 | — | — |
| Historical shared/full (1,024) | 707 | 236 | 208 | 0 | 88.14 | 0.00 | 88.14 |
| Strict separated/pass (760) | 1000 | 462 | 170 | — | 36.80 | — | — |
| Strict separated/pass (760) | 707 | 310 | 137 | 0 | 44.19 | 0.00 | 44.19 |
| Shared/full | 1000 | 472 | 346 | — | 73.31 | — | — |
| Shared/full | 707 | 329 | 252 | 0 | 76.60 | 0.00 | 76.60 |
| Shared/pass | 1000 | 479 | 187 | — | 39.04 | — | — |
| Shared/pass | 707 | 321 | 149 | 0 | 46.42 | 0.00 | 46.42 |
| Separated/full | 1000 | 473 | 323 | — | 68.29 | — | — |
| Separated/full | 707 | 329 | 245 | 0 | 74.47 | 0.00 | 74.47 |
| Separated/pass | 1000 | 462 | 170 | — | 36.80 | — | — |
| Separated/pass | 707 | 310 | 137 | 0 | 44.19 | 0.00 | 44.19 |

### Undifferenced learned rows refitted on 760 guarded blocks

| Method | Origin | Same | Wrong | Same % | Wrong % | ΔR pp |
| --- | --- | --- | --- | --- | --- | --- |
| P | 251 | 193 | 68 | 76.89 | 27.09 | 49.80 |
| INP | 306 | 163 | 60 | 53.27 | 19.61 | 33.66 |
| Di | 301 | 214 | 56 | 71.10 | 18.60 | 52.49 |
| E | 393 | 224 | 81 | 57.00 | 20.61 | 36.39 |
| P+INP | 244 | 169 | 89 | 69.26 | 36.48 | 32.79 |
| P+Di | 294 | 232 | 72 | 78.91 | 24.49 | 54.42 |
| E+Di | 317 | 238 | 43 | 75.08 | 13.56 | 61.51 |
| INP+E | 318 | 201 | 63 | 63.21 | 19.81 | 43.40 |
| INP+E ‖ P+Di | 246 | 189 | 32 | 76.83 | 13.01 | 63.82 |
| P+INP+Di+E | 292 | 230 | 78 | 78.77 | 26.71 | 52.05 |

The single fits for the eight undifferenced learned configurations in Table VI(a), recalibrated on the guarded blocks, span 13.0–27.1% wrong-object re-fire and 33.7–63.8 pp net re-fire. The additional P+INP one-queue sum reaches 36.5% wrong-object re-fire. PatchCore alone spans 26.1-30.9% across three fits. The ten-row table also includes the one-queue sum of all four networks.

<a id="s13-design"></a>
## Table S13. Design provenance, block overlap and comparator schedules

| Setting | First recorded use | Evidence on selection |
|---|---|---|
| Six vertical neighbors | Three-strip scans, strips 06, 14 and 21 | Three neighbors per side. Subsequent three/six/twelve comparisons gave 50/60/57 half-contrast hits. |
| Gaussian width, 3 px | Optical integration on the same three strips | Integration scale. Figure 4 independently varies registration jitter. |
| MAD floors, 0.6 and 0.02 | Initial 21-strip pass, 179,927 eligible blocks | Native residual and locally integrated, gain-scaled residual. No separate optimization split was recorded. |
| Merge radius, 8 px | After Fresh-28 grading, before Fresh-31 label export | Site matching already used 8 px. Table S9 compares both queue merge radii. |

The three-strip coverage mask counted a site when its rounded physical block center fell inside the preliminary scan. Counts describe the acquisition footprint. They cannot identify which examples influenced parameter choices. Full-strip transductive MAD support is addressed separately in Table S9.

| Evaluation group | Center overlaps / total |
|---|---:|
| Wall-85 | 2/85 |
| Fresh-28 | 0/28 |
| Fresh-31 | 1/31 |
| Q1 first / second capture | 102/1,000 and 97/1,000 |
| Guarded calibration | 0/760 |
| P1 donor / transplant target entries | 4/170 and 1/170 |

The roll comparison gave each baseline 512 presumed-normal blocks, with 64 validation blocks available. Reference schedules use the available normal images in each public training split.

| Method | Published or reference schedule | Production-roll schedule |
|---|---|---|
| PatchCore | WRN-50 layers 2/3, 256 resize, 224 crop, 1,024-D embedding, greedy 10% coreset, one neighbor | Threefold 1,032 by 240 input, 256-D fixed projection, 50,000 sampled features, one neighbor; no gradient updates |
| EfficientAD-S | 70,000 updates, batch one, 256-square inputs, ImageNet penalty | Eight overlapping tiles per block, resized to 256 square, batch four, 4,096 updates, final head, roll-only loss |
| INP-Former | Six prototypes, resize 448 and crop 392, 200 epochs, batch 16 | Same backbone and prototype decoder, 1,806 by 420 whole block, four-block batches, at most 1,024 updates |
| Dinomaly | Single-product runner, resize 448 and crop 392, batch 16, 5,000 updates | Eight tiles resized to 392 square, batch four, 4,096 updates, final head; rejected updates replayed in FP32 |

The INP-Former stopping rule required three consecutive relative validation changes below 2%; the first fit reached the update ceiling. These comparisons do not establish optimal roll-specific training schedules.

<a id="s14-training-free"></a>
## Table S14. Training-free competitors on re-scans, transplants and natural scratches

AnomalyDINO-S used a small frozen encoder, the authors' resize/crop and native-image smoothing, and exact cosine nearest-neighbor search over 2,244,608 patch features from 512 presumed-normal blocks. Rotation and foreground masking were disabled for the registered texture. MuSc used ViT-L/14 with 518-square inputs, layers 6/12/18/24, local radii 1/3/5 and the closest five of 19 unlabeled peers. Opposite Q1 arms used physically distinct peers. The same-column variant reused central peers within a sensor group. Each half/sham pair retained its 19 unmodified peers. No nominee lists entered these scores.

### Primary guarded cuts

Q1 uses 760 guarded calibration blocks, 707 paired surfaces and pooled 8-px suppression. The denominator is first-capture marks. For P1 the same 256 calibration images defined cuts for 170 half-contrast transplants and 170 matched shams. P2 uses 37 supported segments, with trajectory-cluster intervals. Q2 uses exact-coordinate lists at 32 marks/MP.

| Method | Same/wrong/marks | Wrong (%) | ΔR, pp [95%] | Half/sham |
|---|---:|---:|---:|---:|
| AnomalyDINO-S | 210/73/316 | 23.1 | 43.4 [32.2, 58.2] | 3/3 |
| MuSc, random | 262/231/372 | 62.1 | 8.3 [−0.8, 17.9] | 0/0 |
| MuSc, same column | 361/128/914 | 14.0 | 25.5 [21.0, 30.7] | 1/3 |

| Method | Q2 random, ratio [95%] | Q2 pooled, ratio [95%] | P2 AUROC [95%] |
|---|---|---|---|
| AnomalyDINO-S | 1.42 [0.62, 3.17] | 1.30 [0.87, 1.95] | 0.538 [0.52, 0.57] |
| MuSc, random | 3.23 [1.21, 12.07] | 4.76 [2.78, 9.21] | 0.593 [0.54, 0.66] |
| MuSc, same column | 1.88 [0.90, 3.93] | 1.75 [1.27, 2.46] | 0.561 [0.49, 0.64] |

On the same 20 prelocalized inputs, L40S scoring through pooled marks took 327.63 ms/block for AnomalyDINO-S (16.37 h per roll). For MuSc it took 137.50 ms/block (6.87 h) when all 20 images of a mutual batch required predictions. The latter time cannot be charged to an isolated query unless the other batch outputs are used.

### Equal counts and sensitivity to the comparison cohort

| Method, exactly 344 marks in each capture | Same /344 | Wrong /344 | ΔR (pp) |
|---|---:|---:|---:|
| AnomalyDINO-S | 237 | 82 | 45.06 |
| MuSc, random | 236 | 211 | 7.27 |
| MuSc, random without historical peers | 237 | 211 | 7.56 |
| MuSc, same column | 128 | 28 | 29.07 |

Same-column minus random MuSc increased corrected repeatability by 21.80 pp [13.52, 30.30] at equal counts. Both the same-object and wrong-object counts declined. Under fixed guarded cuts their denominators were 914 and 372. Excluding all historically surveyed blocks from every random peer set, including calibration, gave 258 same and 227 wrong of 366, ΔR 8.47 pp [−0.62, 18.13], half/sham 0/0, random/pooled Q2 3.40/4.89 and scratch AUROC 0.593. The original-peer replay on the same hardware gave 262/232 of 372, ΔR 8.06 pp [−1.06, 17.77], 0/0, 3.19/4.75 and 0.593. The paired wrong-object change was −0.34 pp [−1.44, 0.95]. The replays used the same device for changed groups because the cross-device map error exceeded tolerance.

| AnomalyDINO-S smoothing, fixed features and neighbors | Half /170 | Sham /170 |
|---|---:|---:|
| Authors' Gaussian, width 4 native pixels | 3 | 3 |
| Width 4 in resized coordinates | 20 | 14 |
| No smoothing | 23 | 15 |

### Diagnostic recovery inside the previously graded frame

The counts below refer only to known, previously nominated sites. New detections outside that frame were ungraded. The AnomalyDINO-S feature bank was global and MuSc reused the transductive cohorts. Only Wall-85 thresholds excluded the test fold. These are not strip-held-out model fits and cannot estimate population recall or replace Table V.

| Method | Fresh clear /31, 243 marks | Fresh walls /28, 32 marks/MP | Combined walls /113, 32 marks/MP |
|---|---:|---:|---:|
| AnomalyDINO-S | 11 | 1 | 18 |
| MuSc, random | 0 | 1 | 4 |
| MuSc, same column | 8 | 2 | 22 |
