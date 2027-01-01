# Do the same people improve across visits?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOBSERVED_PATHS_PLAN.md). Please use public evidence only.

Plan before reading the two score files for this comparison. This is a convenience sample of public randomized psychiatric trial extracts, chosen for longitudinal scores and treatment assignment. No prevalence estimate for psychiatry.

* HSAUR BtheB. Compare computerized therapy with usual care. Define response by at least halving a positive baseline BDI-II score at months 2, 4, 6 and 8.
* lme4 schizophrenia. Compare pooled drugs with placebo. Define response by at least a two-point improvement from baseline on IMPS item 79 at weeks 1, 3 and 6. This is an exploratory ordinal threshold. Ignore unscheduled visits. Check one-point improvement too.

For each extract keep one complete cohort per arm. Contrast final response, all scheduled visits and last two visits. Report direction changes including null results. Calculate sharp all-visit count bounds from individual visit responder counts, then all two-visit responder tables. Check whether either set of bounds determines the direction. Compare the observed all-visit rate with the product of marginal response rates as an independence benchmark. Bootstrap participants within arms for descriptive uncertainty. Separately bound the full baseline cohort by allowing missing observations to be successes or failures consistent with observed visits. Do not interpret complete cases as unbiased treatment effects. Report aggregate results only.

## Extension after the two initial analyses

Before running the third analysis, add the masked rbmi antidepressant example as a separate check using the same halving rule for HAMD17 at weeks 1, 2, 4 and 6. Its active arm mixes drugs and doses and it omits week 8. It cannot estimate any single drug effect. For all three, partition final successes into people meeting the criterion throughout, first reaching it later and staying above threshold thereafter, and those with a recorded intervening loss before final success. This addresses delayed onset as an alternative explanation for the gap. Also check the joint counts after retaining all but one visit at a time.
