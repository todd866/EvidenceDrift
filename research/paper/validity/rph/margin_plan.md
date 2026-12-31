# How far apart are conflicting recommendations?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fmargin_plan.md). Please use public evidence only.

Exploratory follow-up to the observed vote changes. Fix this analysis before inspecting margins. Reuse all seven [endpoints and partitions](crossfit_plan.md). For each held-out person and model, take the predicted success probability on arm 1 minus arm 0. Use 5 percentage points as the primary diagnostic tolerance, 1, 2 and 10 for sensitivity. None is an established clinical threshold.

* Count people with at least one contrast at or above the tolerance and one at or below its negative. Repeat requiring five on each side. Include arm means and additive regression as controls for sensitivity of the whole trial average.
* Independently ask how many estimates must miss any single fixed conditional risk difference by strictly more than the tolerance. Find the largest subset of the 20 estimates inside any closed interval twice that wide, separately per person. Report the fraction outside, pooled over all people and fits, and number of people with at least one unavoidable miss. Include disagreements on magnitude even when every sign agrees. Round contrasts to integer millionths before comparison.
* Keep models separate. No training on these flags, no clinical recommendation and no inference from treating overlapping fits as independent. The true conditional effect must refer to a common population, covariate definition, intervention and endpoint across fits.
