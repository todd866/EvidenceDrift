# Can more patient detail recover a missing treatment comparison?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCOLONWIDE.md). Please use public evidence only.

Four extra binary characteristics and every pairwise death count involving them eliminated **none of the 84 possible tables** in our [colon cancer experiment](COLONCUBE.md). Recording age in single years alongside the original three factors reduced the number to three. Even shuffled ages often narrowed the possibilities substantially.

## Hold the question fixed

We kept the same 619 people from the [survival colon data](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/colon.html) associated with the [historical trial](https://pubmed.ncbi.nlm.nih.gov/7847642/). The target is the day-1,095 mortality difference between levamisole plus 5-FU and observation in eight groups defined by age at least 65, recorded sex and the supplied node4 flag.

For each feature set we gave the hypothetical reader the complete joint baseline group sizes in each arm, the location of the single unknown outcome within those groups and death counts for **every pair** of features. We counted distinct pairs of eight-cell death tables compatible with that information. This is a stronger information set than routine subgroup reporting. No participant records are distributed here.

| Features available | Compatible table pairs | People in target groups allowing either sign | People with no other-arm match on all features |
|---|---:|---:|---:|
| Original three | 84 | 487 | 0 |
| Original plus obstruction, adherence, registration interval and perforation | 84 | 487 | 27 |
| Those seven plus extent and differentiation | 50 | 432 | 145 |
| Original three plus numerical node count | 21 | 296 | 42 |
| Original three plus age in years | 3 | 85 | 102 |
| Original three plus both numerical measures | 1 | 0 | 351 |
| All eleven | 1 | 0 | 570 |

An unmatched person has no participant in the opposite arm with exactly the same values on the selected features. Randomisation still supports arm-level comparisons. Exact matching is a diagnostic of sparsity here, not a prerequisite for trial validity. With all eleven features the original eight-group contrast is recoverable while only 49 of 619 people have an exact opposite-arm match. This says nothing about recovering individual causal effects.

Missing feature values form separate categories. Numerical node count and the binary flag disagree in eight of the 607 records with both available. We preserve both fields as deposited. Coding the one unknown outcome as a survivor or a death gave the same ambiguity counts.

## A control for granularity

We added only age bands to the original three variables, aligning bins at age 65. Within each arm and each original group, we shuffled ages among people with known outcomes. Each shuffle preserves the age distribution in that group and all original group outcomes while breaking the assignment of finer ages to those outcomes. We recomputed the finer pair margins each time.

| Age band in years | Observed table pairs | Median across 999 shuffles | Shuffles with at most the observed count |
|---|---:|---:|---:|
| 10 | 77 | 77 | 676 |
| 5 | 48 | 60 | 145 |
| 2 | 14 | 20 | 193 |
| 1 | 3 | 6 | 203 |

The single-year control left a median of six possibilities even after shuffling. Thirteen shuffles fixed the target completely. Sparse counts and integer constraints can explain substantial reconstruction without requiring a strong age association. These controls do not test whether age predicts mortality.

## Verification

The [checker](colonwide.py) uses the [pinned CSV](https://vincentarelbundock.github.io/Rdatasets/csv/survival/colon.csv). The [binary cube proof](ColonCube.lean) restricts possible target tables to alternating shifts. For each arm and shift the checker asks an integer solver whether any finer table satisfies all margins, then recomputes every pair count for each accepted witness. Exclusions rely on the solver’s infeasibility result.

An independent calculation for age uses the feasible diagonal shifts of each two-by-two sex and node table within an age bin. Summing the integer intervals within each age band and requiring cancellation between the two broad bands gives the same feasible shifts as the solver for single years. The Lean result covers the original three-factor algebra only.
