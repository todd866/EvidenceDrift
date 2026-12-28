# When 15.49% appears as zero

A [review of mental health after COVID-19](https://www.mdpi.com/1660-4601/22/6/867) reports anxiety or depression in **15.49% of 273,618 people** in one cohort. The [forest plot](https://pmc-oa-opendata.s3.amazonaws.com/PMC12192635.1/ijerph-22-00867-g002.jpg) gives that cohort the largest weight and displays **0.00 [0.00, 0.00]**.

Divide the percentage number 15.49 by the sample size as though it were a count. That gives 0.0000566. Apply the same calculation across Figure 2 and **all nine plotted values, all 18 confidence limits and all nine weights match** at the precision shown.

| Table 2 reference | Sample size | Reported percentage | Figure 2 proportion | Percentage number divided by sample size |
|---|---:|---:|---:|---:|
| 21 | 134 | 47.8% | 0.36 | 0.35672 |
| 22 | 1,733 | 23% | 0.01 | 0.01327 |
| 23 | 402 | 42% | 0.10 | 0.10448 |
| 24 | 1,276 | 26% | 0.02 | 0.02038 |
| 25 | 273,618 | 15.49% | 0.00 | 0.00006 |
| 26 | 100 | 34% | 0.34 | 0.34000 |
| 27 | 646 | 7.1% | 0.01 | 0.01099 |
| 28 | 377 | 18.8% | 0.05 | 0.04987 |
| 29 | 100 | 33% | 0.33 | 0.33000 |

Only the two studies of 100 people preserve their proportions. The larger the sample, the more this calculation reduces a given percentage. The Lean proofs [`invisible`](../lean/PercentageUnit.lean#L6) and [`attenuated`](../lean/PercentageUnit.lean#L14) establish the arithmetic for positive values before rounding.

The [reconstruction](percentage_plot.py) uses normal limits on the proportion scale, binomial sampling variances and inverse-variance random effects with restricted maximum likelihood. It gives **13% (3–23%)**, exactly the rounded figure. The abstract and the paragraph describing the figure give **15.3% (10.8–20.2%)**. The same model using the table numbers as percentages gives **27% (19–36%)**. That last number isolates the unit change. The rows mix anxiety alone with anxiety or depression, different follow-up times and potentially overlapping cohorts. It would be unsafe to offer 27% as a clinical estimate.

The plot cannot uniquely recover the inputs. For reference 24, using 23% at six months instead of 26% at twelve months still matches every printed cell under the count rule. Rounding all nine percentage numbers to whole counts also works. The original analysis script would distinguish these possibilities. Reference 30 appears in the table but has no row in the plot.

## A retraction between search and submission

A [second review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12143191/) asked how many people still had at least one symptom three years after infection. Its search ended on 20 July 2024. One of four studies in the analysis was [retracted in November](https://pubmed.ncbi.nlm.nih.gov/39551259/) because of [a denominator error](https://www.sciencedirect.com/science/article/pii/S1341321X24000448?via%3Dihub). The journal received the review on 7 February 2025 and published it in June. Its [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC12143191.1/PMC12143191.1.pdf) marks reference 8 as retracted on page 13 and includes it in Figure 2a on page 5.

* Table 1 gives 407 participants. Table 2 on page 11 gives **4 of 70** at three years. Figure 2a uses **23 of 407**.
* Both fractions round to 5.7%. [`two_denominators`](../lean/PercentageUnit.lean#L22) shows that the two counts are forced by the respective denominators and that rounded percentage. The published notice does not establish which denominator failed. Neither row is a verified correction.
* The plot gives 182/1,594, 23/407, 33/111 and 728/1,358. Removing the second contribution changes the crude fraction from 966/3,470 to 943/3,063. The random-effects analysis gives a different result because it models between-study variation.

| Inputs to a binomial model with normally distributed study logits | Pooled proportion | 95% interval | Between-study variance |
|---|---:|---:|---:|
| Figure 2a as plotted | 19.87% | 7.53–43.03% | 1.2677 |
| Omit the retracted study | 28.41% | 12.40–52.66% | 0.8128 |
| Use 4/70 instead, for comparison only | 20.49% | 7.86–43.77% | 1.2019 |

The [numerical fit](three_years.py) reproduces both printed panels' estimates, intervals and between-study variances to the precision shown. The methods describe a one-stage model without specifying every setting. Leaving out each study in plot order gives 23.62%, 28.41%, 17.24% and 12.79%. All four studies matter. The review reports very high heterogeneity. Omitting one source does not settle the population prevalence.

One other row needs source data. Figure 2a and Table 2 give 33/111 (29.7%) for reference 10. Its [primary abstract](https://pubmed.ncbi.nlm.nih.gov/38572864/) describes 613 people followed at three years and reports 39.80% with at least one symptom. We have not established the basis of the 111-person subset.

## What happened in the wider screen?

We screened 8,035 review records for tables reporting percentages alongside potential prevalence plots. Of 1,060 candidate graphics in 429 reviews, 1,057 returned text from optical character recognition. Only 343 graphics in 155 reviews gave at least three distinct two-decimal triples of estimate and limits and at least three table rows with candidate denominators and percentages.

Allowing a percentage from any column of the row to stand for events yielded 32 graphics in 16 reviews with three or more numerical matches. Requiring a shared word between the first two cells and the figure's study label reduced this to three reviews. Shifting those labels by one eligible row left zero at that threshold. This is a check on linkage, with no random sampling or claim of a calibrated error rate.

**Two of the three were false alarms.** In a [kidney injury review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7723763/), one row reports 7.4% with diabetes and 6 kidney injuries among 1,099 people. Either 7.4 or 6 divided by 1,099 reproduces the plotted 0.01 (0.00–0.01) under a simple normal approximation. The [plot](https://pmc-oa-opendata.s3.amazonaws.com/PMC7723763.1/gr1_lrg.jpg) explicitly uses 6. The other review's [arrhythmia table](https://www.frontiersin.org/journals/cardiovascular-medicine/articles/10.3389/fcvm.2021.795750/full) likewise supplies event counts that explain the [plotted results](https://pmc-oa-opendata.s3.amazonaws.com/PMC8814312.1/fcvm-08-795750-g0002.jpg). All seven flagged rows across those two reviews match the relevant event counts in the [control checks](../tests/test_unit_controls.py).

Only the already known mental health plot survived this check. Rounding, other interval models, image quality, missing labels and tables without explicit percent signs all limit detection. The result cannot estimate the frequency of unit errors. The [follow-up](followup.md) traces the conflicting summary into a national evidence assessment.

## A citation can point to the wrong study

The [brain-imaging review](https://academic.oup.com/braincomms/article/7/5/fcaf315/8242808) lists 15 people with chronic fatigue syndrome and 13 controls performing a reading task. Its [reference 68](https://pubmed.ncbi.nlm.nih.gov/26310381/) is a study of reward processing in children with a different diagnosis. It was [retracted in 2023](https://pubmed.ncbi.nlm.nih.gov/37802696/). A [different paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC4589845/) matches the task and both group sizes. A miscitation could explain the row. The published tables alone cannot establish which brain coordinates were used.

There is a separate counting problem. Table 1 lists 29 rows totalling 1,478 people. Table 2 lists 18 totalling 963. Even giving every row a separate sample, that is **2,441**, against **2,603** in Results and **2,661** in Discussion. Counting the 33 participants of reference 55 once gives 2,408 across 46 citations. This is a sum by reference. Participant identities and overlap are unknown. The [table checker](fatigue_counts.py) includes both patient groups in reference 76 and counts the two subgroups of 49 only once in reference 86. A [2026 correction](https://doi.org/10.1093/braincomms/fcag194) changes the Figure 4 caption and leaves the headcounts unresolved.

## Where the initial screen would have misled us

Another [review](https://doi.org/10.3389/fpubh.2026.1911482) cites an older article that was [retracted and republished](https://pubmed.ncbi.nlm.nih.gov/37307841/). Its [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC13521914.1/Table_1.docx), row EF24, identifies both publication years and records the fatigue odds ratio of **2.75** in the [replacement](https://pmc.ncbi.nlm.nih.gov/articles/PMC10258565/). It explicitly keeps this estimate out of the pooled analysis. Following the outdated citation alone would have missed that distinction.

## How we found these cases

We screened 1,154 cached COVID-related reviews indexed to 2025 or 2026 for references to papers in the [January 2025 PMDB retraction links](https://zenodo.org/records/14616021) or the [December 2024 Retraction Watch file](https://gitlab.com/crossref/retraction-watch-data/-/tree/7ea070f9a42a41e6eaebad25345659521d5ee9ce). We found 27 reviews with an identifier match and five with a link in a table row. One of those five appeared online in December 2024. We discuss the four with later publication dates. This is a targeted search of an available collection. It cannot estimate how often reviews go wrong. The numerical problems were discovered during reading and need not arise from the linked retractions.

Two AI systems checked the three reporting conflicts. The second received selected source text and transcribed figure values without the first verdict. It did not independently read the image pixels. We separately checked the figures against the PDFs or published images and checked for corrections. The comparison with the replacement study is a source check. No human reviewer has signed off.

The [table-link checker](notice_rows.py) keeps bibliography, table and row matches separate. It returns conflicting identifiers for inspection. A generic match cannot tell whether the review adopted, rejected or corrected an earlier result.
