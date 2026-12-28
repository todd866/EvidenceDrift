# A retracted trial supplied 14% of the weight

A [November 2026 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13815579/) reported an increase in HOMA-IR, a measure of insulin resistance, after use of combined contraceptives containing drospirenone in women with polycystic ovary syndrome. Remove the two age groups contributed by one retracted trial and the estimate stays positive, but its 95% confidence interval includes zero.

| Drospirenone subgroup | Rows | Standardised change (95% CI) | Two-sided p |
|---|---:|---:|---:|
| Supplementary Figure 2 | 14 | 0.961 (0.156, 1.765) | .019 |
| Reconstructed from rounded rows | 14 | 0.961 (0.157, 1.765) | .019 |
| Re-estimated without reference 67 | 12 | 0.693 (−0.144, 1.531) | .105 |

This is a within-group change from baseline. It cannot tell a patient how the same outcome would have changed on a different contraceptive or without treatment. We have not established a change in the review's overall conclusion, a prescribing recommendation or a clinical outcome.

## From the notice to the plotted rows

The [February 2026 retraction](https://www.europeanreview.org/article/37681) of [the 2021 trial](https://www.europeanreview.org/wp/wp-content/uploads/7476-7485.pdf#page=3) addresses study design, randomisation and analysis. The authors disagreed. The [notice in PubMed](https://pubmed.ncbi.nlm.nih.gov/41773614/) identifies the original. The review records receipt on 19 May, acceptance on 22 October and online publication on 18 November 2026. We cannot date the reviewers' data extraction from those dates.

Reference 67 and Table 1 identify the oral-contraceptive arm. The two rows cover **21 participants aged 13–16 and 19 aged 17–19**. The ages separate the groups. Treating these as duplicate patients would be an error. In the [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC13815579.1/mmc1.docx), Figure 2, middle panel labelled DRSP, rows four and five give changes of 2.000 and 3.000 and weights of 7.30% and 7.06%. Removing the whole report therefore removes 14.36% of the printed weight. The sensitivity analysis described in the review for lower-quality studies lists other references.

## How dependent is that finding on reconstruction?

The [calculation](pcos_homa.py) takes the 14 printed intervals as normal 95% intervals. It recovers each standard error from its width, estimates between-row variance by the DerSimonian–Laird method and combines rows as independent under random effects. Every inferred weight is within 0.006 percentage points of the printed value. Q is 345.13 against 345.20 in the plot. The lower confidence limit differs by 0.001 after rounding. The text gives p = .043 and between-study variance 1.321. The displayed rows give p = .019 and variance 2.161 under this reconstruction.

* Keeping the relative printed weights after exclusion gives 0.704. Re-estimating heterogeneity gives 0.693.
* Allowing every effect and interval endpoint to vary independently by half a unit in its last printed decimal gives a conservative numerical range for the lower limit of 0.131 to 0.182 before removal and −0.167 to −0.121 after. This checks decimal rounding under the model. It is a floating-point calculation.
* Omitting one row at a time moves the interval across zero in three of 14 runs, including two outside reference 67. Heterogeneity is very high (I² about 96% before and after removing the trial). The subgroup was fragile for several reasons.

This checks the published synthesis. It does not validate how each trial's measurements were converted into standardised changes or supply missing correlations between baseline and follow-up.

## Which papers we checked

On 28 December 2026 UTC we followed PubMed links from [940 retracted health science articles](notice_types.md). The [collector](cited_trials.py) preserves empty results, separates notices and checks the citing reference identifiers where available.

| Step | Count |
|---|---:|
| Original articles with no incoming links returned | 116 |
| Incoming links across all originals | 12,433 |
| Links from the article's own notice | 195 |
| Distinct citing records after removing those links | 12,006 |
| Other notice records set aside | 83 |
| Records indexed as systematic reviews, meta-analyses or guidelines | 310 |
| Additional candidates from titles | 121 |
| Distinct candidates | 431 |
| Links from those candidates to 239 retracted articles | 447 |

Fifteen candidates linked to more than one retracted article. We selected the [obstetric review](uterotonics.md) from that group and checked its published reply. We selected the PCOS case while following papers whose notices were hard to retrieve through Crossref. PubMed returned the PCOS review as a citing record where our Europe PMC citation query did not. The two citation services each returned 14 citing records for the original trial.

These are deliberately selected examples. A citation can discuss a retraction, report an exclusion or predate the notice. The search cannot estimate an error rate or the number of guidelines affected. The two reviews and one reply sit outside the numbered lists on the front page.

Two AI systems checked the central comparisons. One read the full texts, plots and source records. A second independently assessed supplied extracts and aggregate transcriptions and calculated the PCOS sensitivity result. Separate AI readers checked the figures. The checks share inputs and no human review is recorded.
