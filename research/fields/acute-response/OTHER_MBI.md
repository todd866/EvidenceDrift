# What does the average of ten different mindfulness programmes tell us?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOTHER_MBI.md). Please use public evidence only.

[Alkan et al. (2025)](https://doi.org/10.1016/j.psychres.2025.116473) report a benefit for the ten interventions left in their “other” category after separating ACT, DBT and MBCT. Two comparisons dominate the result. One tests a day hospital programme against waiting with a medical consultation. The other tests brief mindfulness training against psychoeducation and rest. A clinician choosing a programme cannot tell from this average how much benefit comes from mindfulness itself.

This audit concerns only the residual group in [supplementary Figure S4](https://ars.els-cdn.com/content/image/1-s2.0-S0165178125001210-mmc1.docx). The authors acknowledge the differences between the interventions. The supplement's single-study omission figures S8–S10 cover the three named categories. We ran that check for the residual group.

## Reconstructing the published result

Positive g favours intervention. We transcribed ten effect estimates and their standard errors from the forest plot, then re-estimated between-study variance for every fit. DerSimonian–Laird with a normal interval matches the figure at displayed precision. This identifies a compatible calculation without access to the authors' analysis files.

| Inputs | g | 95% interval | Two-sided p | Heterogeneity Q |
|---|---:|---:|---:|---:|
| Published Figure S4 | .410 | .035 to .784 | .032 | — |
| Reconstructed | .410 | .035 to .784 | .032 | 59.21 |
| Omit GetWell | .311 | −.053 to .675 | .094 | 45.17 |
| Omit day hospital | .260 | .006 to .515 | .045 | 21.09 |
| Omit both | .128 | −.032 to .289 | .116 | 1.35 |

Two of ten single omissions and 22 of 45 paired omissions give p ≥ .05 using rounded inputs. One single omission is extremely close (.05024). The two rows we focus on give the smallest pooled estimate among all pairs removed. This is a post hoc influence analysis. Selecting the most influential pair makes the drop look especially large. The eight remaining studies do not constitute a preferred estimate.

**Rounding check.** Allow each printed g and SE to vary independently by ±.0005. Exact rational interval bounds put the all-study z above 2.05 and the no-GetWell z below 1.75. The threshold crossing survives those rounding errors under this model. With all trials retained, restricted maximum likelihood gives g = .410, p = .029 using normal inference. Modified Knapp–Hartung inference gives p = .057 with that variance estimator and .061 with DerSimonian–Laird. The choice of uncertainty calculation matters.

## What was being compared?

**Day hospital, g = 1.651.** The [original trial](https://doi.org/10.1007/s12671-019-01233-4) describes its comparator as a waitlist with a psychopharmacological consultation and an individual treatment recommendation. The intervention includes multiple daily modules and individual psychotherapy over eight weeks. The [review, section 2.2](https://arodes.hes-so.ch/record/15876/files/AlkanEtal_2025_Effectiveness.pdf) excludes passive waiting lists and accepts active pharmacological care. This hybrid comparator is a genuine boundary case. Coding it as active cannot equalize contact time, structure or access to the hospital.

**GetWell, g = 1.314.** Figure S4 contains one clinical report. We found no second EEG row there. [The earlier audit](GETWELL.md) found incompatible control dispersions under explicit nesting assumptions. A [clinical corrigendum](https://pubmed.ncbi.nlm.nih.gov/36435149/) may address that discrepancy. Its full text remains unverified. The Figure S4 effect differs from the endpoint-only Metapsy estimate. The review specifies a pre-post correlation of .5.

To test whether a larger control SD alone could explain the threshold crossing, we held the printed SE fixed and standardized the published difference in changes by pooled post-treatment SD. This illustrative convention gives g = 1.313 at SD 6.1, close to Figure S4. Replacing 6.1 with 7.366 (the conditional lower bound from the earlier audit) gives pooled g = .398, p = .032. At 9.0 the pool gives g = .384, p = .033. These scenarios neither reconstruct the full covariance calculation nor identify the true SD. The omission result **does not show that the disputed SD produced the significance**.

## Scope of the citation search

We found no common citing record in the retrieved Europe PMC citation lists for PMIDs 28975567 and 29078199 (14 and 16 records), or in the OpenAlex results for W2761836650 and W2764122751 (44 and 46 returned, fewer than the displayed citation totals). These lists miss some sources and do not capture every secondary database reuse. The [2022 rumination review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9737922/) lists GetWell in Table 1 but does not include it in its depression forest plot, Figure 7. A citation alone does not prove an estimate was pooled.

[Reproduction code](other_mbi.py) checks hashes of the publisher supplement and its embedded plot, then evaluates the manual transcription with Python, SciPy and curl. The rounding bounds use Q as a weighted sum of pairwise squared differences and bracket the DerSimonian–Laird variance before bounding the pooled statistic. They do not cover transcription mistakes or alternative models.
