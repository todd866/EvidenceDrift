# One trial on both sides of a comparison

A study asked whether trials registered late reported fewer harms than trials registered on time. In one comparison the same 543-person diabetes trial supplies both answers. Another study using the same data asked whether small studies understated harms. In that study five of 277 statistical decisions change when we apply the same direction of testing throughout.

These are separate problems. Removing the first comparison barely moves the estimate. The second changes two summary statistics in the paper.

## Whose registration date?

The [registration study](https://doi.org/10.1186/s12916-024-03621-7) compared trials matched on treatment, outcome and other characteristics. In the [SMART Safety workbook](https://osf.io/download/whqd4/), Sheet1, these entries have the same journal reference, doses, drugs, follow-up and counts of cardiovascular deaths.

| Excel row | Study ID | Deaths on glimepiride | Deaths on pioglitazone | Registry ID | Workbook label |
|---|---|---|---|---|---|
| 10061 | 10060 | 1/273 | 3/270 | NCT00225277 | Retrospective |
| 10067 | 10066 | 1/273 | 3/270 | NCT00108953 | Prospective |

The [trial report](https://pubmed.ncbi.nlm.nih.gov/18378631/) identifies [NCT00225277](https://clinicaltrials.gov/study/NCT00225277). The other number belongs to [a liver cancer trial of sorafenib](https://pubmed.ncbi.nlm.nih.gov/21081728/). The [original forest plot](https://journals.plos.org/plosmedicine/article/file?type=supplementary&id=info:doi/10.1371/journal.pmed.1001992.s003) shows the diabetes comparison once, at reference 75. The [companion workbook](https://osf.io/download/sgnvc/) retains both entries.

In our reconstruction, these are the only two rows for meta-analysis 629 in the late versus prospective comparison. Dividing the odds ratio by itself gives exactly 1, whatever happened to the patients. With one common registration label, the group can no longer compare timing.

The [supplementary analysis](https://pmc-oa-opendata.s3.amazonaws.com/PMC11470660.1/12916_2024_3621_MOESM1_ESM.pdf) leaves some recoding choices open. We could match the main text's 126 groups and 342 usable rows. Repairing the link leaves 125 and 340. The estimated ratio of odds ratios moves from 0.8125 to 0.8121 under a Gaussian random-intercept model and from 0.7523 to 0.7516 under precision-weighted group fixed effects. The paper reports 0.75. We cannot identify the exact rows or model used in the final fit from those totals.

## Which way should the test point?

The [second paper](https://link.springer.com/article/10.1186/s12916-024-03707-2) asks whether smaller trials report less harm. Under the released arm coding, that implies a negative slope when the log odds ratio is plotted against reciprocal sample size. A positive slope points the other way.

For example, at index 61 the Peters statistic is positive (+1.504). The two-sided p-value is 0.1635. The published one-sided value of 0.0818 measures the evidence in the positive direction. For the negative direction the value is **0.9182**. At the paper's 0.10 cutoff those give opposite answers.

| [Table S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11515227.1/12916_2024_3707_MOESM1_ESM.xlsx) index | Source MAID | Reported one-sided p | Lower-tail p | Below 0.10 |
|---|---|---|---|---|
| 23 | 48 | .03272 | .96728 | Yes → no |
| 61 | 132 | .08176 | .91824 | Yes → no |
| 66 | 142 | .83186 | .16814 | No → no |
| 82 | 188 | .08762 | .91238 | Yes → no |
| 109 | 230 | .08025 | .91975 | Yes → no |
| 196 | 402 | .99985 | .00015 | No → yes |

We kept the two-sided values in column C and compared the implied lower tails with H. Four flags disappear and one appears. That changes **45/277 (16.2%) to 42/277 (15.2%)**. Disagreements with the two-sided Peters test fall from 37 to 34. Cohen's κ rises from 0.514 to 0.541. The one-sided Egger count stays at 38. These tests screen for small-study effects. They cannot by themselves establish that any results went unpublished.

All six discrepancies occur among ten starred entries. The [released R script](https://osf.io/download/yqpwu/) calculates a Peters probability, then overwrites it using the sign of a different statistic, Egger's. Applied to the printed two-sided values, this rule reproduces all ten starred results to within 0.000001. The visible loop starts at 226 and covers none of them. We cannot tell how the final table was generated.

## What can be checked

The [file checker](check_direction.py) takes the SMART workbook, the [released counts](https://osf.io/download/2rkz7/) and the Table S3 workbook in that order. It verifies each file's digest, locates repeated comparisons with opposite registration labels, and recovers the Peters signs. It reads the two workbooks with openpyxl. The trial identity check above requires going back to the sources.

We matched Table S3 indices to the 277 distinct MAIDs in numeric order. From 5,834 entries, two report more events than participants (4227 and 7646) and two report events in everyone in both arms (2937 and 6536). We omitted those four from the regressions. For a single zero cell we added 0.5 to all four cells for the log odds ratio. The Peters weight uses the unadjusted total event count E and sample size N, giving E(N−E)/N.

Independent R and Python fits recovered 552 of 554 two-sided probabilities within 0.000001. Both exceptions are at index 23. Excluding study 722 reproduces both values, but the reason for the difference is unknown. Keeping every usable entry gives the same five decision changes. The Egger one-sided value at index 15 equals its two-sided value, with no change of decision.

The [general check](direction.py) assumes a symmetric continuous reference distribution. For a cutoff no greater than 0.5, [`fixedTail`](../lean/DirectionalTest.lean#L13) proves that a lower-tail flag requires a negative sign and a two-sided probability below twice the cutoff. [`otherSignChangesDecision`](../lean/DirectionalTest.lean#L18) proves exactly when switching tails on a second sign changes that decision. Lean checks the arithmetic given the signs and probabilities. It cannot establish the clinical direction or validity of the inputs.

Two AI systems reviewed the discrepancies separately. The second received the regression signs with the published probabilities. The R and Python fits checked those signs against the counts. No human review has been recorded. These two selected studies give no estimate of how often either problem occurs.
