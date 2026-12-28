# The trial recorded 35 cases. The revised table says 17.

Both numbers appear in the trial record. **35** people in a group of 208 had a recorded episode of high blood glucose. That is **17 percent**. A workbook used to study errors in medical reviews puts 35 in the original event column and 17 in the revised one.

We followed the glucose rows through two workbooks and a later study of publication bias. Seven of the ten comparisons in the high-grade analysis conflict with trial tables. In four, the counts for severe events and events of any grade match the source exactly when exchanged. A fifth fits after allowing for rounding. Another row counts the entire placebo group as severe cases.

Correcting the units still leaves a problem. A blood test and an adverse-event report can both be accurate and give quite different answers to the question “How much more common was high blood glucose on treatment?”

## A count that became a percentage

The ARCC trial had three arms. The [trial report, Table 3](https://s3.amazonaws.com/pfizerpro.com/fixtures/oncology/docs/temsirolimus.pdf#page=8) prints percentages. The FDA prints counts for [any grade, Table 7.8](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2007/022088s000_MedR.pdf#page=112) and [grades 3–4, Table 7.4](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2007/022088s000_MedR.pdf#page=104).

| Glucose events | Interferon (200) | Temsirolimus (208) | Both drugs (208) |
|---|---:|---:|---:|
| Any grade | 22 (11%) | 53 (26%) | 35 (17%) |
| Grades 3–4 | 3 (2%) | 22 (11%) | 12 (6%) |

In the [2022 workbook](https://osf.io/download/czyqa/), sheet *288 MAs for impacts*, H–K give the original figures and D–G the revised figures. The same revised values appear in the [SMART Safety workbook](https://osf.io/download/whqd4/).

| 2022 row | Outcome | Original event counts | Revised event counts | Both drugs vs interferon, printed % | SMART study ID |
|---|---|---:|---:|---:|---:|
| 349 | High cholesterol, any grade | 79 vs 28 | 26 vs 4 | 26 vs 4 | 1108 |
| 357 | High glucose, any grade | 35 vs 22 | 17 vs 11 | 17 vs 11 | 1116 |
| 374 | High cholesterol, grades 3–4 | 17 vs 2 | 2 vs 0 | 2 vs 0 | 1133 |
| 382 | High glucose, grades 3–4 | 15 vs 4 | 6 vs 2 | 6 vs 2 | 1141 |

Seven of the eight revised numbers cannot be patient counts producing the printed percentages. Zero works in both units. Six percent of 208 permits 12 or 13 cases under nearest-integer rounding. Two percent of 200 permits 3 to 5 if half ties can go either way. The FDA resolves those counts to 12 and 3. The original 79 and 28 match a different FDA row, hyperlipemia. That match alone cannot establish where the figures came from.

As a check in the other direction, SMART studies 8098 and 8099 have 56/208 versus 40/200 for diarrhoea. Those counts agree with both the FDA and the printed 27% and 20%. The two comparisons share a control. Also, both active arms have 208 people. Arm size alone cannot tell us which treatment was intended. We carry both contrasts separately.

## Which comparison changed the publication-bias result?

The [2024 study](https://link.springer.com/article/10.1186/s12916-024-03707-2) tested whether smaller trials tended to report less harm. We reproduced its one-sided Peters test from the [analysis file](https://osf.io/download/2rkz7/) against [Table S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11515227.1/12916_2024_3707_MOESM1_ESM.xlsx), entries 38 and 39. A value below 0.10 triggers the screen. This test cannot establish whether any studies went unpublished.

| Outcome | Comparisons | Published *p* | *p* with source alternatives | Pooled risk ratio on released rows | Risk ratio with alternatives |
|---|---:|---:|---:|---:|---:|
| Any grade | 11 | 0.5790 | 0.555–0.609 | 2.93 | 2.94–3.09 |
| High grade | 10 | 0.0598 | 0.689–0.905 | 1.06 | 4.74–5.46 |

The risk ratios are our Mantel–Haenszel sensitivity calculations. The trials differ in treatment, attribution and measurement. These ranges describe the arithmetic of reusing the rows. They are neither confidence intervals nor prescribing estimates.

We first held the unverified BOLERO-3 row fixed. There are 16 distinct any-grade and 32 high-grade combinations of the two ARCC contrasts and rounded BOLERO-2 counts. Next we allowed each of the seven disputed high-grade rows to keep its released values as another option. Of 1,632 combinations, **746 of 816** retaining the [RECORD-1 entry of 137/137](endpoint_pairs.md) triggered the screen. **Zero of 816** using its source counts of 43/274 and 2/137 did. Each combination counts once. These frequencies give no probability that a combination is right.

### Could the missing trial table bring the flag back?

For each of the 32 high-grade combinations we varied BOLERO-3 from zero to every person in each arm. Of 281 × 283 pairs, two carry no information for the regression. Across **2,544,672 informative combinations**, the smallest *p* was **0.3803**. The result holds at the reported arm sizes with all other rows restricted to the alternatives below.

The risk ratio is a different question. Its range was **0.45–17.29** including the two corners. If we accept BOLERO-3's reported any-grade counts as upper bounds, the range narrows to **3.42–7.08**, with minimum *p* **0.5972** across 12,448 informative combinations. Dropping that trial leaves nine high-grade comparisons, below the study's eligibility threshold.

## Two ways of measuring the same trial

| Trial and all-grade measure | Active vs control | Risk ratio | Absolute increase, percentage points |
|---|---:|---:|---:|
| ARCC monotherapy, recorded event | 53/208 vs 22/200 | 2.32 | 14.48 |
| ARCC monotherapy, laboratory increase | 186/208 vs 128/200 | 1.40 | 25.42 |
| BOLERO-2, recorded reaction | 14% vs 2% | 6.52–8.52 | 11.59–12.63 |
| BOLERO-2, laboratory abnormality | 69% vs 44% | 1.56–1.59 | 24.55–25.60 |

In both trials the **larger absolute increase** comes from laboratory testing. The **larger relative increase** comes from adverse-event reporting. A larger background rate in the control group changes what a ratio conveys. The ordering holds across all integer counts compatible with the rounded whole percentages and stated arm sizes in [BOLERO-2, Tables 7 and 8](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=2150f73a-179b-4afc-b8ce-67c85cc72f04). For ARCC see the [laboratory table](https://labeling.pfizer.com/showlabeling.aspx?id=490) and the [FDA discussion of reporting variation](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2007/022088s000_MedR.pdf#page=111).

Suppose the two indicators refer to the same people over the same period. Among 208 people, 186 had a laboratory increase and 53 a recorded event. Even if all 53 are among the 186, at least **133** have only the laboratory indicator. At most **155** can, because the other 53 already have an event. Across both ARCC arms the bounds are **239–283 of 408**. The BOLERO-2 bounds are 262–334 in the active arm and 99–105 in controls. No individual linkage, symptom burden or clinical importance follows from those margins.

For an evidence system the important fields are the observation method, population, time window, severity definition and scale of comparison. A single field called “hyperglycemia” loses all five.

## Trial records behind the calculation

Counts below give active versus comparator. Each ID pair is any grade followed by high grade in SMART. The [earlier audit](https://www.bmj.com/content/377/bmj-2021-069155) uses review 19, rows 355–365 and 380–390. The [later database](https://pmc.ncbi.nlm.nih.gov/articles/PMC10589771/) uses review 20, analyses 75 and 78. The earlier sheet has no registration numbers. We linked by outcome, order and both arm sizes. The five reversed pairs are already present on both sides of that sheet. Its [appendix, item 90](https://pmc-oa-opendata.s3.amazonaws.com/PMC9086856.1/xuch069155.ww.pdf) identifies the [original review](https://pubmed.ncbi.nlm.nih.gov/27069150/). We could not check that review's full plot, so the first point of error remains open.

| IDs | Source | Any grade | High grade | Result |
|---|---|---:|---:|---|
| 1114 / 1139 | [BOLERO-3 registry](https://clinicaltrials.gov/study/NCT01007942?tab=results) | 25 vs 14 | 6 vs 4 | Released counts only. Seriousness in the registry does not identify severity grade. |
| 1115 / 1140 | [Neoadjuvant study, Table 5](https://doi.org/10.1200/JCO.2008.18.8391) | 18 vs 4 | 7 vs 0 | Match |
| 1116 / 1141 | ARCC, above | 35 or 53 vs 22 | 12 or 22 vs 3 | Percentages in count columns |
| 1117 / 1142 | [RADAR, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11824442/#Tab3) | 9 vs 3 | 0 vs 0 | Match after run-in. High-grade row absent from analysis. |
| 1118 / 1143 | [RECORD-1, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3012894/#HYQ166TB2) | 157 vs 34 | 43 vs 2 | Laboratory counts. Earlier high-grade control 1, later 137. |
| 1119 / 1144 | [RADIANT-2, Table 2](https://netrf.org/wp-content/uploads/2022/02/Wolfshoefer-4-Abstract.pdf#page=18) | 26 vs 4 | 11 vs 1 | Reversed, drug-related events |
| 1120 / 1145 | [INTORACT, Table 4](https://ascopubs.org/doi/pdfdirect/10.1200/JCO.2013.50.5305?role=tab#page=6) | 86 vs 18 | 25 vs 4 | Match, all causes |
| 1121 / 1146 | [HORIZON, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3532391/#T3) | 72 vs 26 | 20 vs 5 | Reversed |
| 1122 / 1147 | [RADIANT-3, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4208619/#T3) | 27 vs 9 | 11 vs 4 | Reversed |
| 1123 / 1148 | [BOLERO-2, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3898123/#Tab4) | 66–69 vs 4–5 | 23–30 vs 1–2 | Reversal compatible with rounding |
| 1124 / 1149 | [EVOLVE-1, Table 3](https://www.med.kindai.ac.jp/life/files/h26/01/17_kudou.pdf#page=8) | 20 vs 3 | 13 vs 3 | Reversed |

For BOLERO-2 the grading calculation uses the trial report's preferred term. We assume one maximum grade per person, a printed zero means absence, and “<1” means positive and below 1%. We require the four grade counts to sum to a possible total. We keep the label comparison separate because its precision and event definitions can differ. A [published composite with new-onset diabetes](https://pmc.ncbi.nlm.nih.gov/articles/PMC3969554/#MDU009TB2) answers another question.

## Verification

[The source check](check_glucose.py) verifies the four input files by hash and reproduces both published tests. [The count checks](paired_measures.py) invert rounding and bound overlap. [The missing-trial check](unverified_arm.py) evaluates the full grid. Independent Python and R calculations agreed on the two grid results.

Lean verifies [`percentAsCount`](../lean/PrintedPercent.lean#L10) and [`neitherCount`](../lean/PrintedPercent.lean#L26) under whole-percent rounding. [`exactRange`](../lean/EndpointOverlap.lean#L12) proves the overlap bounds are sharp, including [`labExample`](../lean/EndpointOverlap.lean#L29). The proofs rely on assumptions about the population and measurement that must be checked against each trial.

Two AI systems separately assessed the selected source comparisons. They shared source material, including transcriptions. No human has checked this audit. We selected this outcome after seeing a conflict, so the seven comparisons cannot estimate the frequency of errors elsewhere or establish what happens to the full study.
