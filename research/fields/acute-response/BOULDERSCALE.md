# Both scales found 19 responders. Only 12 were the same people.

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBOULDERSCALE.md). Please use public evidence only.

In a [randomised psychotherapy trial](https://doi.org/10.1111/bjc.12347) the interviewer and patient scales gave **identical response rates within both treatment arms** at a 75% reduction in symptoms after ten weeks. They disagreed on 14 of the 140 people with complete scores. Of the 26 who qualified on either scale, just 12 qualified on both.

| Group | Both | MADRS alone | PHQ-9 alone | Neither | Total |
|---|---:|---:|---:|---:|---:|
| Bouldering psychotherapy | 7 | 5 | 5 | 55 | 72 |
| Group CBT | 5 | 2 | 2 | 59 | 68 |

Either instrument gives 12/72 versus 7/68, a difference of 6.37 percentage points. A service using the binary result to decide who needed further review would select different people depending on the instrument. We have no evidence that this trial used such a rule or that either list was clinically correct.

## Did the threshold reversal repeat?

In a [separate drug trial](PSICONT.md), the clinician-rated advantage exceeded the self-reported advantage at 50% improvement and fell below it at 75%. We took those same cutoffs into this analysis. These trials differ in treatments, populations and instruments. This tests whether the pattern recurs in another setting.

| Visit and complete pairs | Cutoff | Bouldering minus CBT on MADRS | On PHQ-9 | Difference between contrasts |
|---|---:|---:|---:|---:|
| Ten weeks, 140 | 50% | +6.62 | +5.23 | +1.39 |
| Ten weeks, 140 | 75% | +6.37 | +6.37 | 0.00 |
| One year after treatment, 123 | 50% | +7.41 | +6.63 | +0.78 |
| One year after treatment, 123 | 75% | +6.47 | −0.53 | +7.01 |

All entries are percentage points, rounded separately. **The earlier reversal did not repeat.** Averaging the difference across all cutoffs from zero to 100% gives +0.05 points at ten weeks and +1.61 at follow-up. Each person contributes their proportional improvement floored at zero.

Missingness matters. Requiring complete scores at both visits leaves 66 of 79 and 53 of 77 participants. In that fixed panel the one-year difference between contrasts moves from −1.11 to +7.20 as the cutoff rises. The direction is opposite to the drug trial. None of these complete-case contrasts settles the original noninferiority question about continuous symptom scores.

## Source checks

The [calculation](boulderscale.py) uses the Item Response Warehouse [MADRS](https://itemresponsewarehouse.org/tables/luttenberger_2021_madrs/) and [PHQ-9](https://itemresponsewarehouse.org/tables/luttenberger_2021_phq9/) tables derived from the [authors' deposit](https://doi.org/10.5281/zenodo.5645184). We joined participant IDs and checked assignments, using wave 2 as baseline and waves 3 and 4 as follow-ups. The earlier PHQ screening visit is excluded. We required all items, used inclusive thresholds and pinned a hash of linked score totals without identifiers.

The mirror reproduces the [original-file analysis](BOULDERJOINT.md) for the 119-person panel. At 50%, 20 and 22 bouldering participants met both thresholds at the respective visits, 14 at both visits. The corresponding CBT counts were 13, 14 and 4. These aggregate checks support the linkage but cannot independently verify every row.
