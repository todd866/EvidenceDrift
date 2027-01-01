# How did 388 people get analysed in a phase that enrolled 129?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTRIALPHASE.md). Please use public evidence only.

In [NCT00406640](https://clinicaltrials.gov/study/NCT00406640?tab=results), 69 women initially assigned desvenlafaxine and 60 initially assigned escitalopram entered an open-label extension. Both groups then received desvenlafaxine. Registry outcome 11 explicitly requires entering that phase, yet it lists **185 and 203** analysed. Those numbers exactly match the earlier acute primary outcome. They cannot be counts of distinct participants in this extension.

The [extension paper](https://pubmed.ncbi.nlm.nih.gov/21323394/) reports 64 and 59 analysed. Registry outcome 12 uses those sizes too. With those denominators the outcome 11 percentages (39.1% and 50.8%) fit 25 and 30 responders. Neither percentage fits the displayed denominator under ordinary rounding. The paper gives a higher response range of 56–58%. Substituting plausible denominators alone cannot reconcile that difference. The baseline used for change, missing observations and the precise time point need checking against analysis output. The public comparison identifies a record error, without locating its origin.

## How many apparent errors survive reading the table?

A [ClinicalTrials.gov search](https://clinicaltrials.gov/search?cond=Major%20Depressive%20Disorder&intr=desvenlafaxine&aggFilters=results:with) returned 36 records. The index trial prompted the search and is included. Search matches can include other treatments. This exploratory set cannot estimate the prevalence of errors in psychiatry.

The [script](trialphase.py) checks 1,370 decimal percentages from 16 records. It selects titles starting with “Percentage”, numeric counts as the registry parameter type and a participant denominator. A flag means no integer numerator gives the displayed percentage at its stated precision, allowing either direction at rounding ties.

| Denominator used | Incompatible cells | Records |
|---|---:|---:|
| Overall outcome table | 234 | 7 |
| Prefer structured subgroup or visit counts | 200 | 5 |
| Also use arm sizes printed in row titles | 12 | 2 |

In [NCT04476030](https://clinicaltrials.gov/study/NCT04476030?tab=results), 49.2% at day 15 fits 97/197, while the overall 215 fails. In [NCT01372150](https://clinicaltrials.gov/study/NCT01372150?tab=results), visit sizes are embedded in text. Reading these lists assumes the displayed arm order. Overall, 222 alerts disappear. Arithmetic compatibility alone does not validate an endpoint.

Ten remaining flags occur at outpatient week one of [NCT00669110](https://clinicaltrials.gov/study/NCT00669110?tab=results). For each arm, require a common denominator for remission and all four severity categories. Of sizes 1–20 only 15 and 19 respectively work, and each set of severity counts sums correctly. These are inferred sizes. The other two flags are the extension percentages above, where participant flow independently establishes an impossibility.

## Does symptom remission track the rest of the trial?

The [acute paper](https://pubmed.ncbi.nlm.nih.gov/20539246/) and registry describe different stages of the same trial. All comparisons below use initial assignment, desvenlafaxine first. Denominators are from the registry.

| Endpoint | Analysed | Results | Reported p |
|---|---:|---:|---:|
| Eight-week HAM-D change, primary acute measure | 185 / 203 | −13.63 / −14.30 | .243 |
| Acute remission, HAM-D ≤7 | 224 / 237 | 37.9% / 48.1% | .0054 |
| Eight-week EQ-5D index change | 179 / 189 | +0.25 / +0.24 | .635 |
| Maintained response among continuing responders | 137 / 160 | 81.8% / 80.0% | .702 |
| Remission among continuing responders at final evaluation | 137 / 160 | 67.9% / 61.3% | .234 |

The acute remission advantage for escitalopram does not have a corresponding detectable EQ-5D advantage. The estimated EQ-5D difference is +0.01 for desvenlafaxine (95% CI −0.03 to +0.06). EQ-5D combines several domains of health. The table cannot identify who recovered daily functioning, whether remitters themselves improved, or whether treatment effects truly differ across endpoints. Conditioning continuation on response also breaks the original randomised comparison. The open-label nonresponders belong to a different branch entirely.

## A separate inconsistency in acute response

Across 260 eligible analyses in 15 records, one numerical p-value and 95% interval gave opposite decisions at .05. The screen used ratios and differences with numeric limits and omitted equality at the decision boundaries. In the same trial, outcome 2 reports adjusted response odds ratio 0.608 (0.40–0.92), p = .077. A two-sided log-Wald calculation from the rounded interval gives about .019. The interval excludes one while the stated p exceeds .05. Different tests or adjustments could contribute. The calculation cannot recover the intended p-value. This qualifies the [earlier comparison with the review](ESCORIGIN.md), which took the registry p-value as printed.

The exact query, sorted record hash, extension abstract hash and arithmetic checks are in [the public audit code](trialphase.py). Changed registry content requires a fresh comparison. No patient records were used.
