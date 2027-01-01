# Do separate hospital and tissue ROC curves tell us which tissue ranks better at each hospital?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOVINTERSECT.md). Please use public evidence only.

**Two of the three comparisons can reverse.** We used the published 135 ovarian cancer protein scores, preserving their overall ROC curve, every centre's curve, both tissue curves, the six centre-by-tissue response counts and even the pooled ranking accuracy within those six groups. Those summaries still allow opposite answers at Mayo and UAB.

The [source workbook](https://pmc.ncbi.nlm.nih.gov/articles/PMC10414761/) supplies individual links, so we can calculate the observed answer directly. This experiment asks what a reader could recover if only the summaries survived. The alternative assignments are constructed, and do not imply errors in these protein-only rows. This is separate from the [pathology AI examples](ELFPAIRS.md).

## What the published links show

Within each centre, compare how often a refractory case scores above a sensitive one, first among metastatic specimens and then among primary specimens. The difference is metastatic AUC minus primary AUC. Positive values favour metastatic specimens.

| Source | Metastatic wins/pairs | Primary wins/pairs | Observed difference | Compatible differences, min to max |
|---|---:|---:|---:|---:|
| FHCRC | 92/108 | 70/115 | +.243 | +.019 to +.333 |
| Mayo | 99/126 | 48/66 | +.058 | −.058 to +.258 |
| UAB | 96/119 | 90/96 | −.131 | −.231 to +.043 |

All entries in the last column keep the pooled within-group result at **495/630**. The endpoints are attained separately. They are neither confidence intervals nor claims about which assignments are likely. The pair counts share patients and the original differences need not generalise.

## Which relationships can disappear?

Sort the 135 distinct scores from low to high. There are 50 consecutive runs of identical outcomes. Consider a run containing a primary specimen from centre A and a metastatic specimen from centre B. Reassign those two positions to metastatic A and primary B. Each centre and each tissue still contributes the same number of the same outcome in that run. Their ordered outcome sequences therefore stay identical, preserving every empirical ROC step. Their numerical thresholds can change.

The [checker](ovintersect.py) enumerates every two-by-three tissue and centre table per run with those margins, then requires each centre–tissue combination to retain its original sensitive and refractory totals across runs. These are alternative links between scores and groups within outcome classes. The [archive match](ELFTISSUE.md) supplies the original groups.

* 16,326 sensitive configurations and 32 refractory configurations give 522,432 combinations. Pooled matched concordance ranges from 474/630 to 513/630. All six groups remain above chance throughout this search.
* 36,776 configurations retain exactly 495/630. Eight of the fifteen pairwise orderings of group AUCs can still reverse, including the two within-centre comparisons above.
* A second calculation reconstructs the ordered outcome sequences and counts wins directly for the extrema. It checks the same six ROC paths and outcome totals.

This search keeps each run's margins fixed, a stronger condition than matching the ROC plots alone. A reversal is a constructive demonstration of ambiguity. A stable sign in this restricted family does not prove the sign is recoverable from the plots.

For this question a small addition to the report suffices. Give the six within-group concordance numerators and denominators alongside the marginal curves. No individual score or patient identity is required.
