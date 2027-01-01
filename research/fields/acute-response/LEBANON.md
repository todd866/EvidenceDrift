# Where the Lebanon trial correction stopped

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLEBANON.md). Please use public evidence only.

On 14 April 2023 [PLOS Medicine corrected Table 2](https://doi.org/10.1371/journal.pmed.1004231) of a digital depression trial among Syrian refugees. The original table included a sister trial too. Three releases of the [Metapsy psychotherapy database](https://docs.metapsy.org/databases/depression-psyctr/) retain the combined figures alongside separate results from that sister trial. A synthesis treating these rows as independent would count **237 of 559 post-treatment observations twice**.

The correction is public. The finding here is how far the old numbers travelled and what changes if we replace them.

## Two trials, three sets of numbers

The two trials studied WHO Step-by-Step in Lebanon. A denotes the [sister trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC9811068/), B the [refugee trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC9223343/). U is the superseded combined table. Counts are intervention / control. Negative g favours treatment throughout this note.

| Source, Table 2 | Baseline | Post-treatment | Follow-up | Post-treatment PHQ-9 g |
|---|---:|---:|---:|---:|
| A | 331 / 349 | 96 / 141 | 81 / 113 | −0.733 |
| B, corrected | 283 / 286 | 142 / 180 | 121 / 159 | −0.475 |
| U, original | 614 / 635 | 238 / 321 | 202 / 272 | −0.577 |

A + B equals U for every arm at all three times. The correction establishes the link independently of the arithmetic. These are complete-case summaries at post-treatment. Only 237/680 and 322/569 participants supplied those observations. The reports separately give multiple-imputation analyses in Table 3. The audit does not replace those analyses or show that the intervention failed.

## What is verified in the database

In 24.0.0, 24.0.1 and [24.0.2](https://github.com/metapsy-project/data-depression-psyctr/tree/24.0.2), the Cuijpers 2022a row cites B but matches A's baseline and post-treatment PHQ-9 summaries. The 2022b row cites A but matches U. Both stored effect sizes and standard errors reproduce to twelve decimals after accounting for sign. The first two CSVs are byte-identical. These releases document persistence of one issue.

Independent fixed-effect weighting of A and U would give a nominal SE of .0735. Using A and B gives .0874. The former calculation ignores overlap. These are diagnostic calculations for this pair only. Swapping citations alone leaves the combined outcome in place.

## What a review reader would see

[Figure 3 in the 2023 digital interventions review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10643260/) combines depression and anxiety. Its study table identifies trial a by 331 / 349 and trial b by 283 / 286. Averaging PHQ-9 and GAD-7 effects with the reported within-study correlation of .5 for uncertainty gives the following comparison.

| Trial | Published g [95% CI] | Reconstructed g [95% CI] |
|---|---|---|
| a | −.74 [−.98, −.50] | A gives −.740 [−.972, −.508] |
| b | −.60 [−.76, −.45] | U gives −.603 [−.752, −.455] |
| b with corrected table | — | B gives −.507 [−.700, −.313] |

Both original point estimates match at published precision. The interval endpoints differ by less than .009 using the unrounded reconstruction. This is evidence consistent with reuse of the combined figures. The review supplies search strings in its supplement and lists data by request. We have no extraction file establishing which inputs the reviewers used. We also have no evidence that a later database release supplied this earlier review.

## Does it change the overall conclusion?

The [checker](lebanon.py) reads the 23 estimates directly from the published PDF. It approximates standard errors from rounded interval widths divided by 3.92, refits restricted maximum likelihood between-study variance and uses a Knapp–Hartung interval. Only the second Lebanon row changes.

| Sensitivity | Overall g | 95% interval |
|---|---:|---:|
| Published | −.89 | −1.26 to −.52 |
| Refit | −.892 | −1.263 to −.521 |
| Replace b with B | −.888 | −1.260 to −.516 |
| Omit b | −.910 | −1.301 to −.519 |

Varying the replacement's within-study correlation from zero to one changes the refitted point estimate by less than .001. The overall result survives. A reader interested specifically in the refugee population has a stronger reason to check the source. The difference between the two reconstructed effects is not a test of treatment effect modification.

[Lean arithmetic](Lebanon.lean) proves the excess count conditional on a partition. Establishing that partition requires the source documents. The Python check uses SciPy and PyMuPDF, hashes each input and uses Hedges’ correction 1 − 3/(4N − 9) on the pooled-SD difference d, with sampling variance 1/n₁ + 1/n₂ + d²/(2N). [Database attribution](https://doi.org/10.5281/zenodo.7254845) follows Metapsy, ODC-By. This investigation follows the [arm-count screen](ARM_TRACE.md).
