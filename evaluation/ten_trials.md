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

The original review distinguishes a rating-scale measure of akathisia from reports of it as an adverse event. Recalculating the two forest plots gives risk ratios of 3.36 and 3.92 respectively. Combining the later file’s rows gives 2.71. Only three of nine combined comparisons match all four cells in the scale plot. One matches the adverse-event plot. [A trial with a different definition on each arm](endpoint_pairs.md#when-each-arm-answers-a-different-question) explains part of the gap.

## How much freedom is there in counting doses?

For discontinuation all nine recombined tables match the original plot. Five trials have two active doses and two have three. The other two have one. Two doses can be kept apart or combined. Three doses can be grouped five ways. This gives **800** distinct partitions of the active arms, with every active patient counted once.

We applied the same regression to each partition, reusing the entire placebo group for each block as in the released file. Only the fully combined layout uses each control once. This exercise measures sensitivity to how a table is arranged. Splitting doses and treating them as independent ignores covariance. It also changes the question from an overall treatment comparison to a set of dose comparisons.

| Comparison rows | Layouts | One-sided Peters p below 0.10 |
|---:|---:|---:|
| 9 | 1 | 0 |
| 10 | 11 | 1 |
| 14 | 206 | 131 |
| 17 | 11 | 11 |
| 18 | 1 | 1 |
| All sizes, 9–18 | 800 | 474 |

The [enumeration](dose_partitions.py) uses every partition once. The frequency 474/800 does not estimate how often researchers make a choice. All layouts still have just nine trials.

We also [simulated](shared_control.py) the actual arm sizes under no treatment effect, with complete reporting. The active event draws stayed the same within each paired simulation. One calculation reused each trial’s placebo draw. The other gave each dose an independently drawn placebo group of the same size, which would require additional patients. That isolates the effect of sharing controls on this regression while retaining 18 rows.

| Assumed risk in both arms | Reused placebo | Independent placebo per dose |
|---|---:|---:|
| One pooled event rate | 30,733/200,000 (15.37%) | 19,754/200,000 (9.88%) |
| A separate pooled rate for each trial | 30,623/200,000 (15.31%) | 19,842/200,000 (9.92%) |

The first difference is 5.49 percentage points with Monte Carlo standard error 0.072 points. Even with shared controls only 911 of 200,000 first-scenario simulations had a p as small as the one observed, versus 129 with independent groups. This post hoc comparison leaves the strength of the observed signal unexplained. Simulated rates depend on this design and the binomial assumptions.

## A second review with fewer than ten trials

A [benralizumab review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6709166/) included eight randomised trials and warned about the limited power to assess publication bias. The later study includes seven outcomes from this review at indices 88–94. Each has 11–15 released comparisons from at most seven trials.

For overall adverse events, [Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC6709166.1/medi-98-e15868-g004.jpg) gives six trial rows. Recombining 13 comparisons recovers every cell and totals of 1,448/2,008 versus 799/1,063. One dose comparison has events in everyone, so only 12 rows enter the published regression. Combining first yields six informative comparisons. The p changes from 0.000039 to 0.00668 and stays below the cutoff. **The failure here is eligibility.** A small p can survive regrouping.

Together the two reviews account for 11 of 277 meta-analyses and three of 45 Peters flags. Removing these eleven alone leaves 42/266. These outcomes overlap the screening figures below. They cannot be subtracted twice.

## How often does the distinction matter?

We screened all 5,834 rows in the released file. Each row without a single exact NCT identifier counts separately. For each meta-analysis we asked whether at least ten distinct groups remain. We then asked whether **any** analysis in each review still meets that threshold.

| Group comparisons within an outcome by | Analyses below ten, of 277 | Review IDs with no analysis reaching ten, of 102 |
|---|---:|---:|
| Same registry, citation, drugs, durations and control counts, all fields present | **32** | **6** |
| Same fields, allowing identical missing values outside the registry ID | 37 | 7 |
| Same registry alone | 61 | 13 |

The first screen changes the count in 134 analyses. Seven of the 32 below ten had a one-sided Peters flag in the paper. Excluding just those 32 leaves 38 flags among 245 analyses under the published tail choices. This is a sensitivity calculation. Registries can contain separate cohorts, some identifiers are wrong and some shared controls will evade all three screens. The file has 102 distinct review IDs. The text reports 101 reviews. We have kept the ID count separate from the number of distinct publications.

The cariprazine and benralizumab reviews supply direct checks on the number of trials. Other matches remain candidates for source checks. These figures describe one selected research dataset.

## Evidence and checks

The [file checker](check_direction.py) links the original [SMART workbook](https://osf.io/download/whqd4/), [analysis counts](https://osf.io/download/2rkz7/) and [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC11515227.1/12916_2024_3707_MOESM1_ESM.xlsx) by their file hashes. The [grouping code](trial_units.py) keeps review eligibility separate from outcome eligibility. It combines doses only in the four specified reconstructions. The risk-ratio check uses a Mantel–Haenszel estimate for the heterogeneity calculation and DerSimonian–Laird random effects. [Cochrane Handbook, chapter 23](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23) explains why shared groups matter.

Two AI systems checked the cariprazine comparison separately. Independent R and Python calculations agreed on the four regressions after combining doses. No human review has been recorded. A [separate audit of the direction of testing](trial_checks.md) found five changed decisions elsewhere in the same study. None of those five was a cariprazine outcome.
