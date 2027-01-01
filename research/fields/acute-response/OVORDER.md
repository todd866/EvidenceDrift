# Why does the same ovarian cancer score yield AUC 0.50 or 0.98?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOVORDER.md). Please use public evidence only.

[Chowdhury et al., Cell, Figures S3I–J](https://pmc.ncbi.nlm.nih.gov/articles/PMC10414761/) report validation AUC 0.98 for a model combining clinical, genetic and protein information. **Joining the released scores to outcomes by the sample names supplied gives 0.50. Keeping the scores in place and using the clinical sheet's row order gives 0.978.** The pattern suggests a possible labelling error during export. It does not establish which ordering the fitted analysis used.

## Two ways of connecting the same 19 rows

The [prediction workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10414761.1/NIHMS1918576-supplement-MMC4.xlsx) has 19 rows on FFPE_valid_genomic_protein. Every Samples entry matches a label in FFPE_Pilot_clinical in [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10414761.1/NIHMS1918576-supplement-MMC1.xlsx). The joint sheet lists names alphabetically. The clinical and protein-only sheets agree with each other on a different order after restricting to those 19 people.

We first joined by exact label. As a diagnostic we then assigned each score row the identity in the corresponding position in the restricted clinical sheet. Only two identities stay in place. Ten of the 19 outcome assignments change. Both arrangements have ten refractory and nine sensitive patients.

| Check | Exact label | Clinical order |
|---|---:|---:|
| Joint score, correctly ranked pairs | 45/90 | 88/90 |
| Joint AUC | .500 | .978 |
| Refractory cases detected before the first false positive | 1/10 | 8/10 |
| Spearman correlation with protein-only score | .126 | .960 |
| Clinical + BRCA + chr17 LOH AUC | .400 | .661 |

The rank correlation check uses a second score column without using the response labels. The two models share inputs, so this is a consistency check. It cannot authenticate identities. Neither ordering should be used for individual predictions without an authoritative crosswalk.

## Does changing the order reconcile the tests?

Only partly. The Comparison of ROCs sheet lists three DeLong comparisons per cohort. In discovery all three entries match half the usual two-sided paired p value after rounding. We applied the same convention to validation to check numerical agreement.

| Validation comparison | Workbook | Clinical order, half of two-sided p |
|---|---:|---:|
| Clinical + BRCA versus adding LOH | .171 | .17103 |
| Clinical + BRCA versus joint | .008566 | .002762 |
| Clinical + BRCA + LOH versus joint | .01595 | .010077 |

With distinct joint scores, rounding to .98 requires 88 concordant pairs. The [checker](ovorder.py) examines all 92,378 assignments of ten refractory outcomes to 19 rows. Exactly two produce 88 pairs. **Neither reproduces all three comparisons** with the released columns held together and the same paired calculation. A different score version, separate column permutations or another test implementation remain possible. Halving is a numerical diagnostic and does not establish a prespecified directional hypothesis.

For discovery the label join gives joint AUC .846 versus .87 reported. For adding proteins to the LOH model, the paired two-sided p is .07573. Its half, .03786, matches the workbook. The methods mention DeLong but we could not establish the intended tail from that passage.

## Scope

This is a different model from the [64-protein frozen-cohort audit](OVSCORES.md). The checker uses those same pinned workbooks, cross-checks pair counts against the Mann–Whitney statistic and computes the paired variance from row and column means of the differences in concordance. These are fixed-score calculations. They do not incorporate uncertainty from model selection or refitting.

The most informative correction would be a regenerated sheet linking each score to its specimen at prediction time, together with the exact ROC inputs and test options. The released label join alone gives a misleading impression of what the model may have achieved.
