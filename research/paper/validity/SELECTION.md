# Which sponsors does a results search represent?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FSELECTION.md). Please use public evidence only.

Industry was the lead sponsor on 7,851 of 29,005 treatment registrations (27.1%) and 3,987 of 7,834 with results on ClinicalTrials.gov (50.9%). An AI restricted to these postings would encounter almost twice the industry share of the registered trial population if it counted each trial once. A system reading publications, guidelines or records from several registries could see a different mix.

The [frame](FRAME.md) covers completed randomised treatment trials with primary completion in 2018–22 in one registry. We used the registry's class for the lead sponsor, which does not identify every funder. The [analysis plan](SELECTION_PLAN.md) followed inspection of the sponsor totals. It preceded the sponsor join to article readings.

## How much does the trial mix explain?

We compared the percentage with posted results. Each row adds matching criteria. Within each combination of characteristics we calculated separate posting rates, then averaged each group's rates using the combined number of trials in each cell as weights. Both sponsor classes must occur in the cell. The crude gap uses that row's retained trials before weighting.

| Criteria | Industry | Remaining | Crude gap, points | Standardised industry | Standardised remaining | Gap, points |
|---|---:|---:|---:|---:|---:|---:|
| All trials | 7,851 | 21,154 | 32.6 | 50.8% | 18.2% | 32.6 |
| Year and phase | 7,840 | 21,154 | 32.5 | 46.0% | 20.5% | 25.5 |
| Add enrolment band | 7,810 | 20,946 | 32.5 | 44.6% | 20.7% | 23.9 |
| Add submission timing | 7,715 | 20,238 | 32.6 | 43.8% | 21.0% | 22.8 |
| Add intervention model and masking | 6,510 | 17,413 | 35.8 | 41.9% | 20.7% | 21.2 |
| Require five per side in the final cells | 2,835 | 7,797 | 43.7 | 46.1% | 23.2% | 22.9 |

Restricting to the 1,246 shared cells dropped 5,082 trials and **increased** the crude gap by 3.2 points. Holding those 23,923 remaining trials fixed, reweighting reduced the gap by 14.6 points. A further check used each group's own distribution as the target for both. This gave gaps of 23.5 points with the industry mix and 20.4 with the remaining mix. Restricting the comparator to the registry class OTHER gave 22.6 points using pooled weights on the new common support.

The direction varies. Among phase 1 trials, 311/1,981 industry trials (15.7%) and 73/427 others (17.1%) posted results. Among phase 3 trials the proportions were 1,547/2,091 (74.0%) and 350/1,305 (26.8%). Those are unadjusted comparisons within single phases. The residual difference cannot be assigned to sponsorship. [Reporting obligations](https://clinicaltrials.gov/policy/fdaaa-801-final-rule) depend on eligibility conditions we did not reconstruct. Geography, resources and trial type could also matter. Actual enrolment and submission timing could themselves reflect a sponsor's decisions.

These numbers describe the entire retrieved population. There is no sampling error for that snapshot. Scope, misclassification, subsequent edits and the choice of weighting population remain important. We did not measure whether favourable findings were preferentially posted or whether any treatment estimate shifted.

Page hashes · [Census code](selection.py) · All counts · [Independent SQLite implementation](selection_check.py) · Reconciliation · [Tests](test_selection.py)

## Adding journal abstracts

In the [annual sample](ENDPOINTS.md), route A requires a multigroup estimate with a two-sided numerical interval for any primary table. B requires an exact Gemini reading with a short literal numerical passage for the first listed primary measure. They do not impose equal evidentiary requirements. The measure on A can differ from B, even in the same trial.

| Source | Industry / trials sampled | Estimated industry share, % (95% interval) |
|---|---:|---:|
| A | 59/77 | 76.3 (66.9–85.7) |
| B | 32/79 | 41.0 (30.3–51.6) |
| Both | 17/22 | 77.8 (60.9–94.8) |
| Either | 74/134 | 55.2 (47.0–63.5) |
| A only | 42/55 | 75.7 (64.4–86.9) |
| B only | 15/57 | 26.8 (15.4–38.2) |
| Neither | 196/866 | 22.7 (19.9–25.4) |

The combined industry share is 21.1 points below A alone (paired 95% interval 13.6–28.6 lower), 14.2 above B alone (7.3–21.2 higher) and 28.1 above the known frame (19.9–36.4 higher). Dropping the literal passage requirement changes nothing. Allowing any strict forward link gives 304 trials with either route and an industry share of 35.5% (30.2–40.8%). This wider definition includes protocols and off-target analyses.

| Overlapping condition headings | Sample | A | B | Both | Either |
|---|---:|---:|---:|---:|---:|
| Cardiovascular | 82 | 5 | 11 | 1 | 15 |
| Neoplasms | 82 | 13 | 7 | 3 | 17 |
| Nervous system | 154 | 13 | 11 | 2 | 22 |
| Mental disorders | 90 | 9 | 4 | 1 | 12 |
| Digestive | 46 | 2 | 8 | 1 | 9 |
| Respiratory | 81 | 10 | 6 | 1 | 15 |
| None of these | 566 | 39 | 42 | 14 | 67 |

Counts are unweighted. Estimated shares use annual population weights and linearised ratio intervals with finite population corrections. Paired differences subtract the two trial contributions before calculating variance. The intervals exclude model and indexing errors. Small subgroups, overlapping headings and missing condition metadata limit comparisons. The output includes the alternatives and uncertainty. The [source review](ENDPOINTS.md) found classifications that a treatment decision would need to qualify. The underlying estimates describe the actual retrieval procedure with those limitations intact.
