# Who changed their assessment between weeks four and six?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMEDRETURN.md). Please use public evidence only.

A [masked antidepressant trial extract](https://rdrr.io/cran/rbmi/man/antidepressant_data.html) gives a small week-six advantage on patient-rated improvement overall. Splitting at the same baseline Hamilton score median as the [availability audit](RETURNSTRATA.md) reveals opposite comparisons. Following the same people shows where part of that split arose.

The extract combines a random selection from three active arms, preserves placebo, omits week eight and removes post-discontinuation measurements. It cannot support a drug-specific recommendation. We use the [usual patient global improvement convention](https://pmc.ncbi.nlm.nih.gov/articles/PMC2660158/) of ratings 1 or 2. The data dictionary names the measure without supplying its anchors. This analysis is exploratory.

| Week six, observed | Active | Placebo | Active minus placebo |
|---|---:|---:|---:|
| All patient ratings | 29/64 | 27/65 | +3.77 pp |
| Baseline HAMD17 below 18 | 10/28 | 21/35 | −24.29 pp |
| Baseline HAMD17 at least 18 | 19/36 | 6/30 | +32.78 pp |
| Below 18, halved HAMD17 instead | 10/28 | 14/35 | −4.29 pp |
| At least 18, halved HAMD17 instead | 19/36 | 6/30 | +32.78 pp |

The two patient-rating gaps differ by 57.06 percentage points. A conditional percentile bootstrap gives 24.21 to 88.65 points (50,000 within-cell draws, fixed median and observed denominators). This describes sampling variation under independent resampling within the selected groups. It does not cover missing outcomes, selection of analyses, site effects or masking. Identical totals on both scales do not imply the [same people responded](OBSERVED_PATHS.md).

## Follow the people rather than the changing denominators

Among participants below 18 with both ratings, active went from 9/28 to 10/28. Three entered the response category and two left. Placebo went from 11/35 to 21/35. Ten entered and none left. The gap changed from +0.71 to −24.29 points in exactly the same people. Changing attendance between these two visits cannot by itself explain that switch. The data cannot tell us why the ratings changed.

Among those at or above 18 with both ratings, active went from 13/35 to 18/35 and placebo from 4/30 to 6/30. One additional active participant contributed only to the week-six comparison of these two ratings.

The result depends on where improvement is defined. Counting patient ratings through 3 reduces the lower group's week-six gap to −2.86 points and gives +23.33 above the split. Counting only 1 gives −7.14 and +11.11. Moving the baseline split from 15 through 22 preserves the opposing signs at the original rating cutoff. These are overlapping sensitivity checks, not replications.

## What could missing outcomes change?

The [replay](medreturn.py) enumerates all integer counts of additional responders within each arm. The restricted scenario caps response among missing participants at the observed response fraction in that arm and stratum. That assumption is unverified. Each row applies it separately. Bounds describe possible completions, not confidence intervals.

| Week-six outcome | Unrestricted gap, pp | With cap, pp |
|---|---:|---:|
| Patient rating, all | −22.29 to +27.65 | −6.39 to +14.56 |
| Patient rating, below 18 | −41.11 to +3.33 | −32.22 to −13.33 |
| Patient rating, at least 18 | −4.60 to +50.63 | +20.98 to +38.13 |
| Halved HAMD17, all | −14.34 to +35.61 | +3.84 to +22.51 |
| Both criteria, all | −20.51 to +29.44 | −0.05 to +12.77 |
| Separate antipsychotic extract, two-point IMPS drop | −2.81 to +52.27 | +23.36 to +44.93 |

In the [NIMH schizophrenia extract](https://hbiostat.org/data/repo/schizophrenia), 165/263 active and 19/69 placebo participants with scores met the exploratory two-point improvement criterion. If none of the 64 missing active participants responded, 35 of 38 missing placebo participants would have to respond to erase the lead. In the masked antidepressant example the corresponding requirement is 4 of 23 for patient ratings and 11 of 23 for Hamilton response, assuming no missing active responders.

These examples distinguish three questions a clinical evidence system should keep separate. Did the same people change? Did their ratings cross a chosen threshold? How much could outcomes missing after discontinuation alter the comparison? Recovering the original arms and post-discontinuation assessments would be necessary to test the clinical relevance of the observed split.
