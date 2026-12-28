# When the placebo count went from 1 to 137

A cancer trial recorded high blood glucose in **34 of 137** people taking placebo. **Two** had grade 3 or 4 elevations. A dataset built to study drug safety lists **137 of 137** with high-grade elevations. The placebo group size is in the event column too.

A [later paper on publication bias](https://link.springer.com/article/10.1186/s12916-024-03707-2) used that row. Its test asks whether smaller trials tend to report less harm. This outcome crossed the paper's threshold. It falls below the required strength of evidence for **every** informative pair of high-grade counts compatible with the trial's all-grade totals, holding nine other comparisons fixed.

We then [checked the other nine comparisons](glucose.md). Four pairs of grades are reversed, a fifth fits a reversal after rounding, and one trial's percentages appear as counts. The follow-up varies the one unresolved trial over every possible pair of counts.

## Following the same trial through four records

| Record | Active | Placebo |
|---|---:|---:|
| [RECORD-1, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3012894/#HYQ166TB2), any grade | 157/274 | 34/137 |
| Same table, grades 3 and 4 | 42 + 1 | 2 + 0 |
| [2022 extraction audit workbook](https://osf.io/download/czyqa/), row 384, columns D–K, both versions | 44/274 | 1/137 |
| [SMART Safety](https://osf.io/download/whqd4/), Sheet1 row 1144, then [analysis file](https://osf.io/download/2rkz7/), study 1143 | 44/274 | 137/137 |

Use the overall columns of the subgroup paper, trial NCT00410124, laboratory row “Glucose increased”. The [main report](https://doi.org/10.1002/cncr.25219) gives rounded percentages. Rounding can account for small differences in reconstructed counts. Even the SMART workbook itself lists just 34 placebo events for the broader outcome at row 1119. The files locate the change between releases. They do not tell us how it happened.

### How much depends on that row?

We used the ten comparisons for high-grade hyperglycemia, MA 78. The first numerical column reproduces the one-sided Peters test in [Table S3, index 39, column H](https://pmc-oa-opendata.s3.amazonaws.com/PMC11515227.1/12916_2024_3707_MOESM1_ESM.xlsx). The second is a separate calculation asking what a reader would estimate by pooling the released cells with a common-effect Mantel–Haenszel risk ratio.

| Version of this one comparison | Peters p | Pooled risk ratio |
|---|---:|---:|
| Released | 0.05977 | 1.06 |
| Earlier workbook | 0.91875 | 4.20 |
| Trial table | 0.90056 | 4.10 |

The pooled ratios are our sensitivity analysis. The publication-bias paper did not report them as clinical estimates. Other entries also need checking. In [RADIANT-3, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4208619/#T3), 27/204 and 9/203 are all-grade counts, while 11/204 and 4/203 are grade 3 or 4. The released rows 1122 and 1147 assign the two pairs in reverse order. None of the three ratios above should guide treatment.

We allowed 0–157 severe events on the active arm and 0–34 on placebo. Of 158 × 35 possibilities, one has no events on either side and supplies no odds ratio. The minimum p among the remaining **5,529** is **0.19259**, at 0 versus 34. None meets the paper’s 0.10 cutoff. The common-effect ratio ranges from **2.16 to 5.55** over the full rectangle, including zero versus zero. Its minimum occurs at the same corner. The numerator increases with active events and the denominator increases with control events. Lean verifies this [`mhLowerBound`](../lean/EndpointPair.lean#L25) inequality. The p-value result comes from enumeration.

### How often does the count check fail?

The [workbook screen](grade_pairs.py) examines 10,069 rows. It requires the same review, trial registration, citation, drugs, dose, denominators, follow-up, subgroup, analysis population and age category. It skips incomplete and ambiguous matches. After removing severity prefixes the outcome names must agree.

| Matched outcome names | Pairs | Review IDs | Severe count exceeds broader count in either arm |
|---|---:|---:|---:|
| Explicit all-grade or any-grade versus severe | 225 | 27 | 0 |
| Unqualified name versus severe | 57 | 2 | 4 |

All four candidates in the second row come from the same review. An unqualified label alone does not establish nesting. Source tables establish it in the two examples above. A check that passes can still miss errors. These selected pairs give no prevalence estimate for medicine generally.

## When each arm answers a different question

In a [cariprazine trial, Table 4](https://www.awmf.org/fileadmin/user_upload/dateien/nutzenbewertungen/20180806_DGPPN_Cariprazin_inkl_Literatur.pdf#page=13), the investigators counted akathisia reported as an adverse event. In [Table 6](https://www.awmf.org/fileadmin/user_upload/dateien/nutzenbewertungen/20180806_DGPPN_Cariprazin_inkl_Literatur.pdf#page=15), they counted patients who crossed a threshold on the Barnes Akathisia Rating Scale. Both measure restlessness. They identify different numbers of patients.

| Definition in NCT00694707 | Three active doses | Placebo | Risk ratio at 4.5 mg, 95% CI |
|---|---:|---:|---:|
| Reported adverse event | 13 + 14 + 11 | 7 | 1.61 (0.64–4.05) |
| Rating threshold | 16 + 22 + 19 | 12 | 1.63 (0.82–3.23) |
| Released comparison | 13 + 14 + 11 | 12 | **0.94 (0.43–2.07)** |

The denominators are 145, 146 and 147 by dose, and 151 on placebo. The [original review, Figure 2C](https://ora.ox.ac.uk/objects/uuid%3Ab22e97ee-5fbb-4808-9be9-6b3f46cc4e88/files/md3e564213b9c7a7896e7cba4369d331b#page=13) uses 57/438 versus 12/151. Its [supplement, section 1.1.4](https://discovery.ucl.ac.uk/1514066/2/Lao_Tolerability%20and%20Safety%20Profile%20of%20Cariprazine%20in%20Treating%20Psychotic%20Disorders%20Supplementary%20info.pdf#page=13) uses 38/438 versus 7/151.

In the [extraction audit](https://www.bmj.com/content/377/bmj-2021-069155), sheet “288 MAs for impacts”, row 2514, the original columns H–K agree with the rating plot. The revised columns D–G change 57 to 38 and keep 12. The workbook marks a numerical error. The mixed counts recur in SMART rows 6880–6882 and the later analysis file, study IDs 6879–6881. We cannot establish the history of the revision from those labels.

At 4.5 mg the comparison is now 11/147 against 12/151. Only the mixed definition puts the point estimate below one. **All three intervals include one.** This demonstrates a reversal in the recorded direction. It establishes no clinical advantage. Lean checks the [`crossedCounts`](../lean/EndpointPair.lean#L15) example and proves [`atMostOneReversal`](../lean/EndpointPair.lean#L9) when both matched comparisons favour the same side. The proofs cover arithmetic. Identifying what a cell measures requires the trial tables.

## What changes in the larger study?

The [two reviews with too few trials](ten_trials.md) affect eleven other analyses. Removing those and replacing the one glucose row changes 45/277 Peters flags to **41/266**. Also applying the [independent direction check](trial_checks.md) gives **38/266**. These are targeted sensitivity calculations. A flag is evidence of an association with study size. It cannot tell us which studies went unpublished.

The [replay](check_endpoints.py) checks the hashes of SMART, the analysis CSV, the earlier workbook and Table S3. The [endpoint checks](endpoint_audit.py) keep ambiguous matches separate. Two AI systems assessed selected records independently against source material. Base R and Python agreed on the glucose grid, and statsmodels reproduced the pooled point estimates. No human check has been recorded.
