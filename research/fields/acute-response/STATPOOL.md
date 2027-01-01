# Did adding a statin improve survival in advanced cancer?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSTATPOOL.md). Please use public evidence only.

A [2023 systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10473877/) concludes that the overall survival benefit holds irrespective of study design. **Its own three randomised trials do not demonstrate that benefit.** The review's 21 observational rows provide most of the evidence for its overall association. Comparing people who already take a statin with people who do not can answer a different question from randomising an additional drug at treatment initiation.

This review cites the [disputed simvastatin cell study](STATCONTROL.md) for a mechanism. The cell experiment carries zero weight in the survival calculation. The issue here is how the review interprets its human evidence.

## Reconstructing Figure 2

| Overall survival | Published HR (95% CI) | Reconstructed on log scale |
|---|---|---|
| All 24 rows | .74 (.67–.81) | .774 (.708–.845) |
| 21 observational | .73 (.65–.80) | .756 (.688–.831) |
| 3 randomised, 418 participants | .95 (.73–1.16) | .954 (.764–1.191) |

The [checker](statpool.py) uses a manual transcription of the [forest plot](https://pmc-oa-opendata.s3.amazonaws.com/PMC10473877.1/fonc-13-1234713-g002.jpg), checked against [PDF page 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC10473877.1/PMC10473877.1.pdf#page=5). It estimates standard errors from interval widths divided by 3.92 on each scale, uses DerSimonian–Laird between-study variance within each pool and normal intervals. Pooling directly on the HR scale gives .742, .725 and .950 respectively, close to the published values. That proximity cannot identify the original software settings.

The two-sided contrast of independent subgroup estimates gives p ≈ .059 on the log scale. The study-design row of Table 2 displays .001. We cannot reconcile it as this particular test. A difference in subgroup significance does not establish a difference in treatment effects. Neither does failing to detect an interaction establish equal benefits.

## Checks that did and did not move the result

* The 24 displayed weights sum to **98.34%**, including 8.11 percentage points for the trials. Nearest-hundredth rounding can explain at most 0.12 points. [Supplementary Table S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC10473877.1/DataSheet_1.docx) has 24 omission rows. Its Boegemann omission gives .742 with interval .760–.815, which excludes its own estimate. These reporting discrepancies do not explain away the pooled association.
* [STABEN](https://pmc.ncbi.nlm.nih.gov/articles/PMC5929432/) discusses an [earlier prostate series](https://pubmed.ncbi.nlm.nih.gov/28753882/) with related investigators and calendar periods. Patient overlap is unverified. Dropping either estimate yields .794 or .793. Dropping both gives .815 (.748–.887). The mixed-design association survives even this stress test.
* The review cites [Alarfi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7436279/) as reference 32 alongside its trials, but that metastatic breast cancer trial is absent from Figure 2. The review restricts cancer types by screening practice. Including it as a broader sensitivity analysis gives a four-trial HR of .985 (.804–1.207). This is not a comprehensive new search.

## Independent check

An [earlier trial-only review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6301687/) included ten studies with 1,881 people and found overall survival HR .94 (.85–1.04). Its eligibility criteria differ. A further [randomised advanced liver cancer study](https://www.journal-of-hepatology.eu/article/S0168-8278%2819%2930289-2/fulltext) reported HR 1.00 for adding pravastatin to sorafenib.

The evidence supports a survival association in selected observational populations. It leaves open smaller treatment benefits or harms and effects in specific cancers. The 2023 authors propose further trials. This audit does not establish a change to clinical guidance or address statins prescribed for cardiovascular indications.
