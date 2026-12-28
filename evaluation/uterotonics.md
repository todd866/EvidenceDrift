# How many women had a side effect?

[Figure 9 of the review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12334512/#Fig9) compares carbetocin with oxytocin after caesarean delivery. It gives a pooled odds ratio of **0.58** (95% CI 0.41 to 0.82). The same published counts fit a population in which fewer women in the carbetocin group had symptoms, and one in which **more** did.

A [published letter](https://doi.org/10.1007/s00404-025-08237-7) already asked why the side-effect analysis was larger than the review. The [reply](https://pmc.ncbi.nlm.nih.gov/articles/PMC12799731/) explains the figure as a cumulative sample and denies repeat counting within a pooled result. We checked the individual pools, the line combining them and the populations the reply describes.

| What the number counts | Total |
|---|---:|
| All 14 trials in Table 1, including a third arm of 151 | 3,068 |
| Eight trials in the haemorrhage incidence plot, Figure 5 (919 + 868) | 1,787 |
| Six trials contributing symptoms (120 + 104 + 180 + 380 + 120 + 220) | 1,124 |
| Nausea, headache, pain, fever and hypotension entries (1,124 + 1,004 + 344 + 680 + 500) | 3,652 |

The reply assigns 3,068 to haemorrhage incidence. That conflicts with Figure 5. Within each symptom we found no repeated trial. Across the 19 rows, each of the six trials contributes two to four times. Treating the rows as independent reproduces the overall odds ratio, confidence limits and heterogeneity statistic (Q = 36.62). That agreement cannot establish how the investigators implemented the analysis. Correlations between symptoms matter for its uncertainty.

## What the margins still tell us

Suppose a trial reports 20 women with nausea and 15 with headache out of 50. If all 15 also had nausea, 20 women had either. If none did, the count is 35. With binary events on the same people in each arm, the smallest union is the largest count and the largest is the smaller of the arm size and the sum. Apply these limits **within each trial** before adding across disjoint trials.

| Outcome and eligible trials | Carbetocin | Comparator | People per arm |
|---|---:|---:|---:|
| At least one of the symptoms each trial listed, six trials | 132–194 | 145–275 | 562 |
| Nausea or headache, five trials reporting both | 89–108 | 112–179 | 502 |
| Same two symptoms without retracted reference 19 | 66–82 | 82–126 | 412 |
| Also omit reference 20 with its combination comparator | 52–66 | 65–105 | 222 |

The first row permits a crude risk difference from **−25.44 to +8.72 percentage points**. The symptom list varies by trial. In the second row at least four fewer women in the carbetocin group had nausea or headache under every allocation consistent with the counts. In the third a tie fits. In the fourth a one-person reversal fits. These are possible sample counts, with no sampling uncertainty added. A person with any symptom and an average across symptom-specific odds ratios answer different questions. Neither calculation establishes an individual treatment effect.

The Lean proof [`sharp`](../lean/AdverseUnion.lean#L22) constructs overlaps for every admissible count. [`arms`](../lean/AdverseUnion.lean#L64) combines disjoint arms and [`either_order`](../lean/AdverseUnion.lean#L97) proves both orderings for the six pairs of arms in the first row. The [calculation](uterotonics.py) supplies the restricted comparisons. Whether patients were followed for each symptom and whether the counts refer to distinct people within a symptom remain empirical assumptions.

## How much depended on a trial retracted later?

Reference 19 was [retracted in 2026](https://doi.org/10.1080/14767058.2026.2667973), after the 2025 review. Reference 20 had an [expression of concern](https://doi.org/10.1007/s00404-024-07634-8) and used a combination comparator. We kept it for the first comparison below. Reference 12 is [another retracted paper](https://pubmed.ncbi.nlm.nih.gov/27268381/). It contributed no plotted row.

| Outcome | Reconstructed plot (95% CI) | Without reference 19 (95% CI) |
|---|---:|---:|
| Blood loss, mean difference | −111.07 (−189.34, −32.80) | −95.46 (−176.07, −14.85) |
| Haemoglobin change, mean difference | 0.37 (0.04, 0.71) | 0.31 (−0.03, 0.66) |
| Haemorrhage, odds ratio | 0.52 (0.36, 0.77) | 0.57 (0.38, 0.84) |
| Additional uterotonics, odds ratio | 0.17 (0.07, 0.37) | 0.24 (0.12, 0.48) |
| Transfusion, odds ratio | 0.27 (0.12, 0.57) | 0.35 (0.18, 0.67) |
| Further interventions, odds ratio | 0.67 (0.28, 1.60) | Unchanged, no row |
| Combined symptom entries, odds ratio | 0.58 (0.41, 0.82) | 0.61 (0.44, 0.85) |

The haemorrhage result survives. The reply also describes risk ratios of 0.68 and 0.70 with and without reference 20. Figure 5 contains no row for that study, so we cannot reproduce that comparison from this figure.

**Haemoglobin is sensitive to two other choices.** Table 1 and [reference 23](https://pubmed.ncbi.nlm.nih.gov/26665571/) give 130 and 60 participants. Figure 4 uses 130 and 130, adding 70 controls. In [reference 28, Table II](https://www.banglajol.info/index.php/BJOG/article/download/58786/40655#page=4), haemoglobin falls from 10.7 to 10.2 and 10.9 to 10.0. Figure 4 uses positive magnitudes for these falls and negative changes for the other seven rows.

* As plotted, dropping reference 19 moves p from .027 to .078. Five of the eight single omissions give an interval spanning zero.
* Reversing both signs for reference 28 alone gives 0.46 (0.14, 0.79), matching the magnitude and limits in Table 3. The calculated p is .005. Table 3 gives p < .001. The abstract uses the opposite sign and p = .03.
* Aligning signs and using 60 controls gives 0.465 (0.136, 0.794) in 1,576 people. Without reference 19 it gives 0.416 (0.069, 0.763). Under these assumptions the interval **still excludes zero**. We retained the plotted standard deviations. Baseline and final means cannot recover the variance of individual changes.

The [71 rows](uterotonic_rows.csv) reproduce all seven plot totals, effects, interval endpoints and Q statistics at printed precision. We used inverse-variance random effects with DerSimonian–Laird heterogeneity, centring Q for log odds ratios at the Mantel–Haenszel estimate. For an estimable row with a zero cell we added 0.5 to all four cells. Rows with no events in either arm count towards the displayed sample only.

## Two reviews published on 16 April 2025

Table 2 grades the haemorrhage comparison as high certainty. In a [broader Cochrane review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12002006/) published the same day, six of those eight reports were awaiting classification and two were excluded. None matched the included list by full title.

| Status in the Cochrane supplements | Reference numbers from the narrower review |
|---|---|
| [Included](https://pmc-oa-opendata.s3.amazonaws.com/PMC12002006.1/CD011689-SUP-02-characteristicsOfIncludedStudies.html) | No exact report matches |
| [Excluded](https://pmc-oa-opendata.s3.amazonaws.com/PMC12002006.1/CD011689-SUP-03-characteristicsOfExcludedStudies.html) | 18 quasi-random allocation, 23 non-randomised, 24 route of administration |
| [Awaiting classification](https://pmc-oa-opendata.s3.amazonaws.com/PMC12002006.1/CD011689-SUP-04-characteristicsOfAwaitingStudies.html) | 16, 17, 19, 20, 21, 22, 25, 26, 27, 28 |
| Unmatched | 15 |

Before the later retraction, the Cochrane team recorded a lack of prospective registration and no reply to their query for reference 19. The reviews asked different questions and used different eligibility rules. An unresolved check is not a finding that a study was wrong. Another publication of a trial could also have a different title. Applying this report-level intersection leaves no rows from Figure 5 to pool. It says nothing about the effect in Cochrane's wider set of trials.

The [matching code](uterotonic_sources.py) checks the [review XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12334512/fullTextXML) and the three supplement editions by digest. It compares whole normalised title fields. Two labels for reference 18 count once. A longer, different title containing the title of reference 28 does not count.

[How we selected these cases](pcos_homa.md#which-papers-we-checked) explains the citation search and the two AI checks. We have no evidence of a guideline change.
