# Supplementary Material (Sections S1-S6)

Companion to *Same-Column Referencing and Self-Overlap Qualification for Line-Scan Inspection of MLCC Gravure Rolls* by Gunhyup Kim and Jongpil Jeong. The production measurements cover one roll and one scanner. The primary comparison on 192 tracks and the distance controls were specified before scoring. The occupancy, block identity, candidate ranking and changed-mark analyses are exploratory.

See S2a for the exclusion analyses, S3a for the disjoint-strip check, S4a for reader sampling, S4e for the cross-column controls on graded sites, S4g for the reading of changed marks, and S5b–c for inference timing and streaming.

The six arms use raw scores (A0), a global positional median (A1), references reassigned across columns (A2), the next target's bank within a column (A3), the nearest six same-column repeats (A4) or the farthest six on the complementary parity (A5). R_same and R_diff divide the one-to-one matches on the original and substitute blocks, respectively, by the first-pass mark count. $\Delta R$ = R_same $-$ R_diff in percentage points (pp) when rates are percentages. D is the pixel residual control and LF the local feature control. INP, P, E and Di denote INP-Former, threefold-input PatchCore, EfficientAD-S and Dinomaly. Unless specified, all lists use r = 8 px, suppressing subsequent marks within a closed 8-px disk on the same block. At r = 0 only exact duplicates merge. Fixed cuts receive no refill. Equal workloads retain the first K accepted marks. The default repeat-scan matching tolerance is 6 px.

The primary results and follow-up score comparisons use corrected crops and new fits unless marked archival. We kept the original targets, banks, inspection mask and human grades. S2a separates changes due to crop registration from those accompanying refitting. Table VI describes the earlier lists, with their post-correction overlap reported in S4g.

| Section | Content |
|---|---|
| [S1](#s1-geometry-reference) | Scan Geometry, Pixel and Feature Controls, and Reference Construction |
| [S2](#s2-rescan-intervention) | Prespecified Repeat-Scan Comparison on 192 Tracks, Occupancy, and Sensitivity |
| [S3](#s3-probes-seams) | Seam Optical Disagreement, Signal Probes, and Predicted Scratch Paths |
| [S4](#s4-reading-protocol) | Human Reading Protocol, Provenance, and Exploratory Ranking Analyses |
| [S5](#s5-implementation-timing) | Training Schedules, Inference Timing, and Single-Detector Streaming Ring Buffer |
| [S6](#s6-external-datasets) | External Line-Scan Boundary Condition (AITEX) |

<a id="s1-geometry-reference"></a>

## Section S1. Scan Geometry, Pixel and Feature Controls, and Reference Construction

### S1a. Design provenance and preliminary scan footprint

We specified the primary comparison, including its 8-px suppression radius, before scoring the 192 held-out tracks (S2a). The settings entered the study at different stages. In the earlier reader study, we chose the 8-px radius for suppressing nearby peaks after grading Fresh-28 and before grading Fresh-31. The separate 8-px radius for matching a mark to a graded site was already in use. The initial 21-strip pass used the two median absolute deviation (MAD) floors. We have no record of a separate sample for optimizing them.

**Preliminary scan.** Table II(a) uses 297 windows from strips 6, 14, and 21 (121, 88, and 88 windows). The scan covered part of each strip. We counted sites whose rounded block centers fell within that footprint. The counts were 2/85 for Wall-85, 0/28 for Fresh-28, 1/31 for Fresh-31, 102/1,000 and 97/1,000 for the two development passes, 0/760 for calibration and 4/170 and 1/170 for P1 donors and targets, respectively.

**Confirmatory sample.** All 192 groups are disjoint from the 573-group development repeat-scan sample. The preliminary strips 6, 14, and 21 contain 23 of 192 groups (184 pairs). At least one rounded block center fell inside the preliminary footprint for each of these 184 pairs (184 first-pass centers and 183 second-pass centers).

| Setting | First recorded use | Selection basis and sensitivity |
|---|---|---|
| Six vertical neighbors | Three-strip scan (strips 6, 14, and 21) | Three per side. In the archival pre-correction ablation, banks of 3 / 6 / 12 gave 50 / 60 / 57 half-contrast P1 hits (S3c). |
| Gaussian width, $\sigma$ = 3 px | Optical integration on strips 6, 14, and 21 | Area-branch integration scale. S3c tests integer registration. |
| MAD floors, 0.6 for $e$ and 0.02 for $a$ | Initial 21-strip pass (179,927 eligible blocks) | Native gray-level residual and gain-scaled optical-equivalent area. No separate optimization split was recorded. |
| Suppression radius, r = 8 px | After Fresh-28 grading, before Fresh-31 grading | Same distance as reader-site matching. S4d compares r = 0 and r = 8. |

### S1b. Pixel residual (D) and local feature (LF) controls

Each of the 21 strips spans 3,896 columns and 97,418 rows. One turn covers 85,043 rows, leaving 12,375 rows of repeat coverage. We excluded the last 13 dark columns. A track is one column group within a strip. Before selecting targets or reference banks, we screened complete blocks across the full 97,418-row strip (including wrap-around observations), extracted 344 $\times$ 80 crops, and formed a pixelwise median template from all screened crops in each retained column group. We performed one linearized least-squares translation update against that template (gain floor 0.5, each shift component clipped to $\pm$1.5 px), recropped the scan with Lanczos-4 interpolation and `BORDER_REFLECT`, recomputed the group median template, and computed $L_c$ as the median of the crop-specific outer-metal medians (excluding the block dilated by 13 $\times$ 13). Scaling each recropped block by $L_c$ divided by its own outer-metal median gives $X_i$. Both passes and all target blocks contributed to the shared track template and $L_c$. Disjointness applies to the six score-reference donors.

**Corrected registration.** For a physical displacement $\delta$ in $S(x)\approx aT(x-\delta)+c$, the linearized gradient coefficients approximate $-a\delta$. Dividing by the fitted gain (floored at 0.5) gives $d\approx-\delta$. No component reached the $\pm1.5$ px clipping limit. The earlier cache added $d$ to the initial center. We now subtract it and sample at (cy0 - dy, cx0 - dx). Table II uses an independent iterative estimator. The public synthetic helper uses phase correlation and ECC with a 4-px limit and reflected borders. Its sign check reduced RMS from 17.800 to 0.406. It illustrates registration and does not implement the production single-step updater.

The common inspection mask (15,214 active pixels within 344 $\times$ 80) was derived from a separate median template of 400 sampled registered crops, segmented and eroded by 5 $\times$ 5. One primary first-pass target and no reader targets occurred in the draw. Rebuilding from corrected crops reduced the inspection mask from 15,214 to 15,213 pixels and the larger block mask from 20,442 to 20,441. In each case one pixel changed. Omitting that target and using 399 corrected crops reproduced the corresponding corrected mask exactly. All replays kept the original masks. The ordinary bank $N_i$ contains six eligible circumferential neighbors, three per side in an uninterrupted run. S2a specifies the disjoint banks for the repeat scan.

**Pixel residual.** At position $u$, subtract the pointwise bank median. The area branch convolves the signed residual with a unit-sum 25 $\times$ 25 Gaussian $G$ of width $\sigma_g=3$ px using reflect-101 padding. Its magnitude approximates the area of a completely dark spot giving the same integrated intensity loss.

$$e_i(u)=X_i(u)-\mathrm{median}_{j\in N_i}X_j(u),\qquad a_i=\frac{2\pi\sigma_g^2}{L_c}(G*e_i).$$

$$s_{yc}(u)=\max\left(\epsilon_y,1.4826\,\mathrm{MAD}_{k\in c}\,y_k(u)\right),\qquad y\in\{e,a\},\quad \epsilon_e=0.6,\quad \epsilon_a=0.02.$$

$$Z_{\mathrm{pt},i}=\frac{|e_i|}{s_{ec}},\qquad Z_{\mathrm{ar},i}=\frac{|a_i|}{s_{ac}}.$$

MAD is the median absolute deviation from the per-site median of the valid residual blocks. The full-strip estimate in S1c uses 238-267 blocks per group. The repeat scan estimates each scale on disjoint pools of 28-32 reference-parity blocks per group **per pass**. Both protocols use six donors per residual.

**Tail calibration.** For a multiset $\mathcal C$ count all ties in the upper tail. The one-turn calibration used 1,024 unlabeled blocks drawn from 10,000 (15,579,136 inner pixels, 15.58 MP). The repeat scan used 760 guarded calibration blocks. The two branch multisets collect the corresponding ratios at the same inner pixels. $\mathcal C_V$ collects their transformed maxima and $\mathcal C_\Lambda$ the upsampled feature distances.

$$T_\gamma(v;\mathcal C)=-\log\frac{\#\{v'\in\mathcal C:v'\ge v\}+\gamma}{|\mathcal C|+1}.$$

$$V_i=\max\left(T_{1/2}(Z_{\mathrm{pt},i};\mathcal C_{\mathrm{pt}}),T_{1/2}(Z_{\mathrm{ar},i};\mathcal C_{\mathrm{ar}})\right),\qquad S_{\mathrm D}(i,u)=T_1(V_i(u);\mathcal C_V).$$

**Equivalence.** `TailCalibration.tstar` adds a positive logarithmic increment only above a branch's calibration maximum, leaving both the calibration multiset $\mathcal C_V$ and all nonexceeding branch values unchanged. With $N$ samples per branch, any exceedance already scores $-\log(0.5/(N+1))$ under $T_{1/2}$, above the largest possible calibrated value $-\log(1.5/(N+1))$. Both versions therefore reach the same outer ceiling $\log(N+1)$ on exceedance, leaving $S_{\mathrm D}$, its peaks, cutoffs and every downstream ranking mathematically identical.

**Local features.** Replicate the grayscale crop into three channels, enlarge threefold and normalize by ImageNet statistics. On a frozen Wide-ResNet-50-2, average-pool layers 2 and 3 over 3 $\times$ 3 windows at stride 1, resize layer 3 to layer 2, concatenate and project to 256 dimensions with a fixed Gaussian matrix. This gives the same feature map $\phi$ as threefold-input PatchCore. LF searches only the six reference blocks. At token $t$, clip the shifted coordinate to the feature grid.

$$\Lambda_i(t)=\min_{j\in N_i}\min_{\delta\in\{-1,0,1\}^2}\left\|\phi(X_i)(t)-\phi(X_j)(\mathrm{clip}(t+\delta))\right\|_2.$$

Bilinearly upsample $\Lambda_i$ to native pixels without corner alignment, then compute $F_i=T_1(\Lambda_i;\mathcal C_\Lambda)$ at each position.

### S1c. Per-site MAD support and leave-out checks

All 765 tracks retained the same block counts and eligibility flags. Eight templates gained one detected cell (62 to 63). Changes in median outer-metal level ranged from -0.03465 to +0.05923 gray levels. Of 512 training blocks, 30 also served as calibration references, none as calibration targets and none as primary targets. Thus calibration and training inputs were not entirely independent.

**Archival full-strip MAD check (pre-correction).** Of the 765 eligible tracks (573 development and 192 primary), the full-strip MAD checks covered 720. These 720 tracks combine 606 from the earlier sample and calibration set with all 557 reader tracks (422 development and 135 primary), with 443 in common ($606 + 557 - 443 = 720$, S4e).

Among these 720 groups, the 408 read blocks account for at most 1.9% of any group and the 1,284 evaluation blocks at most 3.4%. Each exclusion removes a block if it or any of its six inputs is excluded. Three guarded draws of 128 anchors per group covered a median arc of 0.63-0.66 turns (union 0.90-0.97). The last columns report D hits on Fresh-31 at K = 243 and on Wall-113 (strip-held-out Wall-85 combined with Fresh-28) at the fixed cut (S4a).

| MAD condition | Groups | Min / median / max blocks | Preparation (s) | Fresh-31 | Wall-113 |
|---|---:|---:|---:|---:|---:|
| Full support (`full`) | 720 | 238 / 266.0 / 267 | 48.19 | 11 | 83 |
| Read exclusion (`strict_read`) | 720 | 198 / 266.0 / 267 | --- | 11 | 83 |
| All eval. excluded (`strict_all`) | 720 | 161 / 241.0 / 267 | --- | 10 | 82 |
| 128 guarded anchors (3 draws) | 720 | 128 / 128.0 / 128 | 22.56-22.76 | 10-11 | 82-84 |

<a id="s2-rescan-intervention"></a>
<a id="section-s2-confirmatory-192-group-re-scan-intervention-occupancy-diagnostics-and-sensitivity"></a>

## Section S2. Prespecified Repeat-Scan Comparison on 192 Tracks, Occupancy, and Sensitivity

### S2a. Prespecified comparison on 192 tracks and post hoc exclusions

We fixed the protocol on 2026-12-12 UTC before inference (NumPy seed 20261212). The confirmatory sample spans all 21 strips (3 to 14 groups per strip). All 192 groups are disjoint from the 573 groups in the development repeat-scan sample, but 23/192 groups (184 pairs) lie on preliminary strips 6, 14, and 21 (S1a). We excluded a physical pair if either view occurred in the original 10,000-block pool, the 1,000 fresh blocks, global or three-fold training or validation sets, or P1 source or placement lists. Queries also excluded earlier cached inference inputs (including reference images), global replicate inputs, prior repeat-scan inputs and pilot images. These exclusions cover the earlier reading samples.

**Prior cache exposure.** Counting each (strip, registered row) pair once across arms and parity orders gave 10,676 distinct evaluation inputs (3,072 query images and 7,604 unique nonquery reference images). Earlier inference caches contained 0 query images and exactly 74 nonquery reference images (0.973% of 7,604), comprising 60 from the earlier repeat-scan cache only, 4 from the preliminary calibration pilot cache only and 10 shared by both caches. Neither the global-replicate cache nor the earlier cell-wall repeat-scan cache contained any evaluation inputs. We rescored all inputs with each trained detector held fixed on L40S. Because A2 permutes intact A4 banks within each strip, A4 and A2 use the exact same 3,767 unique nonquery reference images, of which 36 (0.956%, comprising 33 of 1,868 on pass 1 and 3 of 1,899 on pass 2 across 13 tracks) appeared in earlier caches. The exclusion analyses below drop all 14 tracks contributing any of the 74 cached images across all arms and parity orders.

In each group we drew four even and four odd eligible zero-based ordinals without replacement (1,536 pairs, 768 per parity). All eight targets were excluded from both banks. A4 used odd donors on pass one and even donors on pass two. A5 reversed these parities. Ties in distance favored the lower ordinal. Thus each arm shared no physical donors across passes, and A4 and A5 shared none within a pass. A2 rotates intact A4 banks by half the group count in column order within a strip, rounded down, retaining target order. A3 rotates by one target within a group. It shares 5.05/6 donors on average with A4 (84.1%, all six in 54.9% of banks, at least one in 99.7%).

A5s uses distant blocks under the same parity as A4. Its bank intersects A4 in 3,003 of 3,072 comparisons. The prespecified distance control is A5, with opposite parity and zero overlap within each pass. The assignment is fixed. Using corrected centers gives 1,726.2 px for A2, 1,817.4 px for C-reader and 1,408.5 px for C-trans (previously 1,408.4). Whole-pixel summaries in Table III are unchanged.

| Arm | Bank definition | Median pitches | Row abs $\Delta y$ (px), p50 (p10-p90) | Col abs $\Delta x$ (px), p50 (p10-p90) |
| --- | --- | ---: | ---: | ---: |
| A2 | Cross-column bank (~half strip away; A2) | 5.54 | 1913 (345-4636) | 1726 (999-2362) |
| A3 | Within-column next-target bank (shares 5.05/6 with A4) | 6.00 | 2070 (690-5518) | 0.04 (0.01-0.13) |
| A4 | Operating nearest six same-column donors | 5.00 | 1725 (345-4139) | 0.04 (0.01-0.11) |
| A5 | Farthest six same-column donors (disjoint within pass) | 13.99 | 4828 (2415-7932) | 0.07 (0.01-0.19) |

**Cross-column controls (Table III(b)).** All four select references within a strip. The first three shift intact banks cyclically in column order, rounding the half-count down. The last selects a track directly.

| Control | Assignment | Median lateral separation (px) | Reference sharing |
|---|---|---|---|
| A2 | Half the column groups in the primary test, same ordinal slot | 1,726.2 to donors | Disjoint across passes |
| C-reader | Half the reader-study targets | 1,817.4 to reassigned target | 5,878 donors in 6,000 slots |
| C-trans | Half the transplant placements | 1,408.5 to assigned track | 1,020 donors reused across contrasts |
| C-pixel | Nearest other track after a 1,948 px wrap offset | 1,908.0 for D-P1 and LF-Fresh, 1,907.9 for D-P2 (S3c) | Reuse allowed, with separate pass parities for paired LF |

The 760 middle-zone calibration targets and their inputs were disjoint from all evaluation queries and donors (9,562 calibration and 10,676 evaluation inputs, 20,238 total). After 9 $\times$ 9 peak extraction, retain the first row-major pixel per tied plateau. Rank by descending score, then block, row and column. For each pairing independently, count maximum one-to-one matches within 6 px on the same block or its cyclic substitute. Paired intervals use 10,000 common cluster resamples by 192 groups or 21 strips (seed 20261212). The strip draws preserve the cross-group coupling in A2.

**Post hoc exclusions.** One query on strip 18 also contributed to P2 (40 segments, 37 with interior observations). The 451-path analysis included that target and used 13 other queries as donors. We separately excluded strip 18 and the preliminary strips (S1a).

All 74 previously cached reference images came from 14 tracks. We omitted those tracks and kept each remaining A4 set intact. For A2 we shifted the sets by half the number of remaining tracks per strip, rounded down. This changed the assignment for 448 of 1,424 pairs. For the corrected analysis, we reranked the 1,424 retained pairs under the revised assignment and selected 693 marks per pass.

To preserve the original A2 assignments as well, we removed every cycle of the permutation containing any of the 14 tracks. This excluded 60 additional tracks, leaving 118 with their A2 and A4 references unchanged. We restricted both rankings to those tracks before truncation.

| Exclusion | Tracks | Pairs | Strips | Marks per pass | Seed |
| --- | ---: | ---: | ---: | ---: | ---: |
| Strip 18 | 183 | 1,464 | 20 | 712 | 20261213 |
| Preliminary strips 6, 14, 21 | 169 | 1,352 | 18 | 658 | 20261214 |
| Tracks with cached images, shift recomputed | 178 | 1,424 | 21 | 693 | 20261216 |
| Entire cycles, assignments unchanged | 118 | 944 | 15 | 459 | 20261216 |

We kept 32 marks/MP in each analysis. Gain is A4 minus A2 in $\Delta R$. Pointwise 95% percentile intervals use 10,000 paired draws of the retained strips with lists fixed. Each rate uses its own resampled first-pass count.

| Exclusion | Detector | A2 original / substitute | A4 original / substitute | Gain (pp) [95% CI] |
| --- | ---: | ---: | ---: | ---: |
| Preliminary | INP-Former | 332 / 160 | 338 / 21 | +22.04 [13.64, 29.33] |
| Preliminary | PatchCore | 425 / 184 | 498 / 7 | +37.99 [22.52, 45.79] |
| Preliminary | EfficientAD-S | 392 / 79 | 455 / 4 | +20.97 [4.66, 32.75] |
| Preliminary | Dinomaly | 481 / 70 | 518 / 5 | +15.50 [7.38, 22.46] |
| Strip 18 | INP-Former | 362 / 170 | 374 / 25 | +22.05 [14.26, 29.12] |
| Strip 18 | PatchCore | 462 / 188 | 540 / 7 | +36.38 [21.30, 44.57] |
| Strip 18 | EfficientAD-S | 455 / 77 | 500 / 4 | +16.57 [4.29, 25.37] |
| Strip 18 | Dinomaly | 521 / 70 | 566 / 6 | +15.31 [7.93, 22.00] |
| 14 tracks | INP-Former | 346 / 163 | 360 / 22 | +22.37 [16.03, 28.57] |
| 14 tracks | PatchCore | 451 / 166 | 525 / 7 | +33.62 [19.21, 42.41] |
| 14 tracks | EfficientAD-S | 431 / 86 | 486 / 3 | +19.91 [4.49, 31.73] |
| 14 tracks | Dinomaly | 514 / 80 | 545 / 5 | +15.30 [6.72, 23.32] |
| Whole cycles | INP-Former | 209 / 83 | 231 / 12 | +20.26 [15.27, 24.63] |
| Whole cycles | PatchCore | 300 / 103 | 345 / 4 | +31.37 [11.66, 42.98] |
| Whole cycles | EfficientAD-S | 273 / 63 | 316 / 1 | +22.88 [1.63, 35.51] |
| Whole cycles | Dinomaly | 340 / 36 | 362 / 4 | +11.76 [3.26, 20.71] |

**Registration audit.** Across all 209,850 cached blocks, the single-step linearized update had median $|dy|$ = 0.082 px (p90 0.218, max 1.239) and median $|dx|$ = 0.019 px (p90 0.046, max 0.301), with zero updates clipped at $\pm$1.5 px. The table gives median inner-mask RMS in gray levels, then counts with lower RMS after correction than under the original sign. The first two rows compare each crop with its initial track template. The last compares level-scaled observations across passes.

| Comparison | N | Initial | Earlier (+d) | Corrected (-d) | Lower RMS |
| --- | ---: | ---: | ---: | ---: | ---: |
| All 765 tracks | 209850 | 2.951 | 3.578 | 2.615 | 202863 |
| 192 primary tracks | 52655 | 2.950 | 3.565 | 2.616 | 50933 |
| Primary pairs | 1536 | 2.045 | 2.262 | 1.994 | 1292 |

Summing squared differences in FP32 counted 50,932 improved primary crops. FP64 counted 50,933. For the sole near-tie, earlier / corrected RMS was 2.700141191 / 2.700143099 with FP32 summation and 2.700143728 / 2.700141937 with FP64. We omit the production block key. The pass-to-pass correlations were 0.940 for dy and 0.797 for dx. Neither a smaller discrepancy nor its reduction establishes true registration against independent landmarks.

**Fixed weights and refitting.** The same A4 minus A2 contrast uses 747 marks per pass at 6 px. Earlier uses the original crops and weights. Replay changes only the crop inputs for the original fits, including the fixed PatchCore memory. Refit uses new fits on corrected crops. Original INP-Former and Dinomaly fitting used H100, whereas the new fits used L40S. A replay-to-refit difference cannot isolate training hardware. Brackets give paired strip intervals. The pilot columns show gains in the same order on strips 5, 13 and 20 (32 tracks, 256 pairs, 1,142 inputs, 124 marks per pass). Before expanding to all 21 strips, we checked bit-exact replay and cost on this held-out subset and examined its fixed-weight results. Before seeing the full 1,536-pair refit outcome, we designated the corrected first fit for Table IV. We report the locked original run and fixed-weight replay alongside it.

| Detector | Earlier (+d) | Replay (-d) | Refit (-d) | Pilot gains (pp) |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | +19.41 [13.39, 24.48] | +23.56 [16.04, 30.03] | +21.42 [14.20, 27.98] | 19.35 / 16.94 / 21.77 |
| PatchCore | +34.40 [23.19, 40.90] | +39.63 [26.96, 47.17] | +38.29 [25.33, 45.84] | 25.00 / 24.19 / 26.61 |
| EfficientAD-S | +17.80 [6.93, 27.22] | +19.68 [6.39, 29.50] | +22.36 [7.42, 33.06] | 1.61 / 4.84 / 1.61 |
| Dinomaly | +13.25 [6.36, 19.38] | +15.53 [7.76, 22.98] | +15.80 [8.45, 22.37] | 9.68 / 16.94 / 15.32 |

**Secondary results before and after correction.** The columns compare the earlier run on locked crops with the corrected refit. They are estimates with separate 95% intervals, not intervals for the change between runs. Units are percentage points except for AUROC. Fig. 5 reports the A4 minus A2 gain in first-place identification on 1,536 fixed blocks, with simultaneous intervals across 12 contrasts (S2i). All other intervals are pointwise. Table V(a) reports three-fit mean weighted AP on each fixed panel, matched minus C-reader (S4e). P1 compares matched with C-trans in each direction at 82 marks, using half-contrast hits minus sham hits (S3e). Median spot/sham areas changed from 52/27 to 35/7 pixels, so the probes also changed (S3b).

For Fig. 7(c), D and raw darkness scored 0.633 and 0.717 before correction and 0.871 and 0.717 afterward on 37 segments (S3d). D is a pixel control without refitting. Fig. 4 gives the A4 minus A2 net gain at 6 px (S2f). Table VIII gives the extended minus baseline change in that gain at 32 marks/MP for the three models with extended training (S5a). Differences use unrounded estimates.

| Comparison | Detector or contrast | Earlier [95% CI] | Corrected refit [95% CI] |
| --- | --- | ---: | ---: |
| Fig. 5 fixed blocks | INP-Former | +6.74 [4.37, 9.11] | +4.36 [1.88, 6.85] |
| Fig. 5 fixed blocks | PatchCore | +5.63 [2.87, 8.39] | +5.37 [3.02, 7.72] |
| Fig. 5 fixed blocks | EfficientAD-S | +1.60 [-1.19, 4.38] | +3.19 [0.51, 5.87] |
| Fig. 5 fixed blocks | Dinomaly | +5.60 [3.08, 8.12] | +5.76 [3.73, 7.79] |
| Table V(a) AP | INP-Former | +3.89 [-0.56, 9.12] | +7.31 [3.10, 11.78] |
| Table V(a) AP | PatchCore | +20.26 [6.87, 33.90] | +21.21 [8.68, 34.28] |
| Table V(a) AP | EfficientAD-S | +4.74 [0.90, 10.25] | +3.82 [1.42, 7.64] |
| Table V(a) AP | Dinomaly | +5.62 [-0.80, 12.69] | +9.08 [2.67, 17.36] |
| P1 C-trans | INP-Former | +0.59 [-2.98, 4.71] | +5.29 [1.20, 9.41] |
| P1 C-trans | PatchCore | 0.00 [-4.50, 4.76] | +2.94 [-0.57, 6.40] |
| P1 C-trans | EfficientAD-S | +3.53 [0.00, 7.83] | +4.12 [0.56, 8.43] |
| P1 C-trans | Dinomaly | +1.18 [-1.85, 4.60] | +1.18 [-2.84, 5.29] |
| P1 reversed C-trans | INP-Former | 0.00 [-4.49, 4.12] | +4.12 [0.00, 8.24] |
| P1 reversed C-trans | PatchCore | +3.53 [-1.20, 8.82] | +2.94 [-1.19, 7.06] |
| P1 reversed C-trans | EfficientAD-S | +5.29 [1.69, 9.64] | +5.29 [1.18, 9.77] |
| P1 reversed C-trans | Dinomaly | +1.18 [-1.85, 4.60] | +2.35 [-1.79, 6.71] |
| Fig. 7(c) AUROC | D - raw darkness | -0.085 [-0.170, 0.018] | +0.154 [0.064, 0.234] |
| Table VIII change | INP-Former | +4.28 [-1.49, 10.21] | +3.75 [-3.17, 11.54] |
| Table VIII change | EfficientAD-S | -8.03 [-14.80, 0.58] | -11.91 [-18.53, -1.10] |
| Table VIII change | Dinomaly | +1.20 [-1.43, 4.02] | 0.00 [-2.85, 2.44] |
| Fig. 4 at 16 marks/MP | INP-Former | +16.35 [10.00, 22.36] | +24.13 [13.03, 33.78] |
| Fig. 4 at 16 marks/MP | PatchCore | +31.10 [15.39, 41.77] | +30.29 [15.77, 40.21] |
| Fig. 4 at 16 marks/MP | EfficientAD-S | +7.24 [-0.81, 12.98] | +11.53 [2.38, 18.72] |
| Fig. 4 at 16 marks/MP | Dinomaly | +9.65 [2.91, 17.72] | +6.97 [1.26, 13.80] |
| Fig. 4 at 64 marks/MP | INP-Former | +18.39 [13.97, 22.35] | +21.07 [16.98, 25.10] |
| Fig. 4 at 64 marks/MP | PatchCore | +36.05 [24.77, 42.99] | +38.06 [25.16, 45.93] |
| Fig. 4 at 64 marks/MP | EfficientAD-S | +16.72 [2.63, 26.82] | +17.26 [-0.45, 29.58] |
| Fig. 4 at 64 marks/MP | Dinomaly | +21.74 [14.59, 27.88] | +24.08 [18.27, 28.90] |

**Pass-1 shift strata.** We divided the refitted 747-mark lists by absolute vertical update, retaining each selected position and using the number of first-pass marks in that stratum as denominator for each arm. INP-Former gained slightly more in the high than in the low stratum.

| Absolute dy (px) | Blocks | INP-Former | PatchCore | EfficientAD-S | Dinomaly |
| --- | ---: | ---: | ---: | ---: | ---: |
| At most 0.05 | 513 | 18.23 | 48.00 | 26.01 | 17.22 |
| Above 0.05 to 0.15 | 697 | 24.37 | 34.50 | 20.82 | 17.81 |
| Above 0.15 | 326 | 20.20 | 27.66 | 18.58 | 8.29 |

### S2b. Learned detectors across arms A0-A5 (matched K = 747 and fixed cuts)

**Matched workload (K = 747 marks/pass, 32 marks/MP, r = 8).** Primary different-block rate uses the next of eight ordered targets per group. The last column averages all seven nonidentity rotations (10,752 directed pairs).

| Detector | Arm | Original | Substitute | Net (pp) | Group 95% CI | Strip 95% CI | Seven (pp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | A0 | 374 | 191 | 24.50 | [19.36, 30.57] | [18.78, 30.03] | 23.91 |
| INP-Former | A1 | 378 | 174 | 27.31 | [21.87, 34.62] | [20.83, 33.87] | 28.04 |
| INP-Former | A2 | 375 | 172 | 27.18 | [21.51, 34.82] | [20.89, 34.11] | 27.58 |
| INP-Former | A3 | 389 | 22 | 49.13 | [44.36, 54.17] | [43.36, 54.18] | 49.26 |
| INP-Former | A4 | 388 | 25 | 48.59 | [43.91, 53.50] | [43.06, 53.53] | 49.11 |
| INP-Former | A5 | 391 | 25 | 49.00 | [44.12, 54.18] | [43.57, 53.73] | 49.47 |
| PatchCore | A0 | 540 | 199 | 45.65 | [37.69, 56.34] | [37.71, 57.85] | 45.13 |
| PatchCore | A1 | 530 | 218 | 41.77 | [33.53, 54.30] | [33.84, 55.58] | 41.67 |
| PatchCore | A2 | 489 | 213 | 36.95 | [29.44, 48.62] | [29.84, 49.46] | 37.58 |
| PatchCore | A3 | 571 | 6 | 75.64 | [72.79, 78.42] | [73.40, 78.10] | 75.44 |
| PatchCore | A4 | 569 | 7 | 75.23 | [72.32, 78.10] | [72.76, 77.44] | 75.18 |
| PatchCore | A5 | 570 | 9 | 75.10 | [72.11, 77.98] | [71.95, 77.93] | 75.41 |
| EfficientAD-S | A0 | 410 | 144 | 35.61 | [30.61, 40.81] | [28.57, 43.14] | 36.34 |
| EfficientAD-S | A1 | 471 | 103 | 49.26 | [38.90, 62.50] | [37.15, 66.02] | 50.22 |
| EfficientAD-S | A2 | 446 | 99 | 46.45 | [36.71, 59.10] | [34.02, 62.31] | 46.83 |
| EfficientAD-S | A3 | 520 | 3 | 69.21 | [65.69, 72.74] | [65.02, 72.90] | 68.90 |
| EfficientAD-S | A4 | 518 | 4 | 68.81 | [65.52, 72.19] | [65.73, 71.52] | 68.62 |
| EfficientAD-S | A5 | 519 | 3 | 69.08 | [65.58, 72.47] | [65.08, 72.51] | 68.79 |
| Dinomaly | A0 | 524 | 145 | 50.74 | [43.90, 58.59] | [43.39, 58.14] | 51.44 |
| Dinomaly | A1 | 548 | 69 | 64.12 | [56.61, 72.14] | [56.89, 71.51] | 64.62 |
| Dinomaly | A2 | 544 | 77 | 62.52 | [55.44, 70.39] | [55.68, 69.76] | 62.94 |
| Dinomaly | A3 | 593 | 6 | 78.58 | [76.05, 81.18] | [76.35, 80.89] | 78.85 |
| Dinomaly | A4 | 591 | 6 | 78.31 | [75.79, 80.85] | [75.86, 80.75] | 78.58 |
| Dinomaly | A5 | 594 | 6 | 78.71 | [76.08, 81.48] | [75.65, 81.70] | 78.98 |

Original and substitute columns count matches among 747 marks. Seven uses the mean match rate across all seven substitutes. The component differences below are in percentage points of the first-pass list.

| Detector | Original A4 - A2 | Substitute A4 - A2 | Net A4 - A2 |
| --- | ---: | ---: | ---: |
| INP-Former | +1.74 [-3.55, 6.80] | -19.68 [-29.52, -11.25] | +21.42 [14.20, 27.98] |
| PatchCore | +10.71 [5.92, 14.80] | -27.58 [-34.53, -16.10] | +38.29 [25.33, 45.84] |
| EfficientAD-S | +9.64 [3.32, 13.71] | -12.72 [-20.10, -2.85] | +22.36 [7.42, 33.06] |
| Dinomaly | +6.29 [1.85, 10.36] | -9.50 [-14.98, -4.46] | +15.80 [8.45, 22.37] |

**Paired reference effects.** We specified the near and distant comparisons before scoring. Symmetric parity effects average the two parity assignments without doubling the sample size. As a sensitivity check, we computed simultaneous 95% intervals for eight contrasts (A4 and A5 versus A2 for each of four detectors). We centered each strip draw at its observed contrast and divided by its bootstrap standard deviation. The 95th percentile of the maximum absolute standardized difference was 2.621. The intervals use the observed estimate plus or minus this factor times its bootstrap standard deviation.

| Detector | Simultaneous A4 - A2 | Simultaneous A5 - A2 |
| --- | ---: | ---: |
| INP-Former | +21.42 [12.07, 30.77] | +21.82 [12.54, 31.10] |
| PatchCore | +38.29 [24.54, 52.03] | +38.15 [24.29, 52.02] |
| EfficientAD-S | +22.36 [5.31, 39.40] | +22.62 [6.21, 39.04] |
| Dinomaly | +15.80 [6.53, 25.07] | +16.20 [7.18, 25.22] |

**Paired sensitivity checks.** The first interval uses 192 groups, the next two use 21 strips. The seven-substitute contrast averages over the alternative identities within a group. The suffix s exchanges both pass parities. The suffix sym averages the two parity orders. Pool uses all 7 to 12 eligible neighbors in a track and pass.

| Detector | Contrast | Group (pp) | Strip (pp) | Seven (pp), strip |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | A4-A2 | +21.42 [14.69, 27.14] | +21.42 [14.20, 27.98] | +21.53 [15.06, 27.29] |
| INP-Former | A5-A2 | +21.82 [15.17, 27.42] | +21.82 [14.81, 28.49] | +21.90 [15.52, 27.92] |
| INP-Former | A4-A3 | -0.54 [-2.03, 0.90] | -0.54 [-2.06, 1.02] | -0.15 [-1.56, 1.32] |
| INP-Former | A4-A5 | -0.40 [-2.93, 2.09] | -0.40 [-2.39, 1.48] | -0.36 [-2.54, 1.76] |
| INP-Former | A4-A5s | -1.87 [-3.89, 0.10] | -1.87 [-3.46, -0.30] | -1.64 [-3.38, 0.06] |
| INP-Former | A4s-A2s | +23.96 [17.48, 29.49] | +23.96 [17.48, 30.38] | +22.95 [16.69, 28.98] |
| INP-Former | A4_sym-A2_sym | +22.69 [16.26, 28.08] | +22.69 [15.95, 29.11] | +22.24 [15.96, 27.98] |
| INP-Former | A4_sym-A5_sym | -0.47 [-1.85, 0.92] | -0.47 [-1.95, 0.98] | -0.50 [-1.81, 0.81] |
| INP-Former | A4-A0 | +24.10 [18.23, 29.73] | +24.10 [17.35, 30.87] | +25.21 [19.06, 31.14] |
| INP-Former | A4-A1 | +21.29 [14.96, 26.69] | +21.29 [14.67, 27.59] | +21.07 [15.42, 26.01] |
| INP-Former | A4-Pool | -0.94 [-2.64, 0.70] | -0.94 [-2.70, 0.72] | -0.92 [-2.49, 0.61] |
| PatchCore | A4-A2 | +38.29 [26.54, 46.03] | +38.29 [25.33, 45.84] | +37.60 [24.42, 45.10] |
| PatchCore | A5-A2 | +38.15 [26.21, 46.11] | +38.15 [25.00, 45.67] | +37.83 [24.71, 45.25] |
| PatchCore | A4-A3 | -0.40 [-1.87, 1.03] | -0.40 [-1.98, 0.95] | -0.27 [-1.86, 1.05] |
| PatchCore | A4-A5 | +0.13 [-2.77, 3.02] | +0.13 [-1.99, 2.62] | -0.23 [-2.37, 2.24] |
| PatchCore | A4-A5s | -0.67 [-3.60, 2.23] | -0.67 [-3.33, 1.99] | -0.55 [-3.16, 1.95] |
| PatchCore | A4s-A2s | +36.41 [24.62, 44.43] | +36.41 [23.74, 44.44] | +36.66 [23.46, 44.68] |
| PatchCore | A4_sym-A2_sym | +37.35 [25.68, 45.00] | +37.35 [24.70, 44.81] | +37.13 [24.20, 44.60] |
| PatchCore | A4_sym-A5_sym | -0.20 [-2.02, 1.62] | -0.20 [-1.82, 1.60] | -0.28 [-1.83, 1.45] |
| PatchCore | A4-A0 | +29.59 [18.95, 37.71] | +29.59 [17.12, 38.20] | +30.04 [17.64, 38.37] |
| PatchCore | A4-A1 | +33.47 [20.83, 41.81] | +33.47 [19.53, 41.66] | +33.51 [19.76, 41.67] |
| PatchCore | A4-Pool | -1.34 [-3.73, 1.01] | -1.34 [-3.24, 0.65] | -1.43 [-3.31, 0.47] |
| EfficientAD-S | A4-A2 | +22.36 [10.20, 31.60] | +22.36 [7.42, 33.06] | +21.78 [6.84, 32.04] |
| EfficientAD-S | A5-A2 | +22.62 [10.81, 31.89] | +22.62 [7.96, 32.77] | +21.95 [6.98, 31.73] |
| EfficientAD-S | A4-A3 | -0.40 [-2.01, 1.24] | -0.40 [-2.45, 1.72] | -0.29 [-2.35, 1.87] |
| EfficientAD-S | A4-A5 | -0.27 [-2.80, 2.32] | -0.27 [-2.70, 2.18] | -0.17 [-2.56, 2.25] |
| EfficientAD-S | A4-A5s | -0.67 [-3.17, 1.86] | -0.67 [-2.74, 1.62] | -0.54 [-2.58, 1.73] |
| EfficientAD-S | A4s-A2s | +21.42 [8.37, 31.65] | +21.42 [5.37, 33.48] | +19.98 [4.28, 31.35] |
| EfficientAD-S | A4_sym-A2_sym | +21.89 [9.54, 31.34] | +21.89 [6.49, 33.14] | +20.88 [5.56, 31.55] |
| EfficientAD-S | A4_sym-A5_sym | -0.60 [-2.33, 1.13] | -0.60 [-2.34, 1.18] | -0.35 [-2.02, 1.38] |
| EfficientAD-S | A4-A0 | +33.20 [27.97, 38.30] | +33.20 [26.18, 39.38] | +32.28 [26.00, 37.66] |
| EfficientAD-S | A4-A1 | +19.54 [6.92, 29.31] | +19.54 [3.26, 30.00] | +18.40 [2.32, 28.63] |
| EfficientAD-S | A4-Pool | -0.94 [-2.70, 0.83] | -0.94 [-2.45, 0.62] | -0.78 [-2.37, 0.79] |
| Dinomaly | A4-A2 | +15.80 [7.98, 22.83] | +15.80 [8.45, 22.37] | +15.64 [8.21, 22.29] |
| Dinomaly | A5-A2 | +16.20 [8.35, 23.32] | +16.20 [8.98, 22.52] | +16.05 [8.65, 22.50] |
| Dinomaly | A4-A3 | -0.27 [-1.64, 1.03] | -0.27 [-1.81, 1.24] | -0.27 [-1.81, 1.22] |
| Dinomaly | A4-A5 | -0.40 [-2.28, 1.56] | -0.40 [-2.83, 1.94] | -0.40 [-2.82, 1.90] |
| Dinomaly | A4-A5s | +0.13 [-1.36, 1.58] | +0.13 [-1.47, 1.70] | +0.13 [-1.44, 1.65] |
| Dinomaly | A4s-A2s | +15.39 [6.93, 23.11] | +15.39 [8.04, 21.87] | +15.32 [8.08, 21.60] |
| Dinomaly | A4_sym-A2_sym | +15.60 [7.63, 22.86] | +15.60 [8.41, 22.01] | +15.48 [8.26, 21.88] |
| Dinomaly | A4_sym-A5_sym | -0.07 [-1.12, 0.95] | -0.07 [-1.32, 1.03] | -0.05 [-1.30, 1.04] |
| Dinomaly | A4-A0 | +27.58 [19.98, 34.26] | +27.58 [20.31, 34.49] | +27.14 [19.86, 34.00] |
| Dinomaly | A4-A1 | +14.19 [6.35, 21.64] | +14.19 [6.56, 21.57] | +13.96 [6.38, 21.19] |
| Dinomaly | A4-Pool | -0.27 [-1.47, 0.96] | -0.27 [-1.60, 1.13] | -0.27 [-1.58, 1.10] |

| Detector | Leave-one-strip-out A4 - A2 | Leave-one-strip-out A4 - A0 |
| --- | ---: | ---: |
| INP-Former | 18.52 to 22.77 | 21.19 to 25.09 |
| PatchCore | 34.67 to 39.71 | 24.78 to 30.77 |
| EfficientAD-S | 16.39 to 24.07 | 31.55 to 34.55 |
| Dinomaly | 14.22 to 16.78 | 25.71 to 28.59 |

**Fixed cuts.** The 760 targets in the calibration set and 8,802 additional calibration inputs form 9,562 images. The two inference batches contained 11,436 images (10,676 evaluation inputs and the 760 calibration targets) and 8,802 calibration inputs. We applied the A4 cut to A2, A3 and A5. A2c uses its own reassigned calibration. A0 and A1 have their own cuts. Counts refer to the two passes and the original and substitute comparisons. Intervals use the 21 strips.

| Detector | Arm | Pass 1 | Pass 2 | Original | Substitute | Net (pp) [95% CI] |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | A0 | 839 | 825 | 423 | 226 | +23.48 [17.91, 29.03] |
| INP-Former | A1 | 806 | 780 | 401 | 194 | +25.68 [19.98, 31.51] |
| INP-Former | A2 | 4637 | 4664 | 3018 | 2281 | +15.89 [13.25, 18.93] |
| INP-Former | A2c | 790 | 759 | 380 | 178 | +25.57 [19.86, 31.68] |
| INP-Former | A2cs | 778 | 763 | 388 | 186 | +25.96 [19.97, 32.21] |
| INP-Former | A2s | 4619 | 4737 | 3055 | 2315 | +16.02 [13.36, 18.97] |
| INP-Former | A3 | 771 | 806 | 414 | 23 | +50.71 [45.41, 55.41] |
| INP-Former | A3s | 766 | 813 | 410 | 22 | +50.65 [45.65, 55.19] |
| INP-Former | A4 | 781 | 806 | 414 | 27 | +49.55 [44.19, 54.29] |
| INP-Former | A4s | 764 | 803 | 410 | 21 | +50.92 [46.23, 55.18] |
| INP-Former | A5 | 775 | 821 | 410 | 28 | +49.29 [43.65, 54.19] |
| INP-Former | A5s | 760 | 809 | 418 | 24 | +51.84 [46.71, 56.15] |
| PatchCore | A0 | 519 | 548 | 381 | 134 | +47.59 [37.83, 61.83] |
| PatchCore | A1 | 520 | 540 | 362 | 129 | +44.81 [36.56, 58.45] |
| PatchCore | A2 | 2037 | 2097 | 1382 | 734 | +31.81 [25.05, 42.86] |
| PatchCore | A2c | 515 | 531 | 349 | 137 | +41.17 [31.61, 56.36] |
| PatchCore | A2cs | 517 | 534 | 357 | 127 | +44.49 [35.42, 58.47] |
| PatchCore | A2s | 2012 | 2117 | 1394 | 724 | +33.30 [25.87, 44.75] |
| PatchCore | A3 | 652 | 687 | 517 | 5 | +78.53 [75.50, 81.41] |
| PatchCore | A3s | 651 | 674 | 505 | 7 | +76.50 [73.56, 79.32] |
| PatchCore | A4 | 660 | 683 | 515 | 4 | +77.42 [73.86, 80.92] |
| PatchCore | A4s | 662 | 680 | 508 | 7 | +75.68 [73.13, 78.13] |
| PatchCore | A5 | 664 | 672 | 504 | 7 | +74.85 [72.24, 77.66] |
| PatchCore | A5s | 672 | 690 | 516 | 6 | +75.89 [72.74, 79.13] |
| EfficientAD-S | A0 | 766 | 818 | 430 | 163 | +34.86 [27.61, 42.74] |
| EfficientAD-S | A1 | 687 | 702 | 434 | 84 | +50.95 [40.18, 65.43] |
| EfficientAD-S | A2 | 1689 | 1696 | 1074 | 396 | +40.14 [28.94, 55.12] |
| EfficientAD-S | A2c | 679 | 720 | 425 | 86 | +49.93 [37.89, 64.85] |
| EfficientAD-S | A2cs | 696 | 719 | 420 | 85 | +48.13 [35.97, 64.34] |
| EfficientAD-S | A2s | 1699 | 1709 | 1082 | 405 | +39.85 [28.74, 55.40] |
| EfficientAD-S | A3 | 753 | 773 | 532 | 5 | +69.99 [66.13, 73.41] |
| EfficientAD-S | A3s | 762 | 754 | 529 | 5 | +68.77 [65.33, 71.71] |
| EfficientAD-S | A4 | 747 | 770 | 524 | 5 | +69.48 [66.56, 72.03] |
| EfficientAD-S | A4s | 756 | 761 | 527 | 5 | +69.05 [65.58, 72.07] |
| EfficientAD-S | A5 | 765 | 756 | 529 | 3 | +68.76 [64.92, 72.09] |
| EfficientAD-S | A5s | 757 | 778 | 536 | 5 | +70.15 [66.87, 72.97] |
| Dinomaly | A0 | 619 | 635 | 441 | 107 | +53.96 [45.08, 63.23] |
| Dinomaly | A1 | 599 | 646 | 467 | 47 | +70.12 [62.82, 77.03] |
| Dinomaly | A2 | 1017 | 1037 | 729 | 139 | +58.01 [50.94, 65.27] |
| Dinomaly | A2c | 592 | 656 | 466 | 54 | +69.59 [62.44, 76.95] |
| Dinomaly | A2cs | 591 | 656 | 465 | 53 | +69.71 [61.45, 77.97] |
| Dinomaly | A2s | 1003 | 1047 | 729 | 133 | +59.42 [52.95, 65.85] |
| Dinomaly | A3 | 647 | 673 | 531 | 6 | +81.14 [79.38, 82.92] |
| Dinomaly | A3s | 638 | 667 | 535 | 6 | +82.92 [80.97, 84.68] |
| Dinomaly | A4 | 648 | 670 | 535 | 6 | +81.64 [79.84, 83.45] |
| Dinomaly | A4s | 637 | 671 | 532 | 6 | +82.57 [80.59, 84.39] |
| Dinomaly | A5 | 636 | 667 | 531 | 6 | +82.55 [79.84, 85.12] |
| Dinomaly | A5s | 641 | 666 | 525 | 6 | +80.97 [79.07, 82.80] |

### S2c. Reselection bootstrap and empirical-rank sensitivity

A secondary reselection bootstrap (3,000 paired draws per cluster unit) expanded ordered cluster copies and re-truncated both pass lists to 747 marks inside every draw. Every A4 $-$ A2, A5 $-$ A2, and A4 $-$ A0 21-strip interval remained strictly positive. Separately, applying empirical upper-tail ranking before peak extraction rather than native signed scores changed $\Delta R$ by at most 0.268 pp across all 32 detector $\times$ arm $\times$ workload cells.

| Detector | A4 - A2 | A5 - A2 | A4 - A5 | A4 - A0 | Max. abs. rank shift (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | +21.4 [16.2, 28.6] | +21.8 [16.3, 29.0] | -0.4 [-2.3, 1.6] | +24.1 [18.5, 32.8] | 0.134 |
| PatchCore | +38.3 [28.0, 45.9] | +38.2 [27.6, 45.1] | +0.1 [-1.7, 3.3] | +29.6 [23.3, 39.2] | 0.134 |
| EfficientAD-S | +22.4 [8.4, 29.6] | +22.6 [9.1, 30.0] | -0.3 [-2.8, 1.9] | +33.2 [28.2, 38.4] | 0.268 |
| Dinomaly | +15.8 [11.5, 22.8] | +16.2 [11.5, 23.0] | -0.4 [-2.0, 1.6] | +27.6 [22.4, 35.3] | 0.134 |

### S2d. Block occupancy, spatial coincidence, and pixel/feature controls

**Post hoc decomposition of Table IV.** For each pairing $\pi$ (original or cyclic substitute), let $n_{1b}$ and $n_{2,\pi(b)}$ count marks on the paired blocks. Their smaller count bounds the number that could match regardless of location. Thus $C_\pi=\sum_b\min(n_{1b},n_{2,\pi(b)})$ is the upper bound on feasible one-to-one matches given block occupancy. We pool counts across strips. The realized fraction $m_\pi/C_\pi$ measures spatial coincidence within 6 px among those possible pairs (Table IV(c)), whereas Table IV(a) divides the same match count by all 747 first-pass marks.

| Detector | Arm | Original m / C | Original (%) | Substitute m / C | Substitute (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | A0 | 374 / 534 | 70.04 | 191 / 420 | 45.48 |
| INP-Former | A2 | 375 / 533 | 70.36 | 172 / 409 | 42.05 |
| INP-Former | A4 | 388 / 467 | 83.08 | 25 / 253 | 9.88 |
| PatchCore | A0 | 540 / 601 | 89.85 | 199 / 377 | 52.79 |
| PatchCore | A2 | 489 / 590 | 82.88 | 213 / 401 | 53.12 |
| PatchCore | A4 | 569 / 601 | 94.68 | 7 / 203 | 3.45 |
| EfficientAD-S | A0 | 410 / 461 | 88.94 | 144 / 321 | 44.86 |
| EfficientAD-S | A2 | 446 / 553 | 80.65 | 99 / 356 | 27.81 |
| EfficientAD-S | A4 | 518 / 557 | 93.00 | 4 / 243 | 1.65 |
| Dinomaly | A0 | 524 / 582 | 90.03 | 145 / 319 | 45.45 |
| Dinomaly | A2 | 544 / 599 | 90.82 | 77 / 286 | 26.92 |
| Dinomaly | A4 | 591 / 612 | 96.57 | 6 / 221 | 2.71 |

For PatchCore A4 only seven of 203 possible substitute matches coincided. The released occupancy totals retain the original strip grouping.

**Pixel and feature checks.** For D, a first-pass cutoff calibrated on A4 produced 807 marks with A4 and 52,102 with A2. The fixed-count table uses 747 marks per pass. The full repeat-scan LF row (A_LF) alone is archival and uses pre-correction crops. S3c gives corrected LF reader results.

| Score | A2 / A4 / A5 net (pp) | A4 - A2 | A5 - A2 | A4 - A5 |
| --- | ---: | ---: | ---: | ---: |
| D | 4.28 / 49.93 / 35.34 | +45.65 [38.05, 53.08] | +31.06 [23.50, 40.56] | +14.59 [6.99, 22.33] |
| LF (earlier) | 22.6 / 59.2 / 57.8 | +36.5 [25.3, 42.6] | +35.2 [24.4, 41.0] | +1.3 [-1.9, 4.9] |

### S2e. Exploratory 707-pair development checks and extended training control

**Archival pre-correction results throughout S2e.** These checks used the earlier crop cache, including MuSc, AnomalyDINO-S and the older training comparison. S5a gives the corrected Table VIII comparison and S4d the corrected reader results.

**Exploratory 707-pair replay (280 rotation groups, r = 8).** The 707 development pairs occupied groups of unequal size. We reassigned intact reference banks by cyclically shifting the targets in column order within each strip by half their number, rounded down. This exploratory control differs from the slot-preserving A2 group shift in the 1,536-pair test. At K = 344 marks per pass, matched references increased net repeatability by 11.3–33.1 pp over the target shift. The four equal-workload columns give the substitute match rate (W%) and net repeatability ($\Delta R$, pp).

| Detector | Raw (A0) | Global (A1) | Cross (C-reader rule) | Matched (A4) | Matched minus Cross | Fixed A4 marks (W% / $\Delta R$) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 22.4 / 30.2 | 20.9 / 34.0 | 21.2 / 33.4 | 2.0 / 46.5 | +13.1 | 303 (2.0 / 48.5) |
| PatchCore | 27.0 / 49.7 | 27.9 / 46.8 | 27.0 / 43.0 | 0.3 / 76.2 | +33.1 | 302 (0.3 / 77.5) |
| EfficientAD-S | 18.9 / 36.9 | 8.1 / 60.8 | 7.6 / 62.2 | 0.0 / 73.5 | +11.3 | 402 (0.2 / 74.4) |
| Dinomaly | 19.5 / 50.0 | 9.9 / 63.7 | 10.2 / 63.1 | 0.0 / 75.6 | +12.5 | 304 (0.0 / 74.3) |

**Fixed cuts on the development sample.** Using the 760 guarded calibration blocks, we compared each detector with and without the pointwise median of six repeat maps. These archived fixed-cut counts and the arm replay above are separate runs. In particular the EfficientAD-S lists contain 401 and 402 marks, respectively.

| Learned detector | Matched marks | Matched same (%) | Matched other (%) | Matched corrected pp | Raw marks | Raw other (%) | Raw corrected pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| INP | 303 | 153 (50.5) | 6 (2.0) | 48.5 [42.7, 54.4] | 306 | 60 (19.6) | 33.7 [26.6, 40.6] |
| P | 302 | 235 (77.8) | 1 (0.3) | 77.5 [72.4, 82.5] | 251 | 68 (27.1) | 49.8 [41.8, 58.7] |
| E | 401 | 299 (74.6) | 1 (0.2) | 74.3 [65.9, 80.4] | 393 | 81 (20.6) | 36.4 [28.6, 44.3] |
| Di | 304 | 226 (74.3) | 0 (0.0) | 74.3 [68.9, 79.5] | 301 | 56 (18.6) | 52.5 [45.5, 59.7] |

**Factorial comparison of donor schedule and MAD support for D (r = 8) and archived roll-wide standardization control (r = 0).** Crossing shared vs separated donor parity with full-strip vs pass-specific MAD pools on the 760 guarded calibration blocks shows that pass-specific MAD estimation accounts for ~30 pp of D's reduction in repeat-scan agreement (76.6% $\rightarrow$ 46.4% or 74.5% $\rightarrow$ 44.2%), whereas donor separation accounts for ~2 pp. Separately, per-position roll-wide standardization of raw learned scores (archived r = 0 protocol, where 1,024 calibration blocks touch only 563 of 765 groups) worsened different-block matching for INP-Former, PatchCore, and Dinomaly.

| D schedule / MAD (r = 8) | 1,000-pair marks (Same %) | 707 marks | 707 Same (%) | 707 Other (%) | 707 $\Delta R$ (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Historical shared/full (1,024 cal.) | 301 (84.72%) | 236 | 208 (88.14%) | 0 (0.00%) | 88.14 |
| Shared/full (760 cal.) | 472 (73.31%) | 329 | 252 (76.60%) | 0 (0.00%) | 76.60 |
| Shared/pass (760 cal.) | 479 (39.04%) | 321 | 149 (46.42%) | 0 (0.00%) | 46.42 |
| Separated/full (760 cal.) | 473 (68.29%) | 329 | 245 (74.47%) | 0 (0.00%) | 74.47 |
| Strict separated/pass (760 cal.) | 462 (36.80%) | 310 | 137 (44.19%) | 0 (0.00%) | 44.19 |

| Method | Other (%) | $\Delta R$ pp |
|---|---:|---:|
| INP | 19.7 $\rightarrow$ 44.4 | 31.3 $\rightarrow$ 25.8 |
| P | 28.1 $\rightarrow$ 40.5 | 46.7 $\rightarrow$ 19.7 |
| E | 19.8 $\rightarrow$ 19.8 | 36.6 $\rightarrow$ 55.7 |
| Di | 18.5 $\rightarrow$ 32.1 | 49.4 $\rightarrow$ 43.6 |

**Training-free competitors (AnomalyDINO-S and MuSc).** AnomalyDINO-S used frozen DINOv2-S/14 with exact cosine search over 2,244,608 patch features from 512 unlabeled blocks. MuSc used ViT-L/14 (518-square input, layers 6/12/18/24, local radii 1/3/5, closest 5 of 19 unlabeled peers). Under guarded fixed cuts, same-column MuSc peers lowered different-block matching from 62.1% to 14.0% (372 vs 914 marks). At equal workload (K = 344/pass), same-column minus random MuSc raised $\Delta R$ by +21.80 pp [13.52, 30.30]. In a separate sensitivity check excluding all historically surveyed blocks from the random MuSc peer pool (leaving 19-peer draws restricted to unscreened blocks), different-block matching changed by $-$0.34 pp [$-$1.44, 0.95] at the guarded cut ($\Delta R$ 8.47 vs 8.06 pp for that restricted rerun), and at K = 344 that rerun gave 237/211 matches ($\Delta R$ 7.56 pp), compared with 236/211 (7.3 pp) for the primary random-peer run in the table below.

In a post hoc sensitivity check holding AnomalyDINO-S features and neighbors fixed, smoothing at resized coordinates gave 20/14 P1 half/sham hits and removing smoothing gave 23/15 (vs 3/3 under authors' native 4-px smoothing). On 20 prelocalized blocks (L40S), AnomalyDINO-S took 327.63 ms/block (16.37 h/roll) and MuSc 137.50 ms/block (6.87 h/roll, amortized over a 20-image mutual batch). Cells give original matches / substitute matches / first-pass marks at the guarded cut and original / substitute matches at K = 344. P1 H/S gives half-contrast and sham hits. The final column reports diagnostic hits within the previously graded frame using global fits. Detections outside that frame were excluded.

| Competitor | Guarded counts (W%) | Guarded $\Delta R$ [95%] | K=344 counts ($\Delta R$) | P1 H/S | P2 AUROC [95%] | Diag. Fr31 / W28 / W113 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| AnomalyDINO-S | 210/73/316 (23.1%) | 43.4 [32.2, 58.2] | 237 / 82 (45.1) | 3 / 3 | 0.538 [0.52, 0.57] | 11 / 1 / 18 |
| MuSc (random) | 262/231/372 (62.1%) | 8.3 [$-$0.8, 17.9] | 236 / 211 (7.3) | 0 / 0 | 0.593 [0.54, 0.66] | 0 / 1 / 4 |
| MuSc (same-col.) | 361/128/914 (14.0%) | 25.5 [21.0, 30.7] | 128 / 28 (29.1) | 1 / 3 | 0.561 [0.49, 0.64] | 8 / 2 / 22 |

**Earlier training checks (pre-correction).** We trained the extended global fits on the same 512 training blocks, with 64 validation blocks (schedules in S5a). This exclusion covered targets. Thirty training blocks also served as calibration references (S1c). We retained the original seeds (631 for INP-Former, 647 for Dinomaly and EfficientAD-S) and fixed the final updates in advance. Training took 960.4, 248.3 and 571.3 s, respectively, on L40S with zero FP32 retries. We rescored both schedules on the same device. The original short runs agreed closely with the archived maps.

On the 1,536 confirmatory pairs at K = 747 per pass, the A4 gain over A2 remained positive for all three extended fits in the paired 21-strip intervals. A5 differed from A4 by at most 0.7 pp. W% denotes the different-block rate. The last column reports the change in the A4 $-$ A2 contrast with longer training.

| Extended global fit | A0 W% / $\Delta R$ | A2 W% / $\Delta R$ | A4 W% / $\Delta R$ | A5 W% / $\Delta R$ | A4 $-$ A2 [strip CI] | A5 $-$ A2 [strip CI] | Long$-$short A4$-$A2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former (8,192) | 20.62 / 36.55 | 15.93 / 39.22 | 1.07 / 62.92 | 0.94 / 63.32 | +23.69 [17.03, 29.38] | +24.10 [17.26, 30.18] | +4.28 [$-$1.49, 10.21] |
| Dinomaly (5,000) | 16.73 / 53.68 | 9.37 / 62.78 | 0.80 / 77.24 | 1.07 / 77.91 | +14.46 [7.85, 20.03] | +15.13 [8.51, 20.45] | +1.20 [$-$1.43, 4.02] |
| EfficientAD-S (17,500) | 10.04 / 60.37 | 4.28 / 65.60 | 0.80 / 75.37 | 0.94 / 75.50 | +9.77 [5.10, 14.10] | +9.91 [5.31, 14.10] | $-$8.03 [$-$14.80, 0.58] |

The global wall check uses the same fit for all 85 historical and 28 fresh spots. S4a describes the separate strip-holdout comparison. Fresh-31 counts clear boundary sites and Broad includes faint sites. Parentheses give mean recovery over 121-486 marks. H/S gives half-contrast and sham counts. The short rows report drift from the archived fit. The extended rows give paired changes from short training in pp.

| Global fit (updates) | Clear 243 (%) | Broad 243 (%) | Wall cut / 624 | P1 82 H/S (net) | Drift or gain [95% CI] |
| --- | ---: | ---: | ---: | ---: | --- |
| INP-Former, short (1,024) | 11 (33.9) | 26 (29.6) | 78 / 65 | 21 / 11 (10) | +0.00 pp drift vs archive |
| INP-Former, extended (8,192) | 14 (47.2) | 28 (33.1) | 87 / 79 | 33 / 11 (22) | Clear avg +13.4 [4.2, 24.5] / Wall K=624 +12.4 [5.2, 20.0] |
| Dinomaly, short (4,096) | 20 (72.6) | 53 (60.4) | 92 / 72 | 31 / 15 (16) | -0.01 pp drift vs archive |
| Dinomaly, extended (5,000) | 21 (73.7) | 54 (60.9) | 93 / 72 | 35 / 14 (21) | Clear avg +1.0 [$-$0.9, 3.3] / Wall K=624 0.0 [$-$3.6, 3.6] |
| EfficientAD-S, short (4,096) | 11 (37.2) | 29 (34.0) | 84 / 73 | 22 / 13 (9) | +0.00 pp drift vs archive |
| EfficientAD-S, extended (17,500) | 15 (52.7) | 42 (46.6) | 93 / 79 | 43 / 23 (20) | Clear avg +15.5 [5.6, 27.4] / Wall K=624 +5.3 [0.9, 10.4] |

### S2f. List length and matching radius (Fig. 4)

We varied the number of accepted marks after 8-px suppression. For each list length, we recomputed maximum one-to-one matches at 3, 6 and 9 px, using the same 1,536 block pairs. The two count columns give same-block / different-block matches at 6 px. The last three columns give the column-matched minus cross-column change in net repeatability (pp). The 32 marks/MP, 6-px setting reproduces the original comparison. The other settings are exploratory.

| Detector | Marks/MP | K | A2 counts | A4 counts | 3 px | 6 px | 9 px |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 8 | 186 | 105 / 42 | 123 / 3 | 29.03 | 30.65 | 30.11 |
| INP-Former | 16 | 373 | 193 / 69 | 221 / 7 | 23.59 | 24.13 | 23.86 |
| INP-Former | 32 | 747 | 375 / 172 | 388 / 25 | 20.75 | 21.42 | 21.55 |
| INP-Former | 64 | 1495 | 798 / 479 | 692 / 58 | 18.53 | 21.07 | 20.54 |
| PatchCore | 8 | 186 | 117 / 35 | 135 / 0 | 29.03 | 28.49 | 28.49 |
| PatchCore | 16 | 373 | 249 / 85 | 279 / 2 | 29.49 | 30.29 | 30.83 |
| PatchCore | 32 | 747 | 489 / 213 | 569 / 7 | 33.20 | 38.29 | 38.29 |
| PatchCore | 64 | 1495 | 985 / 491 | 1086 / 23 | 32.24 | 38.06 | 38.80 |
| EfficientAD-S | 8 | 186 | 136 / 2 | 143 / 1 | 4.30 | 4.30 | 4.30 |
| EfficientAD-S | 16 | 373 | 234 / 11 | 267 / 1 | 11.26 | 11.53 | 11.26 |
| EfficientAD-S | 32 | 747 | 446 / 99 | 518 / 4 | 21.95 | 22.36 | 22.09 |
| EfficientAD-S | 64 | 1495 | 955 / 344 | 895 / 26 | 15.65 | 17.26 | 17.79 |
| Dinomaly | 8 | 186 | 145 / 4 | 154 / 2 | 4.84 | 5.91 | 5.91 |
| Dinomaly | 16 | 373 | 300 / 19 | 310 / 3 | 4.83 | 6.97 | 6.70 |
| Dinomaly | 32 | 747 | 544 / 77 | 591 / 6 | 14.06 | 15.80 | 17.14 |
| Dinomaly | 64 | 1495 | 1030 / 262 | 1149 / 21 | 22.88 | 24.08 | 24.68 |

**From A2 to A4 at 64 marks/MP.** INP-Former lost 106 original matches and 421 substitute matches, gaining 315 net matches. EfficientAD-S lost 60 and 318, respectively. Both original-rate intervals exclude zero. The EfficientAD-S net interval includes zero at 64 marks/MP and excludes zero at 16. The paired pointwise intervals below use 10,000 strip draws with seed 20261213.

| Detector | Marks/MP | Original (pp) | Substitute (pp) | Net (pp) |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 8 | +9.68 [-4.89, 24.86] | -20.97 [-41.13, -3.16] | +30.65 [14.08, 41.58] |
| INP-Former | 16 | +7.51 [-3.59, 17.87] | -16.62 [-31.55, -4.78] | +24.13 [13.03, 33.78] |
| INP-Former | 32 | +1.74 [-3.58, 6.66] | -19.68 [-29.59, -11.28] | +21.42 [14.18, 28.16] |
| INP-Former | 64 | -7.09 [-11.92, -2.33] | -28.16 [-35.15, -21.39] | +21.07 [16.98, 25.10] |
| PatchCore | 8 | +9.68 [3.56, 16.25] | -18.82 [-29.91, -2.14] | +28.49 [11.92, 39.89] |
| PatchCore | 16 | +8.04 [3.07, 13.35] | -22.25 [-32.13, -8.35] | +30.29 [15.77, 40.21] |
| PatchCore | 32 | +10.71 [5.76, 14.87] | -27.58 [-34.52, -15.53] | +38.29 [24.63, 45.72] |
| PatchCore | 64 | +6.76 [3.42, 10.13] | -31.30 [-38.32, -18.92] | +38.06 [25.16, 45.93] |
| EfficientAD-S | 8 | +3.76 [-2.82, 10.35] | -0.54 [-1.88, 0.02] | +4.30 [-2.61, 11.33] |
| EfficientAD-S | 16 | +8.85 [0.91, 14.86] | -2.68 [-4.16, -1.04] | +11.53 [2.38, 18.72] |
| EfficientAD-S | 32 | +9.64 [2.90, 13.79] | -12.72 [-19.79, -2.85] | +22.36 [6.87, 32.69] |
| EfficientAD-S | 64 | -4.01 [-8.57, -0.25] | -21.27 [-32.44, -4.67] | +17.26 [-0.45, 29.58] |
| Dinomaly | 8 | +4.84 [-0.09, 10.80] | -1.08 [-3.74, 0.03] | +5.91 [0.53, 12.41] |
| Dinomaly | 16 | +2.68 [-0.88, 6.03] | -4.29 [-10.07, -0.04] | +6.97 [1.26, 13.80] |
| Dinomaly | 32 | +6.29 [1.82, 10.35] | -9.50 [-15.06, -4.46] | +15.80 [8.42, 22.40] |
| Dinomaly | 64 | +7.96 [4.63, 11.25] | -16.12 [-20.74, -10.72] | +24.08 [18.27, 28.90] |

### S2g. Identifying the block on the other pass and testing reference reuse (Fig. 5a)

These follow-up checks use the same 192 groups as Table IV. We resampled the same 21 strips jointly across conditions 10,000 times with seed 20261213, except that the comparison with the pooled reference uses the original Table IV draws. We kept the ranked lists fixed and formed ratios from the totals in each draw. Intervals below are pointwise percentile intervals. Each selecting detector contributes 747 marks unless specified otherwise.

**Unmodified second-pass maps (Fig. 5a).** For each first-pass mark, we kept the track and within-block location fixed. A second detector supplied the maximum raw score within the intersection of the inner mask and a closed 6-px disk on each of the eight second-pass targets. Each target compared with seven alternatives. A first-place tie across t blocks earns 1/t credit. Pairwise wins count ties as one half. For INP-Former and Dinomaly selections the two scoring detectors were PatchCore and EfficientAD-S. For PatchCore and EfficientAD-S selections they were INP-Former and Dinomaly. We averaged credits after ranking with each detector separately. They share training data, and the two transformer models also share a backbone family.

| Selecting detector | First A0 (%) | A2 (%) | A4 (%) | A4 - A2 (pp) | Reverse (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 29.4 | 32.9 | 53.5 | +20.62 [14.71, 24.96] | +18.88 [11.60, 25.52] |
| PatchCore | 39.8 | 39.9 | 65.6 | +25.70 [13.65, 32.15] | +25.77 [13.98, 31.47] |
| EfficientAD-S | 40.5 | 52.1 | 73.2 | +21.08 [5.39, 31.47] | +19.68 [4.06, 30.27] |
| Dinomaly | 51.8 | 63.2 | 78.0 | +14.79 [7.70, 21.14] | +14.39 [8.03, 20.62] |

Reverse exchanges the roles of the two passes. For the spatial control, we drew 16 other positions without replacement on each selected block, more than 12 px from the mark and in the same decile of edge strength. We used the gradient magnitude of the mean of 760 calibration crops. Control positions matched the local edge strength, without undergoing peak selection. Pairwise wins compare each original score with all seven alternatives. The phase check restricts comparison to the closest phase.

| Selector | Control A2 / A4 (%) | Control gain (pp) | Pairwise gain (pp) | Closest phase (pp) |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 13.0 / 13.1 | +0.1 [-0.4, 0.7] | +15.7 [12.1, 18.4] | +16.5 [13.0, 19.3] |
| PatchCore | 13.2 / 13.8 | +0.6 [-0.2, 1.3] | +18.0 [10.3, 22.0] | +17.9 [10.3, 22.0] |
| EfficientAD-S | 13.2 / 13.6 | +0.4 [-0.2, 0.9] | +14.4 [4.2, 21.2] | +14.6 [3.6, 21.8] |
| Dinomaly | 13.4 / 13.5 | +0.1 [-0.3, 0.6] | +8.9 [4.8, 12.6] | +8.9 [4.2, 13.2] |

**List length.** First-place percentages for A2 / A4 at the four budgets in Fig. 4. Each list is a prefix of the ranking for its own condition.

| Selector | 186 | 373 | 747 | 1,495 |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 48.9 / 78.5 | 40.5 / 65.7 | 32.9 / 53.5 | 26.9 / 42.8 |
| PatchCore | 52.4 / 75.8 | 45.4 / 70.8 | 39.9 / 65.6 | 33.9 / 57.5 |
| EfficientAD-S | 84.1 / 92.2 | 68.8 / 84.3 | 52.1 / 73.2 | 42.3 / 58.7 |
| Dinomaly | 86.8 / 89.8 | 78.6 / 85.8 | 63.2 / 78.0 | 48.2 / 66.2 |

**Holding the four lists fixed.** Each pass produced one list with odd reference ordinals and one with even ordinals. Pairing odd with odd and even with even reused the same physical references. Odd with even and even with odd kept the references disjoint. The first three columns combine both pairings per condition, giving 1,494 marks. The pooled reference uses all 7 to 12 eligible blocks within each track and pass.

| Detector | Shared (%) | Disjoint (%) | Shared - disjoint (pp) | Six - pooled net (pp) |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 53.15 | 52.34 | +0.80 [0.25, 1.51] | -0.94 [-2.70, 0.72] |
| PatchCore | 78.98 | 76.24 | +2.74 [2.01, 3.56] | -1.34 [-3.24, 0.65] |
| EfficientAD-S | 69.95 | 69.28 | +0.67 [0.19, 1.21] | -0.94 [-2.45, 0.62] |
| Dinomaly | 79.52 | 79.18 | +0.33 [0.11, 0.60] | -0.27 [-1.60, 1.13] |

The released strip totals reproduce these estimates. Block identity can reflect ordinary differences in engraving, position or illumination as well as damage.

### S2h. Positionwise residual scaling check

We used the same 1,536 pairs and first fits as Table IV, with 747 positions per pass. In the pooled condition, we divided the signed difference in Eq. (2) by the median absolute deviation of the 760 calibration scores at that position. Each scale was positive. In the mixed condition, we used the root mean square of the pooled scale and the median absolute deviation of the six reference scores. This gives both scales equal weight. Neither condition uses the target to estimate the scale.

The paired strip intervals at 747 marks use 10,000 draws. The pooled scale is specific to each detector and common across reference rules.

| Detector | Scale | A2 net (pp) | A4 net (pp) | A4 - A2 (pp) | Change from A4 native |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | Native | 27.18 | 48.59 | +21.4 [14.2, 28.2] | +0.0 [0.0, 0.0] |
| INP-Former | Pooled | 30.25 | 54.48 | +24.2 [16.0, 31.0] | +5.9 [2.5, 9.6] |
| INP-Former | Mixed | 30.12 | 61.58 | +31.5 [23.8, 37.7] | +13.0 [10.5, 15.6] |
| PatchCore | Native | 36.95 | 75.23 | +38.3 [24.6, 45.7] | +0.0 [0.0, 0.0] |
| PatchCore | Pooled | 29.59 | 76.84 | +47.3 [30.3, 55.1] | +1.6 [-2.5, 5.3] |
| PatchCore | Mixed | 24.36 | 69.21 | +44.8 [30.9, 51.7] | -6.0 [-9.8, -1.9] |
| EfficientAD-S | Native | 46.45 | 68.81 | +22.4 [6.9, 32.7] | +0.0 [0.0, 0.0] |
| EfficientAD-S | Pooled | 53.01 | 79.52 | +26.5 [5.2, 40.0] | +10.7 [6.7, 14.7] |
| EfficientAD-S | Mixed | 53.01 | 75.90 | +22.9 [1.4, 36.8] | +7.1 [3.3, 11.0] |
| Dinomaly | Native | 62.52 | 78.31 | +15.8 [8.4, 22.4] | +0.0 [0.0, 0.0] |
| Dinomaly | Pooled | 68.67 | 85.01 | +16.3 [2.4, 28.0] | +6.7 [4.2, 9.5] |
| Dinomaly | Mixed | 63.59 | 81.79 | +18.2 [6.5, 27.8] | +3.5 [1.9, 5.2] |

**First-fit reader checks.** Entries show clear contacts and wall spots among 243 marks, followed by weighted panel AP (%).

| Detector | Global, pooled | C-reader, pooled | Matched, native | Matched, pooled |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 11 / 10 / 21.2 | 11 / 9 / 21.7 | 15 / 13 / 28.7 | 15 / 15 / 24.6 |
| PatchCore | 15 / 8 / 29.0 | 17 / 7 / 27.1 | 22 / 11 / 41.0 | 27 / 14 / 44.9 |
| EfficientAD-S | 14 / 19 / 20.7 | 14 / 19 / 20.9 | 15 / 18 / 22.9 | 14 / 20 / 22.4 |
| Dinomaly | 16 / 20 / 27.7 | 16 / 20 / 28.4 | 22 / 19 / 31.8 | 16 / 21 / 30.7 |

**Matched references at equal nominal densities.** Each pair gives native / pooled. The two densities correspond to 373 / 747 marks on the repeat scans and 243 / 486 marks on the 1,000 reader blocks.

| Detector | 16, net (pp) | 16, contacts | 32, net (pp) | 32, contacts |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 57.4 / 62.7 | 15 / 15 | 48.6 / 54.5 | 15 / 15 |
| PatchCore | 74.3 / 74.0 | 22 / 27 | 75.2 / 76.8 | 28 / 30 |
| EfficientAD-S | 71.3 / 81.5 | 15 / 14 | 68.8 / 79.5 | 16 / 16 |
| Dinomaly | 82.3 / 85.5 | 22 / 16 | 78.3 / 85.0 | 26 / 20 |

The 1,536 primary and 1,000 reader targets shared 0 target blocks and 135 tracks. The reader reference pool included 56 primary targets, and the two reference pools shared 142 physical blocks. The 40 rows in `figures/same_density.csv` cover A0, A1, A4, A1_scaled and A4_scaled at both densities for the four detectors.

### S2i. Mark distribution across blocks and fixed-block identification (Fig. 5b)

We kept the highest peak per block, then the 747 highest of these peaks per method. The first column of counts gives the number of distinct blocks in each unrestricted list. First-place rates (%) use the restricted lists, the same two observers, search radius, fractional tie credit and 10,000 paired strip draws as in S2g. Changes use unrounded rates.

| Selector | Blocks A2 / A4 | Raw (%) | A2 (%) | A4 (%) | A4 - A2 (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 375 / 562 | 34.47 | 40.83 | 51.00 | +10.17 [7.66, 12.66] |
| PatchCore | 364 / 542 | 48.53 | 53.55 | 62.32 | +8.77 [5.98, 11.57] |
| EfficientAD-S | 430 / 579 | 37.28 | 61.24 | 70.08 | +8.84 [4.83, 13.03] |
| Dinomaly | 512 / 567 | 51.74 | 63.99 | 75.10 | +11.11 [7.86, 14.55] |

**Holding block identity fixed.** The two 747-block lists can cover different blocks. For this follow-up we took one maximum on each of the same 1,536 blocks with no cutoff. Only the location chosen on the first pass varies. The two other detectors rank the eight blocks on the second pass using their unmodified scores as in S2g. First-place credit measures block identification. This comparison does not use the 747-mark operating budget.

| Selector | Raw (%) | A1 (%) | A2 (%) | A4 (%) | A4 - A2, pointwise |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 27.12 | 35.12 | 35.68 | 40.04 | +4.36 [2.65, 6.12] |
| PatchCore | 39.84 | 44.56 | 44.37 | 49.74 | +5.37 [3.75, 7.09] |
| EfficientAD-S | 28.94 | 47.23 | 47.36 | 50.55 | +3.19 [1.34, 5.07] |
| Dinomaly | 39.65 | 50.23 | 49.51 | 55.27 | +5.76 [4.30, 7.12] |

**What a single template removes.** We added A1 to the fixed-block identification analysis after examining the other three rules. A1 subtracts the pixelwise median score over 760 calibration blocks, whereas A4 uses six repeats on the target track. These rules differ in both reference size and location. A2 preserves the size and reassigns the same sets of six.

The additive model in Section IV-B also describes the global template. Write $C_c(u)=\bar C(u)+\delta_c(u)$, where $\bar C$ is common to the roll. An ideal global template removes $\bar C$ and leaves $\delta_c$. A reference from another track leaves $\delta_c-\delta_d$. If the two track deviations vary independently, their variances add. This post hoc explanation is consistent with PatchCore's net repeatability of 41.8 pp for A1 and 36.9 pp for A2, both below 45.6 pp for raw scores (S2b).

The table below reports simultaneous 95% intervals for the 12 fixed-block contrasts. We used 10,000 paired draws of 21 strips (seed 20261213). Applying the max-standardized procedure in S2b to these 12 contrasts gave a critical value of 2.801 (versus 2.621 for the eight contrasts in S2b). Fig. 5(b) and the preceding table give pointwise intervals. Gains use unrounded rates.

| Selector | A4 - A0 (pp) | A4 - A1 (pp) | A4 - A2 (pp) |
| --- | ---: | ---: | ---: |
| INP-Former | +12.92 [10.31, 15.54] | +4.92 [1.97, 7.87] | +4.36 [1.88, 6.85] |
| PatchCore | +9.90 [6.60, 13.19] | +5.18 [2.80, 7.55] | +5.37 [3.02, 7.72] |
| EfficientAD-S | +21.61 [18.60, 24.63] | +3.32 [0.85, 5.79] | +3.19 [0.51, 5.87] |
| Dinomaly | +15.62 [13.55, 17.70] | +5.05 [2.85, 7.24] | +5.76 [3.73, 7.79] |

The simultaneous intervals exclude zero in all twelve contrasts. The released strip counts and fractional first-place credits are in `all_blocks_by_strip.csv`.

**Counting blocks versus positions.** At 1,495 marks INP-Former matched 798 positions on 362 blocks with A2 and 692 on 535 blocks with A4. Its first-pass lists spanned 543 and 892 blocks in total. EfficientAD-S matched 955 positions on 510 blocks and 895 on 679 blocks, respectively. A matched block has at least one original match. A block with a selected mark need not have a match.

### S2j. Original matches with no counterpart on any of seven substitutes

This post hoc check uses the same 747 marks per pass as Table IV. A first-pass mark is ineligible if any mark on the second-pass list lies within 6 pixels on any of the seven other blocks in its track. A substitute mark can exclude more than one first-pass mark. We then count maximum one-to-one matches on the original block. We do not replace excluded marks. This counts positions with an unambiguous match among the eight sampled blocks, without assuming that those positions are defects.

The first four numerical columns use the indicated rule on both passes. In the last two columns only the first-pass rule changes. The second-pass list stays fixed at the 747 raw detections, including for the exclusion step.

| Detector | Raw | Global | A2 | A4 | A2 then raw | A4 then raw |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 139 | 176 | 172 | 347 | 145 | 147 |
| PatchCore | 283 | 274 | 251 | 530 | 237 | 292 |
| EfficientAD-S | 225 | 341 | 319 | 497 | 225 | 232 |
| Dinomaly | 339 | 454 | 435 | 568 | 333 | 358 |

Changes in percentage points use the original denominator of 747. We resampled the same 21 strips as in S2g. Each entry gives the difference and the pointwise 95% interval.

| Detector | A4 - raw | A4 - A2 | A4 - raw, fixed | A4 - A2, fixed |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | +27.84 [22.76, 32.51] | +23.43 [16.89, 28.43] | +1.07 [-3.52, 4.90] | +0.27 [-4.65, 3.79] |
| PatchCore | +33.07 [19.51, 41.28] | +37.35 [22.92, 45.08] | +1.20 [-12.42, 9.50] | +7.36 [-7.26, 15.75] |
| EfficientAD-S | +36.41 [31.21, 40.90] | +23.83 [9.03, 33.52] | +0.94 [-3.36, 4.43] | +0.94 [-9.74, 7.60] |
| Dinomaly | +30.66 [23.59, 36.86] | +17.80 [10.16, 24.20] | +2.54 [-3.92, 8.13] | +3.35 [-2.49, 8.11] |

The larger gains require changing both lists. With the second list fixed, a distinctive location that falls below its cutoff cannot match. The ranking test in Fig. 5 reads the unmodified score at that location whether or not the second detector listed it.

<a id="s3-probes-seams"></a>

## Section S3. Seam Optical Disagreement, Signal Probes, and Predicted Scratch Paths

### S3a. Optical disagreement in paired windows and at 17 strip seams

**Four reference families in Table II(a).** In strips 6, 14 and 21, 297 of 352 windows supported all four comparisons. For each 192 $\times$ 192 crop, search lattice offsets $|k|\le10$ laterally and $|m|\le8$ circumferentially, omit the query and require at least 60 valid copies. Subtract each residual image's median. Report the median across windows of the clipped RMS at block edges and the mean signed residual on bright walls. Wall bias requires at least 30 wall pixels and is available in 242 windows.

The horizontal reference uses the median of three or four bilinearly aligned neighbors at $m=0$, $k=\pm1,\pm2$. The all-repeat reference takes the pointwise median of all 67-356 accepted copies after Lanczos-4 registration. Position-weighted regression uses the intercept of a per-pixel fit on these integer crops with design $[1,-f_x,-f_y]$, where the offsets are relative to rounded positions, and weights $\exp(-(f_x^2+f_y^2)/(2\cdot0.15^2))$. The same-column reference uses the median of Lanczos-4 aligned repeats at $k=0$, $m=\pm1,\ldots,\pm8$. It permits 8-16 references. All 297 common windows had 16.

| Reference | Copies | Edge spread (297 windows) | Wall bias (242 windows) |
| --- | ---: | ---: | ---: |
| Horizontal neighbors | 3-4 | 5.39 | +3.97 |
| All repeats | 67-356 | 4.08 | +0.80 |
| Position-weighted regression | 67-356 | 4.04 | +1.10 |
| Same column | 16 | 2.12 | +0.38 |

**Disjoint-strip window check (strips 5, 11, and 18).** To check whether the Table II(a) ordering depended on the three preliminary strips (6, 14, and 21), we ran the same 121-point window grid per strip on three disjoint strips (5, 11, and 18) outside that preliminary scan. Of 363 grid locations, 308 yielded valid windows (121, 88, and 99 by strip). Eleven valid windows on strip 11 lacked support for all four reference comparisons, leaving 297 common windows (121, 77, and 99). All 297 met the bright-wall threshold of 30 pixels. The ordering and magnitude reproduced Table II(a) closely.

| Reference (strips 5, 11, 18) | Edge spread (297 windows) | Wall bias (297 windows) |
| --- | ---: | ---: |
| Horizontal neighbors | 5.75 | +3.97 |
| All repeats | 4.70 | +1.01 |
| Position-weighted regression | 4.54 | +1.13 |
| Same column | 2.19 | +0.47 |

(Horizontal-neighbor wall bias rounds to +3.97 on strips 6, 14, 21 (+3.971) and 5, 11, 18 (+3.966).)

**Before subtraction, 438 windows on 16 seams.** We compared the same surface across neighboring strips and across successive turns. Each 192 $\times$ 48 window had to register in both comparisons and contain at least 80 block-border pixels, 120 internal edge pixels and 120 flat-metal pixels. We centered each difference by its median, clipped it at three times the larger of one gray level and 1.4826 times the median absolute deviation, and computed the root mean square. Entries are medians over windows, in gray levels.

| Region | Same columns, next turn | Different columns, adjacent strip |
| --- | ---: | ---: |
| Block border | 2.24 | 6.13 |
| Flat metal | 1.33 | 1.73 |

Taking the median border discrepancy separately at each of the 16 seams also gave higher values across strips than across turns at every seam. The differences between these seam-specific medians ranged from 1.70 to 6.06 gray levels.

**Reference comparison, 17 seams.** This analysis used all seams with an engraved edge and six usable reference blocks. It did not require the windows above to contain both internal edges and flat metal. With the same clipping rule, subtraction reduced edge disagreement on all 17 seams and gave lower disagreement than the fitted blur and gain on 15. Disagreement on flat metal rose slightly on every seam. The final column gives the discrepancies after subtraction on the wrap-around rows, with medians of 2.71 and 2.65 gray levels. Adjacent seams can share a strip.

**Post hoc blur-and-gain fit.** On each 256-row tile across the available 45-47 columns, require at least 500 valid pixels. Use Gaussian $\sigma\in\{0,0.4,0.6,0.8,1.0,1.3\}$ px, testing zero once and each positive width on either side separately. For each of the 11 choices fit left intensity as gain times right intensity plus intercept by least squares, pooling all valid pixel classes. Use the minimum in-tile mean squared error (first fit on ties), then measure finite residuals by class. The direct difference and each strip's own residual were tile-median centered where more than 200 pixels were valid. Edge and metal changes below are own-6 minus direct. Wrap compares different and identical sensor columns on the repeated rows.

| Seam | Edge px | Edge: direct / blur / own-6 | Edge $\Delta$ | Metal: direct / blur / own-6 | Metal $\Delta$ | Wrap: other / same |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 561,823 | 7.96 / 6.29 / 2.78 | $-$5.18 | 1.75 / 1.53 / 1.91 | +0.15 | 2.91 / 2.33 |
| 2 | 314,697 | 4.40 / 2.53 / 2.54 | $-$1.86 | 1.68 / 1.49 / 1.79 | +0.11 | 2.53 / 2.97 |
| 3 | 329,185 | 7.23 / 5.55 / 2.88 | $-$4.34 | 1.86 / 1.64 / 1.99 | +0.13 | 2.71 / 2.66 |
| 4 | 341,365 | 8.13 / 5.63 / 2.77 | $-$5.36 | 1.89 / 1.69 / 1.99 | +0.10 | 2.74 / 2.83 |
| 5 | 327,119 | 5.41 / 3.22 / 2.74 | $-$2.67 | 1.75 / 1.56 / 1.77 | +0.02 | 2.35 / 2.19 |
| 6 | 554,120 | 7.66 / 5.21 / 2.74 | $-$4.91 | 1.78 / 1.51 / 1.91 | +0.13 | 2.62 / 2.47 |
| 7 | 324,826 | 6.78 / 4.64 / 3.07 | $-$3.71 | 1.83 / 1.68 / 1.93 | +0.10 | 2.66 / 2.67 |
| 8 | 364,204 | 4.79 / 2.80 / 2.52 | $-$2.27 | 1.61 / 1.47 / 1.71 | +0.10 | 2.83 / 2.64 |
| 9 | 361,760 | 7.32 / 5.68 / 2.92 | $-$4.41 | 1.88 / 1.70 / 1.96 | +0.07 | 3.06 / 2.67 |
| 10 | 363,493 | 6.97 / 4.72 / 2.76 | $-$4.21 | 1.82 / 1.64 / 1.94 | +0.12 | 2.63 / 2.56 |
| 11 | 349,659 | 5.72 / 3.67 / 2.88 | $-$2.84 | 1.67 / 1.51 / 1.76 | +0.09 | 3.00 / 3.09 |
| 12 | 297,375 | 7.25 / 4.41 / 2.88 | $-$4.37 | 1.85 / 1.65 / 1.95 | +0.10 | 2.76 / 2.61 |
| 13 | 79,798 | 4.13 / 2.27 / 2.62 | $-$1.51 | 1.80 / 1.60 / 1.90 | +0.11 | 2.62 / 2.65 |
| 14 | 371,237 | 4.97 / 2.94 / 2.82 | $-$2.15 | 1.65 / 1.49 / 1.75 | +0.10 | 2.34 / 2.86 |
| 15 | 338,802 | 6.08 / 4.59 / 2.83 | $-$3.25 | 1.85 / 1.63 / 1.99 | +0.14 | 2.80 / 2.92 |
| 16 | 351,283 | 5.09 / 3.53 / 2.79 | $-$2.30 | 1.67 / 1.50 / 1.77 | +0.10 | 2.81 / 2.59 |
| 17 | 361,483 | 5.56 / 3.75 / 2.70 | $-$2.85 | 1.75 / 1.57 / 1.84 | +0.09 | 2.63 / 2.59 |
| **Median** | **349,659** | **6.08 / 4.41 / 2.78** | **-3.25** | **1.78 / 1.57 / 1.91** | **+0.10** | **2.71 / 2.65** |

**Flat-metal variation and shared-reference correlation.** Within the same sensor columns, flat metal differed by a median of 2.47 gray levels between distinct block surfaces versus 1.33 between repeated captures of the same surface. Separately, across the shared overlap area of 2,452 blocks on 11 seams, integrated darkness relative to the median of four to six neighboring blocks correlated at 0.919 across strips (0.915 after trimming at six robust SDs) when both strips used the same physical neighbors, but fell to 0.25 when the two strips used separate neighbor triples.

**Shared and disjoint neighbors.** Each strip supplies its own median reference at the seam. Shared six uses the same physical neighbors on both sides of the seam. Shared three takes the three higher-row neighbors on both sides. Disjoint three A uses higher rows on the left and lower rows on the right. B reverses the assignment. Entries give median (range) in gray levels over 17 seams. Wins count seams with lower disagreement than direct / blur-and-gain, respectively.

| Method | Block edge | Edge wins | Flat metal | Metal wins |
| --- | ---: | ---: | ---: | ---: |
| Direct | 6.08 (4.13-8.13) | --- / 0 | 1.78 (1.61-1.89) | --- / 0 |
| Blur-and-gain fit | 4.41 (2.27-6.29) | 17 / --- | 1.57 (1.47-1.70) | 17 / --- |
| Shared six | 2.78 (2.52-3.07) | 17 / 15 | 1.91 (1.71-1.99) | 0 / 0 |
| Shared three | 3.25 (2.84-3.48) | 17 / 13 | 2.11 (1.89-2.20) | 0 / 0 |
| Disjoint three A | 3.74 (3.57-3.99) | 17 / 10 | 2.33 (2.19-2.43) | 0 / 0 |
| Disjoint three B | 3.74 (3.52-4.07) | 17 / 10 | 2.33 (2.19-2.43) | 0 / 0 |

Ranking the 765 tracks by median edge-gradient energy gives 153 groups per fifth. Lateral edge spread was 1.15 px in the sharpest fifth and 1.30 px in the softest. Circumferential spread was 1.02 px in both. The scan cannot separate optical variation from differences in the surface along these tracks.

### S3b. P1 transplanted contrast ladder (four learned detectors, D, and LF)

We extracted profiles against **other-column repeats**, removed a fitted plane and applied a soft mask to the connected residual. Each profile was placed at the corresponding lattice position on two blocks on other strips. The original probes were scored before human confirmation. Regenerating them with corrected crops changed median extracted areas from 52 to 35 pixels for spots and from 27 to 7 pixels for shams. This changes the test signal as well as the detector input. The 85 confirmed Wall-85 sites on 79 blocks yielded 170 retained placements. For an unmodified intensity $X$ in gray levels, let $Q$ denote its stored unsigned 16-bit value, obtained by rounding $128(X+16)$ to the nearest integer (ties to even) and clipping to [0, 65535]. For signal $\psi$ in gray levels, we added $128\alpha\psi$ to $Q$, rounded to the nearest integer (ties to even), and clipped to the same range.

**Asymmetric sham.** The full-amplitude sham uses the same position on the first neighboring repeat. Net hits subtract sham hits from half-contrast hits. S3e reports corrected learned-detector ladders and S3c the corrected D controls.

**Archival pre-correction fixed-cut ladder, including the isotonic estimates below.** We compared the half-contrast spot with a full-amplitude profile from the same position on the first neighboring repeat, applied to the same target. Net hits equal half-contrast hits minus sham hits. This measures recovery against natural neighboring variation at its original amplitude. The contrast ladder uses a calibrated 32 marks/MP cut and r = 8. At r = 0 the only change in the four signal columns was Di at full contrast (156). The sham columns show both radii. $\alpha$50 is the isotonic estimate of the contrast at 85/170 hits, with a 95% source-block bootstrap interval.

| Method | $\alpha=0$ | 0.25 | 0.5 | 1 | Sham r0/r8 | $\alpha$50 r0 to r8 | $\alpha$50 r8 95% CI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| D | 0 | 1 | 60 | 145 | 15 / 15 | 0.647 $\rightarrow$ 0.647 | [0.558, 0.717] |
| LF | 1 | 1 | 10 | 115 | 14 / 13 | 0.857 $\rightarrow$ 0.857 | [0.807, 0.921] |
| INP | 2 | 2 | 18 | 133 | 11 / 11 | 0.791 $\rightarrow$ 0.791 | [0.752, 0.837] |
| P | 1 | 2 | 5 | 91 | 7 / 5 | 0.965 $\rightarrow$ 0.965 | [0.887, unreached] |
| E | 0 | 0 | 24 | 152 | 13 / 13 | 0.738 $\rightarrow$ 0.738 | [0.704, 0.770] |
| Di | 1 | 3 | 43 | 155 | 21 / 21 | 0.686 $\rightarrow$ 0.688 | [0.637, 0.728] |

### S3c. Reference-bank ablations on D and LF

The three recomputed D conditions use separate empirical tail calibration on the same 1,024 calibration keys and 32 marks/MP cutoffs. Paired intervals resample the 79 source blocks 20,000 times (seed 20261204), keeping placements together.

**C-pixel track selection.** For target coordinate x, the nominal wrap is (x + 1,948) mod 3,896. We excluded the track closest to x, chose the remaining track whose median column was nearest the wrapped coordinate and took its six nearest rows by vertical distance. Counting all six donors per target, the median absolute lateral separations on the same strip were 1,908.0 px for D-P1, 1,907.9 px for D-P2 and 1,908.0 px for LF-Fresh. The other-strip variant applies the wrap on a different strip and is separate from C-pixel in Table III(b).

| D reference | Cut | Full | Half | Sham | Net | Base - half (pp) | Base - net (pp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Matched | 8.73 | 150 | 111 | 19 | 92 | +0.00 [0.00, 0.00] | +0.00 [0.00, 0.00] |
| C-pixel | 9.37 | 121 | 37 | 7 | 30 | +43.53 [35.47, 51.83] | +36.47 [26.37, 46.91] |
| Integer | 9.55 | 34 | 1 | 2 | -1 | +64.71 [54.82, 74.42] | +54.71 [43.33, 66.07] |

**LF search after correction.** At 243 marks, matched references recovered 16 clear boundary contacts and eight wall spots, versus eight and two with C-pixel. Replacing the five C-pixel banks changed by recentering left these counts unchanged, as did omitting the coordinate shift. Across 121 to 486 marks, mean boundary recovery was 56.13% matched, 27.44% with frozen C-pixel keys and 27.80% with updated keys.

**Archival pre-correction ablations for comparison.** All remaining S3c checks below use earlier crops, including bank size, other-strip donors, historical data and LF repeat scans.

Each pixel-bank variant refits its own empirical tails and 32 marks/MP cutoff on the same 1,024 calibration blocks (r = 8). Paired differences are default same-column minus variant in percentage points (20,000 resamples of the 79 source blocks).

| Pixel score and reference bank | Cut | Full | Half | Sham | Net | Default $-$ var. half (pp) | Default $-$ var. net (pp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| D, same column, six (default) | 8.55 | 145 | 60 | 15 | 45 | ref. | ref. |
| D, same column, three | 8.72 | 141 | 50 | 13 | 37 | +5.9 [1.8, 10.2] | +4.7 [0.0, 9.6] |
| D, same column, twelve | 8.46 | 143 | 57 | 12 | 45 | +1.8 [$-$1.7, 5.4] | +0.0 [$-$4.0, 4.1] |
| D, same strip, C-pixel | 8.67 | 92 | 19 | 6 | 13 | +24.1 [16.5, 32.5] | +18.8 [9.7, 28.0] |
| D, other strip, nearest column | 8.65 | 94 | 12 | 6 | 6 | +28.2 [20.0, 37.2] | +22.9 [12.6, 33.5] |
| D, other strip, wrapped track | 8.43 | 94 | 11 | 2 | 9 | +28.8 [20.1, 38.1] | +21.2 [10.9, 31.9] |
| D, global scale (no per-site MAD) | 8.39 | 93 | 3 | 2 | 1 | +33.5 [24.4, 43.2] | +25.9 [14.1, 37.6] |
| D, integer-pixel crops | 9.63 | 24 | 0 | 0 | 0 | +35.3 [26.2, 44.9] | +26.5 [14.7, 38.2] |

**Archival calibration size for D.** With 256 instead of 1,024 calibration blocks, the default pixel bank gave 70 instead of 60 half-contrast hits, 147 instead of 145 full-contrast hits and 19 instead of 15 sham hits.

**Archival LF feature-bank ablation (r = 8).** For the historical boundary set (Touch-28, Supplement S4a) and Fresh-31, cells give the number of clear sites recovered, with realized marks in parentheses. Columns marked @32 use a fixed 32 marks/MP cut. The other two reader columns fix K at 138 or 243. The repeat scan uses the 707 exploratory pairs with 760 guarded calibration blocks.

| Bank | Repeats | Historical @32 | Historical 138 | Fresh @32 | Fresh 243 | Scan marks | Same | Other | $\Delta R$ (pp) [95% CI] |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Default | six same-column repeats, $\pm$1-token search (default) | 21 (332) | 15 (138) | 21 (420) | 15 (243) | 291 | 195 | 6 | 64.9 [59.4, 70.2] |
| No search | the same six repeats, no search | 21 (315) | 15 (138) | 19 (364) | 15 (243) | 291 | 195 | 6 | 64.9 [59.4, 70.1] |
| Three repeats | three of the same-column repeats, $\pm$1-token search | 21 (328) | 15 (138) | 18 (411) | 15 (243) | 300 | 173 | 6 | 55.7 [49.5, 61.5] |
| C-pixel | six repeats on the C-pixel track, same strip | 12 (241) | 8 (138) | 10 (318) | 7 (243) | 202 | 133 | 77 | 27.7 [20.5, 36.3] |
| Other strip | six repeats on the wrapped track, other strip | 15 (273) | 9 (138) | 7 (303) | 6 (243) | 251 | 145 | 92 | 21.1 [13.4, 29.5] |

### S3d. Two-pass natural scratch verification (Fig. 7)

Forty scratch segments from 33 trajectories lie in the wrap-around zone and all 40 met the 0.80 cross-capture registration criterion (median correlation 0.998). Wall-minus-floor darkening along the predicted interior path in the other capture was +2.57 gray levels [1.43, 3.65] across all 40 segments (33 trajectories) and +2.31 [1.10, 3.42] on the 29 chronological segments discovered on the earlier capture (24 trajectories). Thirty-seven segments (30 trajectories, 28/23 chronological) have inner-mask path records for line-darkening AUROC against $\pm$14-px shifted parallels (2,000 paired trajectory-bootstrap draws, seed `20261204`). Each line mean required at least eight valid cell-wall samples. We pooled 37 predicted-line means against 74 parallel-line means for AUROC.

For D-P2, the other-column residuals use C-pixel on the alternate capture (S3c). The 37 scored segments used 37 supporting blocks and 222 donor slots, with a median target-to-donor separation of 1,907.9 px. Figure 7(a) uses separate raw scan windows, with the second view registered to the first and each repeat registered within four pixels. Panel (c) uses corrected crops and the recalibrated D score (1,024 calibration blocks).

| Scratch score | AUROC [95% CI], 37 segments | AUROC [95% CI], 28 chronological |
| --- | ---: | ---: |
| Signed matched | 0.882 [0.826, 0.931] | 0.872 [0.802, 0.936] |
| Signed C-pixel | 0.695 [0.642, 0.765] | 0.699 [0.631, 0.788] |
| Raw darkness | 0.717 [0.636, 0.788] | 0.710 [0.601, 0.808] |
| D matched | 0.871 [0.797, 0.930] | 0.867 [0.771, 0.937] |
| D C-pixel | 0.530 [0.444, 0.624] | 0.530 [0.437, 0.628] |

| Paired AUROC contrast | 37 segments | 28 chronological |
| --- | ---: | ---: |
| Signed matched - signed C-pixel | +0.187 [0.115, 0.249] | +0.173 [0.079, 0.262] |
| Signed matched - raw | +0.164 [0.071, 0.261] | +0.162 [0.049, 0.288] |
| D matched - D C-pixel | +0.341 [0.250, 0.431] | +0.337 [0.228, 0.436] |
| D matched - raw | +0.154 [0.064, 0.234] | +0.156 [0.030, 0.272] |

### S3e. Equal-workload transplanted wall spots across learned detectors (K = 82)

**Archival pre-correction fixed-cut context only.** With a separate 256-block calibration, the half-contrast and sham counts both rose after subtraction. The following counts use each detector's own threshold and give matched / raw hits out of 170.

| Detector | Half | Full | Sham |
|---|---:|---:|---:|
| INP-Former | 58 / 16 | 162 / 133 | 16 / 8 |
| PatchCore | 22 / 5 | 147 / 90 | 21 / 5 |
| EfficientAD-S | 72 / 24 | 160 / 150 | 27 / 13 |
| Dinomaly | 83 / 43 | 165 / 153 | 29 / 20 |

The 256-block calibration permits different list lengths. At half contrast the number of raw and column-matched marks was 71 and 130 for INP-Former, 50 and 87 for PatchCore, 98 and 160 for EfficientAD-S, and 119 and 158 for Dinomaly. We replayed these cutoffs and verified the selected site indices before fixing the list length at 82 for every method and each condition.

**Corrected fixed-count test.** This analysis uses native score maps from the first global fit. For each of 170 placements, Matched subtracts the median of the six neighboring maps from the scan before transplantation. Cross (C-trans) reassigns these same medians by a cyclic shift of half the number of targets in each strip, rounded down, after sorting by column. Median lateral separation was 1,408 px. Reverse changes the sign of that shift. The same permutation applies at all contrasts. We count a hit within 8 px of a placement after 8-px suppression. Net is half minus sham. The final column divides the difference in net counts by 170 and reports percentage points with paired 95% intervals from 20,000 resamples of the 79 source blocks, keeping both placements of each source spot together.

**Fixed-reference cancellation.** Let $\bar{H}$ be the same pre-transplant reference map for two conditions with detector outputs $H_a$ and $H_b$. At every pixel, $(H_a-\bar{H})-(H_b-\bar{H})=H_a-H_b$. Subtraction can change peak locations and which peaks enter a fixed-length list while leaving this pointwise difference unchanged.

| Detector | Reference | Zero | Quarter | Half | Full | Sham | Net | Matched - row (pp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | Raw | 0 | 2 | 23 | 76 | 2 | 21 | +8.82 [3.57, 14.46] |
| INP-Former | C-trans | 0 | 3 | 29 | 78 | 2 | 27 | +5.29 [1.20, 9.41] |
| INP-Former | Reverse | 0 | 3 | 31 | 76 | 2 | 29 | +4.12 [0.00, 8.24] |
| INP-Former | Matched | 0 | 7 | 40 | 80 | 4 | 36 | +0.00 [0.00, 0.00] |
| PatchCore | Raw | 2 | 2 | 6 | 61 | 2 | 4 | +5.29 [1.76, 9.09] |
| PatchCore | C-trans | 3 | 3 | 12 | 73 | 4 | 8 | +2.94 [-0.57, 6.40] |
| PatchCore | Reverse | 4 | 4 | 13 | 72 | 5 | 8 | +2.94 [-1.19, 7.06] |
| PatchCore | Matched | 2 | 4 | 17 | 70 | 4 | 13 | +0.00 [0.00, 0.00] |
| EfficientAD-S | Raw | 0 | 0 | 18 | 80 | 2 | 16 | +8.24 [2.41, 14.37] |
| EfficientAD-S | C-trans | 0 | 0 | 27 | 79 | 4 | 23 | +4.12 [0.56, 8.43] |
| EfficientAD-S | Reverse | 0 | 0 | 25 | 80 | 4 | 21 | +5.29 [1.18, 9.77] |
| EfficientAD-S | Matched | 1 | 3 | 37 | 80 | 7 | 30 | +0.00 [0.00, 0.00] |
| Dinomaly | Raw | 1 | 4 | 29 | 78 | 6 | 23 | +6.47 [0.57, 12.65] |
| Dinomaly | C-trans | 1 | 6 | 40 | 79 | 8 | 32 | +1.18 [-2.84, 5.29] |
| Dinomaly | Reverse | 1 | 6 | 38 | 79 | 8 | 30 | +2.35 [-1.79, 6.71] |
| Dinomaly | Matched | 0 | 5 | 44 | 79 | 10 | 34 | +0.00 [0.00, 0.00] |

All four matched-minus-raw intervals excluded zero. Against C-trans only INP-Former and EfficientAD-S excluded zero, and only EfficientAD-S retained that result when we reversed the assignment.

### S3f. Predicted interior paths and review peaks (Table VII)

This exploratory test starts from the same 473 paths as S3d. The end points on bare metal determine a straight segment. We sampled that segment and its two parallels at offsets of 14 px on either side at one-pixel intervals in the mosaic, converting each point to registered block coordinates. We retained the longest common run of at least 12 positions with room for a disk of radius 6 px at all three positions. Twenty-one segments had no common support. One more lacked a matched comparison. The remaining 451 segments in 451 blocks from 20 strips covered 321 trajectories. The median usable length was 26 positions (range 23-41). These segments include part of the S3d sample.

The four learned detectors used the first fit. To compare signed darkness we negated the intensity, so that large scores indicate darker lines. The matched reference for each block used its six closest eligible repeats within six pitches. Training and validation blocks, path targets and their known second views were excluded from the reference pool. For the cross-column comparison (C-reader rule, Table III(b)) we rotated the same sets of six by half the number of targets in the strip, rounded down, in order of lateral position. Every reassigned set came from a different track.

Coordinates follow the crop center change, with old minus new center ($+2d$) added to each path. We compared bilinearly sampled means on the predicted line and the two parallels, giving half credit for ties in 902 comparisons. The last column keeps the original coordinates on the corrected crops. For INP-Former and Dinomaly this sensitivity interval includes zero.

| Score | Raw (%) | Cross (%) | Matched (%) | Matched - cross (pp) | Unshifted (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 21.29 | 52.33 | 57.76 | +5.43 [0.76, 10.13] | +4.66 [0.00, 9.32] |
| PatchCore | 11.42 | 57.54 | 62.64 | +5.10 [1.27, 8.88] | +5.10 [1.30, 8.91] |
| EfficientAD-S | 55.88 | 53.88 | 55.88 | +2.00 [-3.26, 7.23] | +2.11 [-3.33, 7.45] |
| Dinomaly | 27.94 | 62.08 | 66.08 | +3.99 [0.24, 7.92] | +3.55 [-0.11, 7.39] |
| Darkness | 22.62 | 68.29 | 79.38 | +11.09 [7.06, 15.11] | +11.64 [7.56, 15.74] |

**Replaying the path intervals.** Table VII and the peak analysis below used the original trajectory order. The public script expands an anonymous frequency table in sorted order. The paired estimates are identical, but the same random draws apply to different trajectories. For the win-rate contrast, the two sets of 95% interval endpoints differ by at most 0.14 pp and agree on which intervals include zero.

| Score | Original trajectory order (pp) | Public histogram order (pp) |
| --- | ---: | ---: |
| INP-Former | [0.76, 10.13] | [0.81, 10.25] |
| PatchCore | [1.27, 8.88] | [1.20, 8.90] |
| EfficientAD-S | [-3.26, 7.23] | [-3.25, 7.11] |
| Dinomaly | [0.24, 7.92] | [0.32, 7.78] |
| Darkness | [7.06, 15.11] | [7.10, 15.07] |

**Reference only.** The predicted line won on the median reference map in 13.6%, 6.5%, 53.8%, 8.0% and 21.8% of comparisons, respectively, in table order. At 109 marks, PatchCore reached zero paths with raw or matched maps and one with C-reader. Raw and matched darkness reached nine and ten.

**Peaks near each line.** Counts give central / first parallel / second parallel. Each line receives at most one hit if a selected peak falls within 6 px of a sampled point. Lists cover these 451 blocks only. For each segment we subtracted the mean of the two parallel indicators from the central indicator. The last column compares that difference for matched versus cross-column references in percentage points. Intervals here and in Table VII resample 321 complete trajectories in 10,000 draws (seed 20261213) in the original trajectory order.

| Score | Marks | Raw | Cross | Matched | Net change (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 54 | 2 / 0 / 1 | 2 / 1 / 1 | 4 / 2 / 2 | +0.22 [-0.36, 1.00] |
| INP-Former | 109 | 6 / 1 / 1 | 6 / 2 / 2 | 7 / 4 / 2 | +0.00 [-1.11, 1.28] |
| INP-Former | 219 | 10 / 3 / 1 | 10 / 3 / 3 | 13 / 6 / 2 | +0.44 [-1.11, 2.11] |
| PatchCore | 54 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | +0.00 [0.00, 0.00] |
| PatchCore | 109 | 0 / 0 / 0 | 1 / 0 / 0 | 0 / 0 / 0 | -0.22 [-0.68, 0.00] |
| PatchCore | 219 | 0 / 0 / 1 | 4 / 0 / 2 | 1 / 0 / 1 | -0.55 [-1.47, 0.22] |
| EfficientAD-S | 54 | 2 / 0 / 0 | 3 / 0 / 1 | 3 / 0 / 1 | +0.00 [0.00, 0.00] |
| EfficientAD-S | 109 | 3 / 0 / 1 | 4 / 1 / 5 | 7 / 2 / 3 | +0.78 [-0.23, 1.91] |
| EfficientAD-S | 219 | 6 / 0 / 3 | 10 / 3 / 7 | 9 / 3 / 4 | +0.11 [-0.79, 1.01] |
| Dinomaly | 54 | 2 / 1 / 0 | 2 / 1 / 0 | 2 / 1 / 0 | +0.00 [0.00, 0.00] |
| Dinomaly | 109 | 2 / 1 / 0 | 4 / 1 / 1 | 4 / 1 / 1 | +0.00 [0.00, 0.00] |
| Dinomaly | 219 | 4 / 1 / 1 | 8 / 5 / 1 | 10 / 4 / 1 | +0.55 [-0.34, 1.56] |
| Darkness | 54 | 5 / 0 / 0 | 3 / 0 / 0 | 5 / 1 / 1 | +0.22 [-0.88, 1.38] |
| Darkness | 109 | 9 / 0 / 0 | 7 / 1 / 1 | 10 / 2 / 1 | +0.55 [-0.78, 1.91] |
| Darkness | 219 | 21 / 0 / 0 | 19 / 3 / 1 | 23 / 3 / 3 | +0.67 [-1.47, 2.86] |

These are geometric comparisons conditional on the endpoint search. The local win fraction differs from the pooled AUROC in S3d, which compares line scores across segments in a second image. A peak on an ungraded path does not establish a defect.

<a id="s4-reading-protocol"></a>

## Section S4. Human Reading Protocol, Provenance, and Exploratory Ranking Analyses

### S4a. Candidate frames, screening provenance, and shared-reference overlap

Two initial reading campaigns supplied the site grades for Table V. A separate reading of marks from two PatchCore lists appears in S4g. In the initial campaigns the display withheld detector identities, scores and sampling strata. Touching candidates appeared as a context crop beside a magnified target crop (codes: 0 normal, 1 clear block-touching defect, 2 faint or ambiguous touching mark, 3 bare metal only). Wall candidates appeared as seven-crop odd-one-out panels shuffling the inspected crop among its six same-column repeats. A positive required both identifying the inspected crop and locating the defect on a wall.

**Historical sample and preliminary wall screening.** Five block scores (PatchCore, PaDiM, LF, INP-Former and a prototype pixel residual) stratified 10,000 blocks. We took 184 top-ranked blocks and sampled 40 intermediate and 60 lower-ranked blocks. For boundary reading, 16 configurations at 32 marks/MP yielded 1,166 centers after 8-px clustering on these 284 blocks. A stratified sample of 175 gave Touch-28 (28 clear, 55 clear or faint).

The historical wall screen pooled six score maxima per block (separate point and area branches for the prototype), earlier rule-based nominations and two random positions per block. After 8-px merging, GPT-6.2 and Claude Opus 5.5 independently inspected 1,795 shuffled, source-blinded sites. Opus compared 150 wall or junction candidates against the median of six same-strip repeats with the target side hidden. Opus identified the target side in 109 pairs and assigned code c in 94 of those pairs. These 94 candidates went to human review. Human review confirmed 85 sites on 79 blocks (Wall-85). Of the 85, one came only from the prototype, 68 had joint nominations and 16 came only from other sources (nine other detector, five rule-only, two random-only).

**Fresh sample (1,000 random blocks, 15.21 MP).** Drawn outside training, calibration, and prior reading, the 1,000 blocks were ranked by each block's best rank across seven detector scores (D, LF, P, INP, Di, D+INP, D+Di). Stratified reading covered all 24 blocks of the top stratum (weight 1.000), 40 of 147 in the middle stratum (weight 3.675), and 60 of 829 in the remaining stratum (weight 13.817), totaling 124 read blocks. All 345 touching centers pooled from 16 nomination configurations on these 124 blocks were read, yielding Fresh-31 (31 clear, 92 clear or faint). For Fresh-28 walls, four initial methods nominated 207 centers and expansion to 18 methods added 166 centers (373 total after 8-px merging). Two seeded 30-item blinded draws (enriched by preliminary odd-one-out screening) confirmed 20 and 8 wall sites (28 total).

**Boundary nomination configurations for the fresh sample.** The boundary frame for Table V(a) used the six individual scores D, LF, INP, P, E and Di, the six sums INP+E, P+Di, E+Di, D+INP, D+Di and D+INP+LF, and four paired lists (INP+E with P+Di, D with LF, D+INP with LF, D+Di with LF). S4e applies eligibility to these 16 configurations before ranking.

The initial Fresh-28 wall proposals used D, INP, D+INP and INP+E. The expanded 18 comprised D, INP, P, E, Di and LF, all ten two-score sums among D, INP, P, E and Di, and the sums D+INP+E and INP+E+Di. Joint means at least one nominator containing D and one without D. D-only and Non-D-only indicate proposals from just one of those families. The counts describe nomination provenance for the same 28 positives under three definitions.

| Attribution rule | Joint | D-only | Non-D-only |
|---|---:|---:|---:|
| Exact originating coordinates | 7 | 13 | 8 |
| Same-stage 8-px neighborhood | 17 | 7 | 4 |
| Expanded 18-method 8-px neighborhood | 20 | 6 | 2 |

**Reference overlap.** For 27 of the 28 Fresh-28 positives, the seven-crop reading panel included all six physical references later used in matched scoring. One panel shared five. The visual comparison and matched scores thus use much of the same reference information.

**Vision-language model screening.** Screening guided the sampling of wall candidates for human review. Human readers assigned the grades. Dates refer to assignment or launch in Korea. Screener B received the historical pair task in the same session as the single-crop task. The model calls used the client defaults for sampling. The numerical settings were not logged. The seeds for drawing candidates and shuffling panels refer to our sampling code. The code supplement's README includes the original Korean grading instructions where available.

| Campaign | Date (KST) | Model ID | Reasoning effort | Sampling params (temp/top-p/seed) |
|---|---|---|---|---|
| Historical single-crop A | 2026-11-27 | GPT-6.2 (gpt-6.2-astra) | high | Not explicitly recorded |
| Historical single-crop B / Historical pair B | 2026-11-27 | Claude Opus 5.5 (anthropic/claude-opus-5-5) | high | Not explicitly recorded |
| Fresh initial 207 A | 2026-11-28 | GPT-6.2 (gpt-6.2-astra) | xhigh | Not explicitly recorded |
| Fresh initial 207 B | 2026-11-28 | Claude Opus 5.5 (anthropic/claude-opus-5-5) | medium | Not explicitly recorded |
| Fresh additional 166 A | 2026-11-28 | GPT-6.2 (gpt-6.2-astra) | xhigh | Not explicitly recorded |
| Fresh additional 166 B | 2026-11-28 | Claude Opus 5.5 (anthropic/claude-opus-5-5) | medium | Not explicitly recorded |

**Historical single-crop A and B.** Both prompts were issued in Korean. They shared the following rating rubric, translated into English.

Read each crop independently, without consulting other readers or looking up its source. The original 41 x 41 px crop is enlarged fivefold. Judge only the center indicated by the four yellow edge ticks (about 8 original pixels or 40 display pixels on either side). Black hexagons are cells, bright lines between cells are walls, broad light gray areas are bare metal and the long black bar runs below the block. Treat the faint horizontal line through the center of a cell floor, thin vertical sensor stripes running through the whole crop and the normal shapes of cells, walls and bars as normal.

Rate the visibility of the central mark as 0 (absent), 1 (faint but present) or 2 (clear). For a mark, append s (scratch or line), p (dark pit), w (bright spot or bright stain), b (protrusion, lump or chip on the block edge or bar) or c (blocked cell, broken wall or abnormal cell shape). Append + after the type if the central mark touches a cell, wall or bar. Omit + for bare metal alone. Examples are 0, 1s and 2b+.

**Historical pair B.** The follow-up prompt was also issued in Korean. Its rating rubric is translated below.

Each pair shows the same position on the left and right. One side is the target and the other is a reference made from neighboring repeats on the same roll. The side assignment is random. Do not open the key. Is there a real difference in the shape or brightness of a cell, wall, edge or bar? Record 0 (no difference), 1 (faint difference) or 2 (clear difference). For a difference, append the side that looks abnormal (L or R), then c (cell or wall shape), s (line), p (dark spot), w (bright spot) or b (edge protrusion or chip). Examples are 0, 1Lc and 2Rs. Ignore the slight smoothness and lower noise of the median reference and thin vertical sensor stripes.

**Fresh panels and screener A.** The initial and additional tasks contained 475 and 414 rows, including controls. Of these, 207 and 166 were eligible wall candidates. Each row showed the target and six physical repeats in random order, with a 41 x 41 px view and a 23 x 23 px central enlargement. The Korean assignment asked which crop, if any, differed from the other six and what type of mark it showed. The second assignment reused the seven-crop task. Both assignments described how the panels were constructed and which detectors supplied candidates. The target column was hidden, but the study design was available to screener A. The records contain no separate grading prompt for A.

**Fresh initial 207 (Opus B).** The English prompt follows verbatim, with local filesystem paths redacted and ASCII punctuation normalized.

You are a blind image reader for a roll-surface inspection study. Folder: `[local session directory]`. Read ONLY the sheet images in `B/` (p000.png ... p059.png) and their enlarged centre crops in `B_zoom/` (same file names). Do NOT open any .json file, `reading_A.txt`, `A/`, `A_zoom/`, or any other file in the project.

Each sheet has up to 8 rows. Each row shows 7 patches (columns 1-7) of the same location on seven repeats of the same engraved cell pattern (dark cells, bright walls, bright flat metal). At most one patch may differ from the other six. For each row, look only within about 8 pixels of the patch centre (the zoom images show the centre 23x23). If exactly one patch shows a local defect at the centre that the other six do not have, answer its column number followed by a kind letter: `w` if it is a small dark/bright spot or notch on a cell wall or wall junction, `o` for any other local difference (lump, scratch, pit on metal, etc.). If no patch differs at the centre, or you cannot tell, answer `0`. Do not guess.

Write the answers to `[local session directory]/reading_B.txt`, one line per sheet in sheet order: the first number is the global row index of the sheet's first row (sheet p000 starts at 1, p001 at 9, p002 at 17, i.e. 8xk+1), followed by exactly 8 space-separated answers (use `0` for rows that do not exist on the last sheet). Example line: `1 0 7w 0 0 0 0 4w 0`. Write the file once at the end (you may keep a scratch file `reading_B.partial.txt` while working). Read every row carefully; take your time. When finished, reply with one short line giving the path and the number of rows with a non-zero answer.

**Fresh additional 166 (Opus B).** The English batch template follows verbatim. The runner substituted the first and last row numbers for each batch.

You are an independent visual rater on repetitive, engraved industrial micrographs. The attached pages alternate full views and center zooms of the SAME rows. Inspect every row {first} to {last}. Each row is seven real repeats in shuffled order; you do not know which is the target. Judge only within 8 original pixels of the edge ticks indicating the center (24 display px in the full view, about 43 in its zoom). Is ONE of the seven visually different from the other six by a localized mark? Give its COLUMN 1 through 7 plus w for a localized dark spot or dark notch on an otherwise bright cell wall, or o for another localized scratch, pit, blob or shape anomaly. Regular cell centers, global shifts, normal width and brightness drift, uniform blur or shared marks are normal. If no unambiguous odd member, answer 0. Do not guess or force a choice. Do not use any tools, files, keys, existing ratings or other agents. Rely on the visible micrographs only. Return exactly one line per row in increasing order: ID CODE, e.g. 23 0 or 24 2w. No discussion.

**How the 60 wall candidates were sampled.** After restoring the hidden order, a screen counted as positive only if it selected the inspected crop and returned w. The initial B instructions permitted a dark or bright wall spot. For the additional candidates, B was asked to look for a dark spot or notch. A human wall call required a dark local mark. The strata were both screens positive, A alone positive and all remaining cases (including B alone). This asymmetric selection rule affects the composition of the wall sample. The boundary sample used every nomination on the 124 blocks.

Within each pool we drew up to ten candidates per stratum without replacement and filled spare slots from the remaining candidates (seed 65803). The reader saw the shuffled panels in a new order (seed 65804), with the screening results hidden. The last column gives the expected number selected under a simple random draw of 30 from that pool.

| Pool | Screen | Eligible | Read | Human positives | Expected reads |
| --- | ---: | ---: | ---: | ---: | ---: |
| Initial | Both | 17 | 10 | 8 | 2.46 |
| Initial | A only | 34 | 10 | 10 | 4.93 |
| Initial | Remaining | 156 | 10 | 2 | 22.61 |
| Additional | Both | 1 | 1 | 1 | 0.18 |
| Additional | A only | 7 | 7 | 7 | 1.27 |
| Additional | Remaining | 158 | 22 | 0 | 28.55 |

**Sensitivity to screening after correction.** We held the 124 blocks fixed and assigned each mark in score order to the nearest unclaimed center within 8 px among all 373 nominations before consulting grades. We then weighted each graded positive by the number eligible divided by the number read in its pool and stratum. The table compares direct matching to the 28 positives (equal weights) with matching to all screened positions before consulting the grades (sampling weights). Entries give mean recovery across 121-486 marks and three fits (%).

| Detector | Raw | C-reader | Matched |
| --- | ---: | ---: | ---: |
| INP-Former | 26.9 / 25.5 | 33.0 / 39.2 | 48.9 / 60.2 |
| PatchCore | 20.8 / 12.6 | 23.6 / 19.0 | 40.9 / 28.8 |
| EfficientAD-S | 55.8 / 59.6 | 61.7 / 64.3 | 67.7 / 68.1 |
| Dinomaly | 58.3 / 59.8 | 70.6 / 80.2 | 75.4 / 70.9 |

Two confirmed spots among the 156 remaining initial candidates each carry weight 15.6. Together they account for 35.9% of the weighted positive count. Matching columns still ranked the graded spots ahead of raw scores on average for all four detectors. For Dinomaly the comparison against other columns reversed. These ratios address the second draw within the 124 sampled blocks. They cannot estimate the prevalence of wall damage on the roll.

**Boundary sampling weights.** The top, middle and lower strata contributed 18, 11 and two clear sites (total inverse weight 86.06); the two lower-stratum clear sites carry 32.1% of that weight. The corresponding clear-or-faint counts are 37, 35 and 20 (total weight 441.96). The wall weights above address a different sampling step.

**Archival pre-correction holdout results.** On the 284 first-sample blocks, inverse site-inclusion weighting estimates boundary recovery over the 1,166 nominated centers at the 32 marks/MP cut. Each of three folds held out seven strips. The remaining strips supplied 716, 670 and 662 calibration blocks, respectively. Wall-113 combines strip-held-out Wall-85 with Fresh-28 scored using full-roll cuts.

| Method | Clear (%) | Clear or faint (%) | Wall-113 /113 |
|---|---:|---:|---:|
| D | 45.55 | 28.87 | 83 |
| LF | 68.39 | 57.95 | 60 |
| INP | 41.75 | 42.37 | 77 |
| P | 57.01 | 46.23 | 39 |
| E | 49.34 | 40.67 | 85 |
| Di | 75.90 | 59.95 | 92 |

### S4b. Inter-rater agreement and deliberate 100-item selection

Both readers were research-team members blinded to detector, score and sampling stratum. The second reader independently graded 50 boundary and 50 wall items. The design drew without replacement within tasks (seed 20261204), shuffled the items and randomized the wall-panel crop order again. It used no filter on measured disagreement.

The boundary draw included eight controls, eight source-targeted candidates, 14 further candidates nominated by at least four methods and 20 remaining candidates sampled at random. For each targeted source in turn (E, Di, P+Di, LF, the D+INP and LF pair, D, INP, P), we sampled one unused candidate with the fewest nominators for that source. Across the full draw, 21 items had at least four nominators. The wall draw included eight controls, ten completion candidates, ten historical negatives and 22 historical positives.

No cross-read boundary item received code 3. R1 called 16% of boundary items clear and 60% of wall items positive, so we report agreement by task before pooling. Hidden duplicates gave intra-rater $\kappa$ = 0.863 for four boundary classes and 0.889 for clear contact (30 items), and $\kappa$ = 1.000 for walls (ten items).

| Cross-read task (R1 vs R2) | Confusion cell counts | Agreement | Cohen's $\kappa$ |
| --- | --- | ---: | ---: |
| Boundary 4-class (n = 50) | R1 rows and R2 columns (0/1/2) [31, 0, 1], [1, 6, 1], [1, 3, 6] | 86.0% | 0.729 |
| Boundary clear vs not (n = 50) | TN = 39, FP(R2) = 3, FN(R2) = 2, TP = 6 | 90.0% | 0.646 |
| Wall positive vs not (n = 50) | TN = 18, FP(R2) = 2, FN(R2) = 6, TP = 24 | 84.0% | 0.677 |
| Combined binary (n = 100, mixed prevalence) | TN = 57, FP(R2) = 5, FN(R2) = 8, TP = 30 | 87.0% | 0.720 |

### S4c. Reference subtraction on reader-graded sites across 1,000 blocks (Table V(b))

We ranked all 1,000 targets for each model, fit and reference. Only the 124 blocks selected for reading contribute graded sites. A peak can claim only the nearest unclaimed site within 8 px in its block. We match separately to the 31 clear boundary sites and the 28 confirmed wall spots. Broad denotes the 92 clear or faint boundary sites.

We removed all 1,000 targets, training and validation blocks and known repeat captures of these blocks from the reference pool. We then chose six eligible repeats along each track in order of distance, preferring the forward position in a tie. Exclusion changed 60 of the 1,000 reference sets. Cross (C-reader) shifts entire reference sets by half the number of targets in a strip, rounded down, after sorting by column. Median lateral separation was 1,817 px. Global subtracts the pointwise median of the 760 calibration maps used in A1. None of these 760 blocks was a target.

We refit the detectors in the following order. Seeds for INP-Former, PatchCore, EfficientAD-S and Dinomaly were (631, 11, 647, 647), (632, 12, 648, 648) and (633, 13, 649, 649). The PatchCore seed controls memory selection. All updated comparisons use L40S. The original additional EfficientAD-S fits used RTX 5060. The two additional corrected runs each scored 7,662 unique inputs for 7,687 slots. Section S5a details the Dinomaly FP32 retries.

**Coordinates.** The registration center changed from the initial center plus $d$ to the initial center minus $d$, where $d\approx-\delta$ is the gain-normalized gradient coefficient vector (S1b). Adding the old minus new center ($+2d$) to each existing grade location preserves the physical point. We applied the same convention to the 451 paths (S3f). Without this adjustment, the maximum absolute change over arm means was 0.052 pp in panel AP and 0.371 pp in mean recovery. None of the 243-mark counts changed for the clear or wall sets in any of the 12 fits.

**Sites reached by 243 marks.** Each entry gives fit 1 / fit 2 / fit 3. Figure 6 uses PatchCore fit 1. The first two cases are the lower median matched ranks among sites missed by both raw and cross-column lists but recovered with matched subtraction. The last uses the lower median among boundary sites missed by all three rules at 243 marks, counting sites beyond 486 as tied last.

| Detector | Set | Raw | Global | Cross | Matched |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | Clear | 9 / 10 / 12 | 10 / 12 / 12 | 10 / 12 / 12 | 15 / 14 / 14 |
| INP-Former | Wall | 9 / 6 / 7 | 9 / 9 / 8 | 10 / 9 / 8 | 13 / 11 / 12 |
| INP-Former | Broad | 20 / 21 / 24 | 21 / 28 / 25 | 21 / 27 / 25 | 31 / 32 / 31 |
| PatchCore | Clear | 13 / 14 / 14 | 17 / 18 / 19 | 16 / 15 / 16 | 22 / 21 / 21 |
| PatchCore | Wall | 6 / 5 / 5 | 6 / 5 / 7 | 6 / 6 / 7 | 11 / 11 / 11 |
| PatchCore | Broad | 30 / 28 / 28 | 35 / 34 / 35 | 35 / 32 / 31 | 47 / 45 / 43 |
| EfficientAD-S | Clear | 11 / 11 / 11 | 12 / 12 / 13 | 12 / 11 / 13 | 15 / 15 / 15 |
| EfficientAD-S | Wall | 16 / 16 / 16 | 17 / 17 / 18 | 16 / 16 / 18 | 18 / 18 / 18 |
| EfficientAD-S | Broad | 30 / 30 / 29 | 34 / 33 / 37 | 33 / 31 / 34 | 36 / 36 / 36 |
| Dinomaly | Clear | 21 / 22 / 20 | 22 / 22 / 21 | 22 / 22 / 22 | 22 / 23 / 22 |
| Dinomaly | Wall | 15 / 17 / 16 | 18 / 19 / 20 | 18 / 18 / 18 | 19 / 20 / 19 |
| Dinomaly | Broad | 53 / 54 / 52 | 54 / 55 / 53 | 55 / 56 / 56 | 55 / 57 / 56 |

**Mean recovery across 121-486 marks.** Entries give arm means (%) and matched gains (pp) with pointwise 95% intervals. We averaged over fits within site and resampled whole blocks 20,000 times, preserving the pairing (25 boundary, 26 wall or 63 broad blocks). Intervals condition on the fitted models, observed sites and lists.

**Reproducing the intervals.** For each block we count graded sites and sum the difference in hits over all three fits and 366 list lengths. The public histogram gives the frequency of each pair of counts. We expand these pairs in lexicographic order and resample blocks with replacement (NumPy PCG64, seed 20261212 per contrast). In each draw we divide the net count by the number of sampled sites times 1,098, multiply by 100 and take the 2.5th and 97.5th percentiles across draws.

| Detector | Set | Mean recovery, raw / global / cross / matched | vs. raw | vs. global | vs. cross |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | Clear | 34.1 / 38.4 / 38.7 / 47.3 | +13.2 [5.0, 22.4] | +8.9 [2.6, 16.3] | +8.6 [2.6, 15.6] |
| INP-Former | Wall | 26.9 / 33.5 / 33.0 / 48.9 | +22.0 [13.1, 31.8] | +15.4 [7.8, 24.0] | +15.9 [7.9, 24.9] |
| INP-Former | Broad | 26.3 / 28.2 / 28.1 / 35.4 | +9.2 [3.0, 15.2] | +7.3 [3.2, 11.5] | +7.4 [3.5, 11.4] |
| PatchCore | Clear | 45.3 / 57.2 / 50.7 / 72.7 | +27.4 [15.5, 40.2] | +15.5 [6.5, 26.2] | +22.1 [10.7, 35.4] |
| PatchCore | Wall | 20.8 / 25.6 / 23.6 / 40.9 | +20.2 [8.6, 32.7] | +15.3 [5.3, 26.4] | +17.3 [5.9, 29.8] |
| PatchCore | Broad | 34.8 / 41.0 / 37.8 / 55.4 | +20.6 [13.3, 28.6] | +14.4 [7.2, 22.0] | +17.6 [9.9, 26.0] |
| EfficientAD-S | Clear | 36.2 / 43.8 / 43.3 / 47.0 | +10.7 [2.7, 18.9] | +3.1 [1.1, 5.2] | +3.7 [1.3, 6.2] |
| EfficientAD-S | Wall | 55.8 / 62.0 / 61.7 / 67.7 | +11.9 [4.5, 21.9] | +5.6 [2.6, 9.3] | +6.0 [2.7, 9.9] |
| EfficientAD-S | Broad | 33.2 / 40.3 / 38.6 / 39.8 | +6.5 [2.4, 10.9] | -0.6 [-6.5, 3.1] | +1.2 [-2.6, 4.5] |
| Dinomaly | Clear | 71.3 / 70.8 / 71.0 / 76.2 | +4.9 [0.8, 9.5] | +5.4 [1.9, 10.1] | +5.2 [1.2, 11.1] |
| Dinomaly | Wall | 58.3 / 71.4 / 70.6 / 75.4 | +17.0 [8.3, 26.2] | +3.9 [-3.4, 10.8] | +4.7 [-3.5, 12.4] |
| Dinomaly | Broad | 59.9 / 62.2 / 61.6 / 63.6 | +3.7 [-2.5, 9.4] | +1.4 [-2.6, 4.9] | +2.0 [-2.2, 5.9] |

**Coordinate sensitivity.** Cross / matched means over 121 to 486 marks. S4a gives inverse-weighted wall results. Dinomaly reversed from 70.6% / 75.4% to 80.2% / 70.9% after weighting.

| Detector | Clear, shifted | Clear, unshifted | Wall, shifted | Wall, unshifted |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 38.70 / 47.32 | 38.70 / 47.32 | 32.98 / 48.89 | 32.98 / 48.52 |
| PatchCore | 50.66 / 72.72 | 50.66 / 72.72 | 23.60 / 40.93 | 23.60 / 40.93 |
| EfficientAD-S | 43.25 / 46.96 | 43.25 / 46.96 | 61.66 / 67.68 | 61.66 / 67.68 |
| Dinomaly | 71.05 / 76.24 | 71.05 / 76.24 | 70.63 / 75.36 | 70.63 / 75.36 |

### S4d. Longer training and suppression of nearby peaks

**Longer training.** We rescored the 1,000 targets and their references with the longer schedules in S5a. The table compares fit 1 and the extended fit at 243 marks and over list lengths 121 to 486. The four entries are raw / global / C-reader / matched.

| Detector | Set | Schedule | Counts at 243 | Mean recovery (%) |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | Clear | Fit 1 | 9 / 10 / 10 / 15 | 30.3 / 36.0 / 35.8 / 47.5 |
| INP-Former | Clear | Longer | 15 / 16 / 16 / 16 | 46.4 / 49.3 / 49.1 / 54.1 |
| INP-Former | Wall | Fit 1 | 9 / 9 / 10 / 13 | 29.6 / 36.1 / 35.4 / 53.6 |
| INP-Former | Wall | Longer | 12 / 14 / 13 / 17 | 44.6 / 50.4 / 49.0 / 61.6 |
| EfficientAD-S | Clear | Fit 1 | 11 / 12 / 12 / 15 | 36.6 / 44.5 / 44.1 / 47.4 |
| EfficientAD-S | Clear | Longer | 15 / 15 / 15 / 17 | 50.1 / 53.8 / 54.0 / 58.0 |
| EfficientAD-S | Wall | Fit 1 | 16 / 17 / 16 / 18 | 55.4 / 61.7 / 61.1 / 67.9 |
| EfficientAD-S | Wall | Longer | 17 / 17 / 17 / 19 | 61.5 / 64.5 / 62.7 / 69.7 |
| Dinomaly | Clear | Fit 1 | 21 / 22 / 22 / 22 | 69.9 / 70.6 / 71.2 / 75.9 |
| Dinomaly | Clear | Longer | 21 / 22 / 22 / 23 | 72.1 / 72.0 / 71.8 / 76.9 |
| Dinomaly | Wall | Fit 1 | 15 / 18 / 18 / 19 | 57.8 / 71.2 / 70.8 / 75.2 |
| Dinomaly | Wall | Longer | 16 / 20 / 19 / 20 | 60.0 / 72.9 / 72.7 / 76.2 |

EfficientAD-S rose from 11 to 15 raw and 15 to 17 matched boundary contacts. INP-Former reached 16 with both C-reader and matched subtraction after extension. Raw Dinomaly remained at 21.

**Removing the 8-px suppression rule.** We kept the 9 $\times$ 9 peak window and the 8-px distance for matching reader sites fixed. At r = 0 we merged only exact duplicate marks, while at r = 8 we also skipped neighbors within 8 px. These rows average the three refits of Table V.

| Detector | Set | r (px) | Raw | Global | Cross | Matched |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | Clear | 8 | 10.33 | 11.33 | 11.33 | 14.33 |
| INP-Former | Clear | 0 | 10.33 | 11.33 | 11.33 | 14.33 |
| INP-Former | Wall | 8 | 7.33 | 8.67 | 9.00 | 12.00 |
| INP-Former | Wall | 0 | 7.00 | 8.67 | 8.67 | 11.67 |
| PatchCore | Clear | 8 | 13.67 | 18.00 | 15.67 | 21.33 |
| PatchCore | Clear | 0 | 13.00 | 18.00 | 15.33 | 21.33 |
| PatchCore | Wall | 8 | 5.33 | 6.00 | 6.33 | 11.00 |
| PatchCore | Wall | 0 | 5.00 | 6.00 | 5.67 | 10.67 |
| EfficientAD-S | Clear | 8 | 11.00 | 12.33 | 12.00 | 15.00 |
| EfficientAD-S | Clear | 0 | 11.00 | 12.33 | 12.00 | 15.00 |
| EfficientAD-S | Wall | 8 | 16.00 | 17.33 | 16.67 | 18.00 |
| EfficientAD-S | Wall | 0 | 16.00 | 17.33 | 16.67 | 18.00 |
| Dinomaly | Clear | 8 | 21.00 | 21.67 | 22.00 | 22.33 |
| Dinomaly | Clear | 0 | 20.67 | 21.67 | 22.00 | 22.33 |
| Dinomaly | Wall | 8 | 16.00 | 19.00 | 18.00 | 19.33 |
| Dinomaly | Wall | 0 | 16.00 | 19.00 | 18.00 | 19.33 |

With either rule, matched counts exceeded raw counts for both sets in each fit. All comparisons here refer to graded sites only.

### S4e. Reordering a fixed set of human-graded boundary candidates (Table V(a))

This exploratory comparison keeps the reviewed locations fixed. All 345 boundary candidates on the 124 sampled blocks received a human grade. The 345 sites occurred on 103 blocks. Of these sites, 31 showed clear contact, 61 faint or ambiguous contact, eight a mark confined to bare metal and 245 no local mark. Only clear contact counts as positive in the main comparison. We excluded the wall panel because only a sample of the wall candidates received grades.

**Nominations.** To evaluate a detector we required at least one nomination from a method containing neither that detector nor D or LF. For example, an INP-Former nomination sufficed to include a site in the PatchCore comparison. A nomination by PatchCore alone did not. Multiple methods could nominate the same site. The original sample of blocks and the locations of the merged centers still reflect the full set of methods. Each row compares scores on its own fixed panel. Cross-row differences do not compare detectors on a common sample.

**Scoring.** For each fit, we took the highest score within 8 px of each graded center under each of the four reference choices. We ranked the candidates in descending order. We gave each candidate its block's inverse sampling weight (1, 147/40 or 829/60). At each distinct score threshold we multiplied weighted precision by the increment in weighted recall and summed these products for non-interpolated average precision (AP). Equal scores enter together. We averaged AP across three fits. The weighted proportion of clear sites and all AP values are percentages.

| Detector | Clear / total | Weighted (%) | Raw | Global | C-reader | Matched | Matched - cross (pp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 28 / 185 | 7.12 | 17.72 | 19.91 | 20.47 | 27.78 | +7.31 [3.10, 11.78] |
| PatchCore | 25 / 215 | 4.72 | 25.61 | 29.08 | 25.96 | 47.16 | +21.21 [8.68, 34.28] |
| EfficientAD-S | 28 / 194 | 6.84 | 15.99 | 17.36 | 18.35 | 22.17 | +3.82 [1.42, 7.64] |
| Dinomaly | 26 / 208 | 4.68 | 21.09 | 24.75 | 23.66 | 32.74 | +9.08 [2.67, 17.36] |

We resampled 24, 40 and 60 blocks with replacement within the three strata, retaining all candidates and fits of each drawn block. The first stratum was a census (24/24). Resampling its observed blocks is an empirical conditional bootstrap, not an estimate of sampling error from selecting those 24 blocks. We used 10,000 paired draws (seed 20261213). The pointwise percentile intervals describe variation within this sample, conditional on the candidate frame and fitted models.

| Detector | Matched - raw | Matched - global | AP without coordinate shift, raw / global / cross / matched |
| --- | ---: | ---: | ---: |
| INP-Former | +10.07 [3.07, 19.08] | +7.88 [3.36, 12.81] | 17.70 / 19.86 / 20.45 / 27.83 |
| PatchCore | +21.55 [8.42, 34.84] | +18.09 [5.99, 30.40] | 25.60 / 29.03 / 25.91 / 47.12 |
| EfficientAD-S | +6.18 [1.74, 14.25] | +4.81 [0.95, 11.80] | 16.03 / 17.36 / 18.35 / 22.18 |
| Dinomaly | +11.66 [3.87, 21.39] | +7.99 [2.90, 15.61] | 21.10 / 24.76 / 23.65 / 32.74 |

**Per fit.** The same four rules apply in each row. Top R counts use the number of positive sites on each panel as the list length. Ties at the cutoff receive fractional credit. Neither tied candidate was positive at any of the four tied cutoffs.

| Detector | Fit | Weighted AP (%) | Clear in top R |
| --- | ---: | ---: | ---: |
| INP-Former | 1 | 13.44 / 15.84 / 18.70 / 28.69 | 8.0 / 10.0 / 10.0 / 12.0 |
| INP-Former | 2 | 15.95 / 19.71 / 17.94 / 25.41 | 10.0 / 11.0 / 11.0 / 12.0 |
| INP-Former | 3 | 23.76 / 24.17 / 24.78 / 29.25 | 12.0 / 12.0 / 12.0 / 12.0 |
| PatchCore | 1 | 21.35 / 24.42 / 24.48 / 41.01 | 8.0 / 9.0 / 7.0 / 13.0 |
| PatchCore | 2 | 25.80 / 29.32 / 24.04 / 48.34 | 9.0 / 10.0 / 8.0 / 13.0 |
| PatchCore | 3 | 29.68 / 33.50 / 29.34 / 52.15 | 10.0 / 10.0 / 8.0 / 14.0 |
| EfficientAD-S | 1 | 15.27 / 17.15 / 18.11 / 22.94 | 7.0 / 7.0 / 7.0 / 8.0 |
| EfficientAD-S | 2 | 16.57 / 17.48 / 18.10 / 21.52 | 7.0 / 9.0 / 7.0 / 9.0 |
| EfficientAD-S | 3 | 16.12 / 17.43 / 18.84 / 22.04 | 7.0 / 8.0 / 7.0 / 8.0 |
| Dinomaly | 1 | 20.84 / 23.96 / 23.45 / 31.79 | 9.0 / 7.0 / 8.0 / 11.0 |
| Dinomaly | 2 | 20.95 / 24.50 / 23.25 / 31.94 | 9.0 / 8.0 / 8.0 / 11.0 |
| Dinomaly | 3 | 21.47 / 25.81 / 24.28 / 34.51 | 10.0 / 8.0 / 9.0 / 12.0 |

**Sensitivity.** Each pair reports weighted AP for cross-column / matched subtraction. The first two columns change the scoring radius. Broad includes faint contact. No metal omits bare-metal-only sites. The final column uses the same 345 candidates for all four detectors, with no restriction on the nominating method.

| Detector | 4 px | 12 px | Broad | No metal | All 345 |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 22.2 / 29.3 | 19.9 / 27.2 | 46.5 / 55.0 | 20.5 / 27.9 | 15.1 / 22.3 |
| PatchCore | 28.7 / 47.3 | 25.0 / 47.1 | 50.3 / 72.8 | 26.0 / 47.2 | 23.9 / 39.9 |
| EfficientAD-S | 19.0 / 22.8 | 17.9 / 21.1 | 50.4 / 59.4 | 18.4 / 22.2 | 13.5 / 16.5 |
| Dinomaly | 26.8 / 34.5 | 23.2 / 31.7 | 60.6 / 64.5 | 23.7 / 32.8 | 19.3 / 26.1 |

**Agreement among nominating methods.** An alternative is to rank by the number of methods that nominated a site. Eligible counts include only the methods allowed to qualify the candidate for this detector. All counts include all 16 methods, including those using the evaluated detector or a column reference. We count each method once per center.

| Detector | Eligible vote AP | All-method vote AP | Matched AP |
| --- | ---: | ---: | ---: |
| INP-Former | 16.75 | 28.52 | 27.78 |
| PatchCore | 26.32 | 28.77 | 47.16 |
| EfficientAD-S | 15.08 | 28.39 | 22.17 |
| Dinomaly | 11.47 | 32.83 | 32.74 |

The full vote ranked clear sites ahead of the matched EfficientAD-S scores. This comparison concerns the review order within the graded candidate panels. It gives no grade to newly selected locations outside them.

**Changes within the first R positions.** Entries show fits 1 / 2 / 3. We compared raw and matched lists on the same graded panel at its own R. The number leaving equals the number entering. The normal category excludes faint contact and marks confined to bare metal. When two normal candidates tied at the cutoff, neither appeared in the matched list, so the category totals were unchanged.

| Detector | Slots replaced | Clear out | Clear in | Normal out | Normal in |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 7 / 9 / 8 | 0 / 0 / 0 | 4 / 2 / 0 | 7 / 8 / 6 | 3 / 3 / 4 |
| PatchCore | 9 / 8 / 9 | 0 / 0 / 0 | 5 / 4 / 4 | 8 / 7 / 9 | 1 / 1 / 1 |
| EfficientAD-S | 3 / 3 / 2 | 1 / 0 / 0 | 2 / 2 / 1 | 2 / 3 / 1 | 1 / 0 / 1 |
| Dinomaly | 6 / 4 / 5 | 0 / 0 / 0 | 2 / 2 / 2 | 5 / 3 / 4 | 2 / 1 / 2 |

**First-fit cross-column control sensitivity (C-reader vs adapted A2 group shift).** We recomputed weighted AP on the same graded panels with different assignments of the cross-column banks. C-reader shifts banks among individual targets in column order. Shifting by half the column groups within each strip, as in the primary test, left 280 of 1,000 targets without a corresponding slot because the 557 groups differed in size. We ordered targets by row within each group and wrapped the ordinal modulo the destination group size. This preserves the group shift but can reuse banks.

| Detector | C-reader AP | Group-shift AP | Permutation AP | Matched AP | Counts at 243 in order |
| --- | ---: | ---: | ---: | ---: | ---: |
| INP-Former | 18.70 | 20.67 | 21.07 | 28.69 | 10 / 11 / 11 / 15 |
| PatchCore | 24.48 | 24.77 | 26.05 | 41.01 | 16 / 14 / 16 / 22 |
| EfficientAD-S | 18.11 | 17.28 | 17.28 | 22.94 | 12 / 12 / 12 / 15 |
| Dinomaly | 23.45 | 23.01 | 22.89 | 31.79 | 22 / 22 / 22 / 22 |

A separate bank-preserving permutation used each bank once, maximizing exact slot matches before minimizing column and slot errors. For all four detectors, matched AP exceeded the AP under both ordinal wrapping and the bank-preserving permutation. This check covers fit 1 only.

### S4f. Common panel, second-reader substitution and links to earlier grades

**Common panel.** The four eligibility sets in S4e shared 93 boundary candidates on 57 blocks, including 23 clear contacts. This fixes locations and grades across detectors but favors sites nominated by multiple methods. We retained the S4e radius (8 px), three fits, inverse block weights and 10,000 paired draws within strata. All 124 sampled blocks remained eligible for resampling.

| Detector | Cross AP | Matched AP | Matched - cross (pp) |
| --- | ---: | ---: | ---: |
| INP-Former | 31.43 | 38.63 | +7.21 [2.18, 11.73] |
| PatchCore | 30.82 | 47.86 | +17.04 [6.51, 29.37] |
| EfficientAD-S | 25.61 | 29.50 | +3.89 [0.91, 9.17] |
| Dinomaly | 27.99 | 36.84 | +8.85 [1.72, 17.89] |

**Reader substitution.** Both readers graded 24 of 345 boundary candidates. Using the second reader's grades for those 24 changed three calls and raised the clear count from 31 to 34. The table gives the gain in weighted AP over C-reader on each fixed panel in Table V(a).

| Detector | Panel | Read by both | Original gain (pp) | With substituted grades (pp) |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 185 | 15 | +7.31 [3.10, 11.78] | +7.54 [3.36, 12.01] |
| PatchCore | 215 | 13 | +21.21 [8.68, 34.28] | +24.48 [11.45, 37.52] |
| EfficientAD-S | 194 | 13 | +3.82 [1.42, 7.64] | +4.10 [1.69, 7.85] |
| Dinomaly | 208 | 13 | +9.08 [2.67, 17.36] | +9.10 [3.21, 16.95] |

**Pre-correction sample for Table VI.** For the first PatchCore fit (243 marks per list), 27 entering and 23 leaving marks had a graded center within 8 px on the same block. We used the nearest center for each. Three leaving marks had multiple eligible centers, with no distance ties. These counts refer to earlier grades at nearby candidates. S4g reports the new readings at the marks themselves.

| Marks or prior boundary grade | Entering | Leaving |
| --- | ---: | ---: |
| Exclusive marks | 119 | 119 |
| On read blocks | 27 | 23 |
| Within 8 px of a graded center | 27 | 23 |
| Clear | 10 | 0 |
| Faint | 14 | 3 |
| Normal | 2 | 20 |
| Metal-only | 1 | 0 |
| No prior boundary grade within 8 px | 92 | 96 |

**Sampling strata.** We reconstructed all 1,850 boundary centers on 1,000 blocks from the 16 nomination rules. Counts are entering / leaving. A link requires a center on the same block within 8 px. The last column uses only centers graded in the original reading.

| Block stratum (S4a) | Blocks read | All marks | Linked to a center | Linked to a graded center | Clear among graded |
| --- | ---: | ---: | ---: | ---: | ---: |
| Top | 24 of 24 | 12 / 6 | 12 / 6 | 12 / 6 | 5 / 0 |
| Middle | 40 of 147 | 38 / 48 | 37 / 48 | 11 / 14 | 3 / 0 |
| Remaining | 60 of 829 | 69 / 65 | 63 / 65 | 4 / 3 | 2 / 0 |
| Total | 124 of 1,000 | 119 / 119 | 112 / 119 | 27 / 23 | 10 / 0 |

The ten clear links on the entering side involved ten blocks. Nine were within 4 px. Restricting links to PatchCore's S4e panel left 8 clear contacts among 20 entering marks and none among 17 leaving marks.

Seven of the 92 entering marks without earlier grades had no nominated center nearby. The 27 and 23 marks linked to grades were on 26 and 11 blocks, respectively. Two clear contacts would carry 63% of the inverse-weighted total of clear entering marks. Resampling the leaving side would always yield zero clear contacts. These links motivated the direct comparison in S4g.

**Reproduction.** For Table V(a) and the common panel, frequencies of 10,000 paired AP changes rounded to 0.001 pp reproduce the interval endpoints to one decimal place. The code also implements stratified resampling for new data.

### S4g. Exploratory reading of marks unique to either PatchCore list (Table VI)

**Historical first-fit lists.** The sampling, display, grades and uncertainty calculations below concern pre-correction crops. We neither replaced those grades nor assigned them to new marks.

**Sampling frame.** We used the first PatchCore fit on the 1,000 blocks in S4c. Both lists contained 243 marks. We excluded any mark within 8 px of a counterpart on the same block in the other list. The 119 marks unique to the list after same-column subtraction are entering marks. The 119 unique to the raw list are leaving marks. This comparison uses raw scores as its baseline. Table IV(a) instead compares two reference assignments.

**Sampling and display.** We drew 50 marks from each set uniformly without replacement and shuffled all 100 together (NumPy default generator, seed 20261213). One member of the research team read the crops. The reader knew the purpose of the comparison. The display withheld the detector name, list membership, rank, score and prior grades. Each item showed a 121 × 121 px context crop at twice its native size and a 41 × 41 px crop of the same scan at fivefold magnification. The reader judged the trace inside the central circle of radius 8 px. The context crop helped establish its direction. There was no reference image or model screening in this reading.

**Grades.** Clear contact means a visible trace touched an engraved cell or its edge. The other choices were uncertain contact, a trace confined to bare metal, and no visible trace. We counted only clear contact as positive. The grades describe visible contact, irrespective of its cause or effect on printing.

**Earlier boundary grades.** Of 119 marks per list, 92 entering and 96 leaving marks had no graded boundary center within 8 px on the same block (S4f). Our draw included 44 and 43 of these, respectively. Conditional on those sample sizes, each subset is a uniform draw without replacement from the corresponding group. The last two rows below include the 13 marks near earlier grades. We used the new ratings for all 100 crops. Percentages use the number read in each row.

| Sample | List | Eligible | Read | Clear n (%) | Uncertain n (%) | Metal only n (%) | No trace n (%) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| No prior grade | Entering | 92 | 44 | 32 (72.7) | 1 (2.3) | 7 (15.9) | 4 (9.1) |
| No prior grade | Leaving | 96 | 43 | 15 (34.9) | 3 (7.0) | 1 (2.3) | 24 (55.8) |
| Full draw | Entering | 119 | 50 | 38 (76.0) | 1 (2.0) | 7 (14.0) | 4 (8.0) |
| Full draw | Leaving | 119 | 50 | 16 (32.0) | 3 (6.0) | 1 (2.0) | 30 (60.0) |

**Uncertainty due to sampling.** For each group let $N$ be the number of eligible marks, $n$ the number sampled, $x$ the number graded clear, and $K$ the unknown number that would receive this grade among the $N$ marks. Under uniform sampling without replacement, $X$ follows a hypergeometric distribution with parameters $(N,K,n)$. We retained every integer $K$ for which both inclusive tails at $x$ have probability at least 0.0125. The resulting 97.5% intervals for the two counts cover both counts jointly with probability at least 95% by the union bound. Dividing by the respective group sizes and subtracting opposite endpoints gives a conservative 95% interval for the difference in proportions (entering minus leaving).

| Comparison | Entering count limits | Leaving count limits | Difference (pp) | 95% interval (pp) |
| --- | ---: | ---: | ---: | ---: |
| No prior grade | 55–76 of 92 | 23–46 of 96 | +37.8 | [11.9, 58.7] |
| Full draw | 76–101 of 119 | 26–53 of 119 | +44.0 | [19.3, 63.0] |

The intervals condition on the two lists and treat the reader's judgments as fixed. Sampling was by mark, so the calculation does not require independent classifications of nearby marks. The intervals do not cover variation across readers, model fits or rolls. The two rows overlap and do not constitute replications.

**Repeated marks on a block.** The 44 and 43 previously ungraded marks came from 40 and 29 distinct blocks. We calculated the fraction of clear contacts within each sampled block and averaged those fractions with equal weight per block. The means were 72.9% for entering marks and 32.2% for leaving marks. This descriptive check gives less weight to blocks with several sampled marks.

**Reproduction.** In `figures/changed_marks.csv`, `prior_link` indicates a graded center within 8 px on the same block. The last four columns count clear contacts on blocks with one, two, three or four sampled marks. Divide those counts by the respective numbers of marks, sum and divide by the number of blocks to obtain the block mean. The script `examples/reproduce_reader_results.py` reproduces both tables and these means from aggregate counts.

**Retention after correction and refitting.** The corrected lists had 118 entering and 117 leaving marks using the original within-block 8-px exclusion. Maximum one-to-one overlap with the previous lists was 213/243 for raw and 219/243 for matched scores after coordinate adjustment. A prior sampled position may now occur in both lists or neither. The last two columns count original grades among positions retaining their original exclusive status. No sampled mark switched sides. Newly selected marks remain ungraded. These are retention counts, not new samples for a comparison of proportions.

| Earlier sample | Earlier list | Entering only | Leaving only | Both | Neither | Clear retained | No trace retained |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| No prior grade | entering | 29 | 0 | 7 | 8 | 21 | 3 |
| No prior grade | leaving | 0 | 33 | 1 | 9 | 10 | 21 |
| All | entering | 34 | 0 | 7 | 9 | 26 | 3 |
| All | leaving | 0 | 40 | 1 | 9 | 11 | 27 |

<a id="s5-implementation-timing"></a>

## Section S5. Training Schedules, Inference Timing, and Single-Detector Streaming Ring Buffer

### S5a. Training schedules and L40S numerical stability

Each learned baseline received 512 unverified normal training blocks and 64 validation blocks. Reference schedules follow the published single-category configurations on public benchmarks.

| Method | Published or reference schedule | Production-roll baseline |
|---|---|---|
| PatchCore | WRN-50 layers 2/3, 256 resize, 224 crop, 1,024-D embedding, greedy 10% coreset, one neighbor | Threefold 1,032 by 240 input, 256-D fixed projection, 50,000 sampled features, one neighbor, no gradient updates |
| EfficientAD-S | 70,000 updates, batch one, 256-square inputs, ImageNet penalty | Eight overlapping tiles per block, resized to 256 square, batch four, 4,096 updates, final head, roll-only loss |
| INP-Former | Six prototypes, resize 448 and crop 392, 200 epochs, batch 16 | Same backbone and prototype decoder, 1,806 by 420 whole block, four-block batches, at most 1,024 updates |
| Dinomaly | Single-product runner, resize 448 and crop 392, batch 16, 5,000 updates | Eight tiles resized to 392 square, batch four, 4,096 updates, final head. Rejected updates replayed in FP32 |

**Baseline and extended global fits (Table VIII).** One INP-Former epoch covers 512 whole blocks. For EfficientAD-S and Dinomaly, eight overlapping tiles per block give 4,096 tiles per epoch. Both tiled baselines made four complete shuffled passes. Batch sizes stayed fixed between schedules.

| Model | Training batch | Baseline updates (epochs) | Extended updates (epochs) |
|---|---|---:|---:|
| INP-Former (INP) | 4 blocks | 1,024 (8) | 8,192 (64) |
| EfficientAD-S (E) | 4 tiles | 4,096 (4) | 17,500 (17.1) |
| Dinomaly (Di) | 4 tiles | 4,096 (4) | 5,000 (4.9) |

The baseline INP-Former fit (seed 631) reached the 1,024-update limit before meeting its convergence rule. Extended EfficientAD-S used 70,000 tile presentations in 17,500 updates. The published schedule uses 70,000 updates at batch one. Extended Dinomaly matched the published update count at a smaller batch size. We fixed the extended endpoints in advance and used the final heads.

**Corrected training comparison.** We used 6,839 primary evaluation inputs for the three longer schedules, scoring 14,339 distinct inputs across repeat scans and reader checks. The two gain columns use paired 95% intervals over the 21 strips with 747 marks per pass. Change compares the A4 minus A2 gain after longer training with the first fit under the baseline schedule. The last column gives the raw substitute rate before and after extension and the extended matched rate.

| Model | Extended A0 / A2 / A4 net (pp) | Extended gain (pp) | Change (pp) | Substitute rates (%) |
| --- | ---: | ---: | ---: | ---: |
| INP-Former | 33.20 / 36.95 / 62.12 | +25.17 [17.63, 31.87] | +3.75 [-3.17, 11.54] | 25.57 / 25.57 / 1.61 |
| EfficientAD-S | 53.68 / 66.00 / 76.44 | +10.44 [3.30, 16.82] | -11.91 [-18.53, -1.10] | 19.28 / 12.85 / 0.94 |
| Dinomaly | 51.54 / 63.32 / 79.12 | +15.80 [8.85, 22.22] | +0.00 [-2.85, 2.44] | 19.41 / 17.67 / 0.94 |

**Dinomaly fitting stability.** Following a nonfinite validation result, we restarted the second fit with seed 648. The decoder retried 188 BF16 updates in FP32 with identical batches and restored random state. It also used FP32 for two validation evaluations (updates 3,584 and 4,096) and 22 of 7,662 distinct inference rows, none among the 760 calibration targets. Validation did not select the endpoint. Extended fitting took 950.19 s for INP-Former, 573.73 s for EfficientAD-S and 252.08 s for Dinomaly. No extended run required an FP32 retry. Dropping this entire fit changed the matched-minus-C-reader AP gain from +9.08 [2.67, 17.36] to +9.28 [2.79, 18.25] pp and mean boundary recovery gain from +5.19 [1.19, 11.10] to +5.08 [1.24, 10.78] pp. This sensitivity check cannot isolate precision alone.

**Archival allocation check (pre-correction).** The earlier experiments allocating slots between the pixel and feature lists used the previous crops. We did not repeat those experiments. Allocation plays no role in the single-detector comparisons.

### S5b. Individual detector inference timing on L40S

**Individual detector timing for Table IV.** Each first fit scored 20,238 registered crops on L40S (PyTorch 2.7.1, CUDA 12.6). The two inference passes over 11,436 and 8,802 crops include transfer to host and local array writes. We excluded model setup, memory bank construction, volume persistence, scan decoding, registration and peak selection. The last column extrapolates to 179,927 targets and 7,588 additional references scored once. These estimates concern map generation alone.

| Detector | Batch | Total (s) | Mean ms/map | Hours per turn (est.) |
| --- | ---: | ---: | ---: | ---: |
| PatchCore | 4 | 149.16 | 7.371 | 0.384 |
| EfficientAD-S | 2 | 306.93 | 15.166 | 0.790 |
| INP-Former | 8 | 354.27 | 17.505 | 0.912 |
| Dinomaly | 2 | 966.70 | 47.767 | 2.488 |

### S5c. Single-detector nine-slot streaming ring buffer verification

**Archival pre-correction index and numerical checks.** These tests used earlier inputs and were not repeated after refitting.

**Structural check.** We checked the ordinary six-neighbor indices for all 179,927 eligible query blocks in 765 groups. The largest absolute donor offset was three repeats for 178,095 queries and four for 1,832. A nine-slot ring per group can therefore retain the complete neighborhood with a four-repeat delay. This bound concerns ordinary streaming inspection. S2a deliberately changes donor eligibility and distance for the intervention.

**Numerical replay.** We compared the ring with direct cached subtraction for a single PatchCore channel on 26 input maps and 20 queries. All 304,280/304,280 FP32 values were byte-identical (20 $\times$ 15,214 inner pixels). This replay checks the arithmetic on these 20 outputs only. The full index check establishes the required look-ahead.

| FP32 score-map storage | Size |
| --- | ---: |
| One map | 60,856 bytes |
| Nine slots per group | 547,704 bytes |
| Shared scratch (eight maps: six for sorting, center, output) | 486,848 bytes |
| One group including scratch | 0.987 MiB |
| Largest strip (42 groups, one shared scratch space) | 22.402 MiB |
| Full cache including 7,588 additional donor-only blocks | 10.628 GiB |

The memory comparison assumes serial reuse of the workspace. It excludes verification arrays, input images, model weights and activations, calibration data and peak lists. We did not measure sustained scanner throughput.

<a id="s6-external-datasets"></a>

## Section S6. External Line-Scan Boundary Condition (AITEX)

### S6a. AITEX line-scan fabric boundary condition (dx = 0 vs multidirectional repeats)

**Manuscript convention (r = 8 px).** At the calibrated cut, column-restricted repeats hit 55 of 94 components and multidirectional repeats hit 46, using 21,939 versus 5,344 marks (4.1$\times$). At K = 2,012 the respective counts were 27 and 42. Multidirectional minus column-restricted recovery was +16.0 pp [3.4, 28.3]. Line-scan acquisition alone does not justify holding the image column fixed when the weave lacks a registered physical track.

AITEX provides 120 line-scan fabric test images (36 normal, 84 defective, 94 annotated 8-connected components, 125.75 MP, 119 images at 4,096 $\times$ 256 px and one at 3,796 $\times$ 256 px) with 35 normal calibration images, without a rigid engraved lattice or documented wrap-around correspondence. The public score D_pub combines per-fabric empirical tails of signed mean and RMS repeat residuals. We compare multidirectional weave shifts (allowing both dx and dy) against image-column-restricted shifts (enforcing dx = 0 within 256-px tiles) at the calibrated 32 marks/MP cut and at matched total workloads of K = 2,012 and K = 4,024 marks across all 120 test images. Paired differences are multidirectional minus column-restricted in percentage points (defect-image bootstrap 95% CI, conditional on selected lists).

A retained peak must fall inside the annotated component. We applied the strict calibration cut before suppression. For fixed K we sorted by descending score, then permuted image order, row and column, and suppressed neighbors until K marks remained. The r = 8 comparison at K = 2,012 used 10,000 paired percentile draws over the 83 component-bearing defect images (seed 20261212). One of the 84 defect images had an empty mask. Parentheses give marks per normal MP, hit percentages or components found exclusively by each method (multidirectional to column). The r = 0 rows retain the exact-coordinate comparison.

| Radius | Operating point | Multi marks (norm./MP) | Multi hits (%) | Col. dx=0 marks (norm./MP) | Col. dx=0 hits (%) | Multi $-$ col. $\Delta$ pp [95% CI] (M:C) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| r = 8 (pooled) | Cut calibrated at 32/MP | 5,344 (33.0) | 46 (48.9) | 21,939 (44.2) | 55 (58.5) | workload differs (4.1$\times$) |
| r = 8 (pooled) | Equal K = 2,012 | 2,012 (7.9) | 42 (44.7) | 2,012 (0.8) | 27 (28.7) | +16.0 [3.4, 28.3] (23:8) |
| r = 8 (pooled) | Equal K = 4,024 | 4,024 (22.2) | 45 (47.9) | 4,024 (2.3) | 39 (41.5) | +6.4 [$-$5.5, 17.8] (17:11) |
| r = 0 (native) | Cut calibrated at 32/MP | 5,811 (34.2) | 46 (48.9) | 25,936 (47.6) | 55 (58.5) | workload differs (4.5$\times$) |
| r = 0 (native) | Equal K = 2,012 | 2,012 (6.6) | 41 (43.6) | 2,012 (0.8) | 27 (28.7) | +14.9 [2.3, 27.1] (22:8) |
| r = 0 (native) | Equal K = 4,024 | 4,024 (20.3) | 45 (47.9) | 4,024 (2.0) | 37 (39.4) | +8.5 [$-$3.3, 19.8] (18:10) |
