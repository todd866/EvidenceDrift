# How nine trials passed a ten-trial minimum

A [2024 study of publication bias in drug safety research](https://link.springer.com/article/10.1186/s12916-024-03707-2) required each review to have at least one meta-analysis with ten trials. Its Results say all 277 analyses met the minimum. Its [code](https://osf.io/download/yqpwu/) counts the rows for each outcome. One trial can provide several rows.

The [cariprazine review](https://pubmed.ncbi.nlm.nih.gov/27550371/) included **nine randomised trials in total**. Four outcomes from it passed the later screen. Two produced statistically significant signals in the later study's one-sided Peters test, which asks whether smaller studies report less harm.

## Where the extra observations came from

Consider patients stopping treatment because of adverse events. [One trial, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4736298/#T3), reports 12 of 127 people stopping on a lower dose, 10 of 133 on a higher dose and 19 of 129 on placebo. The [released analysis file](https://osf.io/download/2rkz7/) has a row for each dose. Both compare with the same 19 of 129 on placebo. The comparisons answer different dose questions, but they share one randomisation and one group of controls.

Across all 18 comparisons, the placebo denominators sum to 2,872. Counting each control group once gives 1,424. Add the 2,900 people in the active arms and the total is **4,324**, exactly the original review’s sample. The [review's main analysis](https://hub.hku.hk/bitstream/10722/241622/1/Content.pdf#page=12) combined the active doses. Doing that recovers its risk ratio for discontinuation, **1.13 (95% CI 0.77–1.66)**.

## What happens to the two signals?

The table compares [Supplementary Table S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11515227.1/12916_2024_3707_MOESM1_ESM.xlsx), column H, with the same regression after combining the active arms within each report and counting the placebo group once. We reproduced all four published probabilities directly from the rows.

| Outcome | S3 index / MAID | Comparisons | Trial reports | Published p | Combined p |
|---|---|---:|---:|---:|---:|
| Discontinuation due to adverse events | 204 / 419 | 18 | 9 | 0.00068 | 0.322 |
| Clinically significant weight change | 205 / 420 | 16 | 8 | 0.911 | 0.615 |
| Treatment-emergent akathisia | 206 / 421 | 18 | 9 | 0.0102 | 0.395 |
| Treatment-emergent parkinsonism | 207 / 422 | 16 | 8 | 0.754 | 0.974 |

**Under the ten-trial rule all four would be excluded.** The last column illustrates sensitivity below that threshold. Combining doses changes the comparison, sample sizes and weights as well as the number of independent observations. It cannot establish that publication bias is absent. These p-values concern the behaviour of small studies. They say nothing directly about whether the drug is safe.

The original review distinguishes a rating-scale measure of akathisia from reports of it as an adverse event. For the scale outcome it reports a risk ratio of 3.36. Combining the later file's rows gives 2.71. We have not reconciled those counts. The sample size and risk ratio checks above apply specifically to discontinuation.

## How often does the distinction matter?

We screened all 5,834 rows in the released file. Each row without a single exact NCT identifier counts separately. For each meta-analysis we asked whether at least ten distinct groups remain. We then asked whether **any** analysis in each review still meets that threshold.

| Group comparisons within an outcome by | Analyses below ten, of 277 | Review IDs with no analysis reaching ten, of 102 |
|---|---:|---:|
| Same registry, citation, drugs, durations and control counts, all fields present | **32** | **6** |
| Same fields, allowing identical missing values outside the registry ID | 37 | 7 |
| Same registry alone | 61 | 13 |

The first screen changes the count in 134 analyses. Seven of the 32 below ten had a one-sided Peters flag in the paper. Excluding just those 32 leaves 38 flags among 245 analyses under the published tail choices. This is a sensitivity calculation. Registries can contain separate cohorts, some identifiers are wrong and some shared controls will evade all three screens. The file has 102 distinct review IDs. The text reports 101 reviews. We have kept the ID count separate from the number of distinct publications.

Cariprazine has independent confirmation from the source review. The other matches remain candidates for source checks. These figures describe one selected research dataset.

## Evidence and checks

The [file checker](check_direction.py) links the original [SMART workbook](https://osf.io/download/whqd4/), [analysis counts](https://osf.io/download/2rkz7/) and [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC11515227.1/12916_2024_3707_MOESM1_ESM.xlsx) by their file hashes. The [grouping code](trial_units.py) keeps review eligibility separate from outcome eligibility. It combines doses only in the four specified reconstructions. The risk-ratio check uses a Mantel–Haenszel estimate for the heterogeneity calculation and DerSimonian–Laird random effects. [Cochrane Handbook, chapter 23](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23) explains why shared groups matter.

Two AI systems checked the cariprazine comparison separately. Independent R and Python calculations agreed on the four regressions after combining doses. No human review has been recorded. A [separate audit of the direction of testing](trial_checks.md) found five changed decisions elsewhere in the same study. None of those five was a cariprazine outcome.
