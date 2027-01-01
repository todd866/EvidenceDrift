# Which trial supplied the effect?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FARM_TRACE.md). Please use public evidence only.

One row in a depression psychotherapy database combines a 40-person trial citation with the outcomes of a 134-person study. The standardized effect and standard error both reproduce to twelve decimal places. Arithmetic checks alone would pass it.

[Metapsy depression-psyctr 24.0.2](https://docs.metapsy.org/databases/depression-psyctr/) credits independent extraction by two researchers. The public records let us check what survived into the release. They do not locate the step where a mismatch arose.

## A citation and an outcome from different studies

The row labelled Scogin, 2018 cites the [telehealth study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6437761/). The randomized counts match Table 2, with 22 and 18 participants. Its primary depression measure excludes sleep items from the Hamilton scale. The reported time-by-group test gave p = .55.

Follow the numbers instead and they lead to [a different trial report, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4416221/). The 70 and 64 allocations, age 75.4, year 2014 and all eight HSCL-20 summary values match.

| HSCL-20 | CBT mean (SD) | Minimal support mean (SD) |
|---|---:|---:|
| Baseline | 16.54 (11.55) | 18.48 (10.46) |
| Follow-up | 11.73 (9.14) | 16.06 (12.32) |

Using 70 and 64 with the second row gives the stored g = .39955 and SE = .17468. A conventional normal interval is [.057, .742]. Attributing this estimate to telehealth would change the intervention, population and outcome being described. The longitudinal test and endpoint contrast also ask different questions. The proper repair needs a trial identity check, including potential overlap with other reports, before retaining either comparison.

The citation and numerical fingerprint coexist in all six checked tags from 20.0.1 through 24.0.2, representing three distinct CSV hashes. Earlier files lack the randomization columns. Repeated releases here count as persistence of a single mismatch.

## A count that changes precision

The [mindfulness pilot, Table 2](https://discovery.ucl.ac.uk/10153449/1/Stott_noone%20et%20al.%20.pdf) randomized ten per group. The imputed PHQ-9 row gives 11.40 (5.21) and 11.49 (4.67). Imputation restored observations within the sample. In all three checked 24-series tags the database uses 10 and 19 for this outcome, while recording 10 and 10 randomized.

| Counts | Hedges’ g | SE | Inverse variance |
|---|---:|---:|---:|
| 10 and 19 as stored | .01801 | .39069 | 6.55 |
| 10 and 10 using the same summaries | .01742 | .44722 | 5.00 |

This gives the stored estimate **31% more inverse variance** than the ten-per-arm reconstruction. Its magnitude remains close to zero. The calculation holds the imputed summaries fixed and does not account for imputation uncertainty. Actual meta-analysis weights depend on the pooling method. No downstream guideline change has been established.

## A counterexample to automatic repair

The [internet intervention](https://pubmed.ncbi.nlm.nih.gov/23750459/) randomized 38 and 31. The [guided self-help trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC3543408/) randomized 141 and 140. The randomized pairs in Williams 2013a and 2013b are exactly reversed. The latter's outcome counts of 141 and 140 agree with the baseline-carried-forward analysis in Table 3. Capping those counts at the database allocation would damage a correct extraction. The smaller trial also illustrates a blind spot. Excessively large allocation counts pass a one-sided screen.

## How often does the warning fire?

The [source checker](arm_trace.py) scans all 900 rows in [24.0.2](https://github.com/metapsy-project/data-depression-psyctr/tree/24.0.2) and compares each populated integer count with the corresponding randomized count. It checks three field families separately.

| Field | Comparable arm entries | Above randomized | Rows affected |
|---|---:|---:|---:|
| n | 1,545 | 27 | 20 |
| n_change | 38 | 0 | 0 |
| totaln | 100 | 7 | 4 |

At least one check was possible in 845 rows. **24 of 845 (2.84%)** triggered a warning across 15 study labels. The other 55 rows remain outside this test. Repeated outcomes and shared controls make these rows dependent. The examples above were selected for investigation. This fraction measures warnings, not the prevalence of incorrect trials.

For both reproduced rows d is control minus treatment divided by the pooled within-arm SD, N is the combined count, g = d × (1 − 3/(4N − 9)) and SE² = 1/n₁ + 1/n₂ + d²/(2N). The checker retrieves six hash-pinned CSV releases and five public reports using Python with PyMuPDF and curl. Source attribution follows [Cuijpers et al., Metapsy, ODC-By](https://doi.org/10.5281/zenodo.7254845). Corrections and independent checks are welcome.
