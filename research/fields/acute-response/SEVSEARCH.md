# How surprising is the 57-point severity split after looking across outcomes?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSEVSEARCH.md). Please use public evidence only.

The [week-six finding](MEDRETURN.md) is unusually large even within this extract. It ranks third by absolute size among 222 eligible comparisons. A 95% band covering the whole comparison set includes zero for this finding. The choice of which questions to count matters.

The [masked data](https://rdrr.io/cran/rbmi/man/antidepressant_data.html) pool a selection from three active arms and omit observations after discontinuation and the original week eight. Among those with week-six ratings, the active minus placebo patient-response gap was +32.78 percentage points at baseline HAMD17 scores of 18 or higher and −24.29 below 18. The difference of these two gaps is +57.06 points using unrounded values. It is an interaction on the response-probability scale, not an overall treatment benefit.

## Count the choices

We chose this grid after seeing the result. It describes a plausible search and cannot recover every analysis anyone tried. We considered weeks 1, 2, 4 and 6, baseline split points 14 through 23 inclusive, patient global improvement ratings up to 1, 2 or 3, and Hamilton reductions of at least 30%, 50% or 70%. We retained 222 of 240 combinations with at least ten observed participants in each arm on each side of the split. The largest absolute contrast was +59.72 points at a split of 19 with the same visit and patient cutoff.

| Comparisons covered together | Count | Approximate 95% band for the original interaction, percentage points |
|---|---:|---:|
| Week six, rating ≤2, split at 18 | 1 | +24.5 to +89.6 |
| Same visit and rating, varying severity split | 8 | +11.3 to +102.8 |
| All patient-rating comparisons | 111 | +0.7 to +113.4 |
| Patient and Hamilton comparisons | 222 | −3.8 to +117.9 |

The [replay](sevsearch.py) resamples participants within treatment arm, keeping every visit and missing value together. Each draw gives the maximum absolute deviation from the observed contrasts in the chosen family. Its 95th percentile supplies a common radius. Of 50,000 draws, three had an empty cell somewhere and were omitted. Scaling deviations by each contrast's bootstrap standard deviation before taking the maximum gives a full-family band of −4.0 to +118.1 points. An interaction between two differences can exceed 100 points.

These approximate bands condition on the retained grid, available observations and independent participant sampling. They do not resolve informative dropout, site effects or the retrospective choice of the grid. The narrowest band uses the same method as the wider bands, unlike the earlier fixed-cell percentile interval. The overlapping comparisons are not independent replications.

## What remains on a continuous scale?

In a separate exploratory regression on 129 people with a week-six Hamilton score, the fitted active advantage in symptom reduction increased by 0.53 Hamilton points per point of baseline severity (HC3 normal interval 0.11 to 0.95). The fitted advantages at baseline scores 15, 18 and 21 were +1.17, +2.75 and +4.34 points. This model allows a gradient without requiring a treatment reversal at the median. It uses a different outcome from the patient rating. Its interval is pointwise and outside the search adjustment above.

Two larger analyses give context. [Furukawa et al.](https://doi.org/10.1111/acps.12886) obtained six of eleven eligible trials, with 2,464 participants, and reported an inconclusive severity interaction (−0.04, interval −0.16 to 0.08). [Stone et al.](https://www.bmj.com/content/378/bmj-2021-067606) analysed 232 FDA trials with 73,388 participants. In their severity-only model the drug advantage grew by 0.09 Hamilton-equivalent points per baseline point (0.06 to 0.12). Their outcomes, models and follow-up rules differ. Neither tests this exact patient-rating split.

The data justify testing severity as a possible modifier in an independent sample. They do not establish 18 as a prescribing threshold. A replication would need to fix the outcome, visit, baseline rule and handling of discontinuation before inspecting results.
