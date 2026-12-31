# How many trials supplied the eight depression estimates?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMI_UNITS.md). Please use public evidence only.

[Wan Figure 2B](https://doi.org/10.1186/s12888-025-06843-y) has eight rows. Four rows carrying **49.54%** of the weight come from two trial populations. A fifth is an observational registry. Even granting the unresolved Vasiuk row its own trial, the panel represents at most **five** distinct randomized parent trials. Four are identifiable. That ceiling counts care strategies as trials too. It says nothing about whether the particular comparison extracted from each was randomized.

## Where participants recur

* **Strik 2000 and 2006** carry 12.06% and 11.58%. The [Cochrane review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7389312/) lists both under Strik 2000 in its included-study references. The [first paper](https://pubmed.ncbi.nlm.nih.gov/11138997/) describes the antidepressant trial and the [second](https://pubmed.ncbi.nlm.nih.gov/26991975/) reports cognitive testing at nine weeks. In [Wan supplement 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC12020291.1/12888_2025_6843_MOESM3_ESM.xlsx) all twelve cells following author and year match across the two rows, including missing-value markers. Both report 27 per arm, the same age means and SDs, and 21 versus 17 men. Figure 2A prints identical baseline estimates. Figure 2B gives −0.39 versus −2.00. A common trial can have different outcomes or times. The extraction needs to identify which each represents.
* **Van Melle and Zuidersma** carry 12.95% each. The [follow-up](https://pure.rug.nl/ws/files/6789528/Zuidersma_2013_J_Psychosom_Res.pdf) explicitly links its sample to the [earlier MIND-IT study](https://doi.org/10.1192/bjp.bp.106.028647). The supplement uses 209 versus 122 for the earlier allocation, but 168 versus 143 for the follow-up. The latter match the treatment-status analysis, including placebo recipients in the larger group. The randomized follow-up contrast was 208 versus 122. The rounded interval width cannot distinguish those denominators. We cannot tell which generated the plotted symptom estimate.
* **Other rows.** [Smolderen](https://pmc.ncbi.nlm.nih.gov/articles/PMC5796757/) is a registry. [Berkman](https://jamanetwork.com/journals/jama/fullarticle/196763) and [Glassman](https://pubmed.ncbi.nlm.nih.gov/12169073/) represent ENRICHD and SADHART respectively. We could not verify the Vasiuk source in the [earlier extraction audit](WAN_PATH.md).

## Does repeated inclusion explain the large benefit?

No. Selecting one row per pair makes the estimated benefit larger in every combination. Here are all four choices using the published inputs and refitting the random-effects model. The first numeric column leaves the other four rows unchanged. The last two columns also exclude the registry and unresolved Vasiuk row, then vary the Glassman extraction. Negative values favour treatment.

| MIND-IT report | Strik report | Six rows | Four rows, Wan Glassman | Four rows, alternate Glassman |
|---|---|---:|---:|---:|
| Van Melle | 2000 | −1.101 | −0.846 | −0.172 (−0.421 to 0.077) |
| Van Melle | 2006 | −1.359 | −1.229 | −0.431 (−0.823 to −0.039) |
| Zuidersma | 2000 | −1.075 | −0.806 | −0.132 (−0.448 to 0.184) |
| Zuidersma | 2006 | −1.333 | −1.190 | −0.413 (−0.854 to 0.028) |

Against the published −1.023, every six-row interval still excludes zero. With four rows and Wan's Glassman value, both 2006 selections exclude zero and both 2000 selections include it. With the [alternate Hamilton extraction](https://doi.org/10.1192/bjp.bp.110.077610), one of four intervals excludes zero. These are deliberately varied assumptions, not four independent replications or probabilities. Selecting one row discards information. A joint analysis needs outcome definitions, measurement times and within-trial covariance.

## What the published sensitivity test checks

The single-row deletion claim holds. All eight leave-one-out intervals exclude zero even when we refit the main random-effects model. Figure 2C's centre near −0.33 is consistent with fixed effects (−0.326), far from the main random-effects estimate. Leaving out one publication at a time can leave the same participants represented by another publication. It also cannot test joint extraction changes.

[Python](mi_units.py) uses the [previous pooling code](wan_path.py), checks the hashed supplement when supplied and prints every interval. [Lean](MiUnits.lean) verifies the conditional ceiling and weight arithmetic. The grouping rests on the study reports.
