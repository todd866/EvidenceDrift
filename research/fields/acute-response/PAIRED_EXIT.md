# Would choosing by retention change the drug selected in another trial?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPAIRED_EXIT.md). Please use public evidence only.

In **29 of 144** held-out head-to-head studies, evidence from all other studies, including later ones on the same two antidepressants, picked different drugs depending on whether we minimised all withdrawals or side-effect withdrawals. Neither rule demonstrated a reliable advantage in the held-out outcomes. When we tested only against strictly earlier publication years, the rules differed in 9 of 66 tests.

This limits what follows from the [switching guidance audit](SWITCH_GUIDE.md). Calling retention tolerability can misdescribe a result. Establishing that this changes outcomes for patients requires considerably more evidence.

## Could the split arise from sampling alone?

[GRISELDA V2](https://data.mendeley.com/datasets/83rthbp8ys/2) includes both kinds of trial. Within each study ID we counted completion, withdrawal attributed to side effects and remaining withdrawal. We ran 20,000 draws under each of two assumptions, independently across IDs. Brackets give the central 95% of simulated counts, rounded to whole IDs.

| Pattern | Observed | Randomly assign all three outcomes to arms | Keep actual withdrawals per arm and randomly assign reasons among those leaving |
|---|---:|---:|---:|
| Two active drugs, lower total but higher side-effect withdrawal rate on either drug | 37/167 | 44.3 [33–56] | 40.9 [31–51] |
| Active vs placebo, lower total but higher side-effect withdrawal rate on active | 88/246 | 39.8 [29–51] | 36.3 [27–46] |

The first benchmark fixes arm sizes and study totals for all three categories. The second allows retention to differ as observed and assumes the same distribution of reasons among people leaving either arm. We also enumerated the hypergeometric probabilities for the second placebo benchmark. The expected count was 36.24 with the same 27–46 range. The two rows use different directional criteria. Compare each observation with its own benchmarks.

* **Head to head.** Both endpoints favoured the same drug in 126 studies and at least one tied in four. Only three opposed comparisons exceeded five percentage points in both directions, versus 3.13 expected under random assignment. The three studies enrolled 114, 60 and 18 people respectively.
* **Against placebo.** The reverse pattern occurred in five IDs, versus 36.5 expected under random reason assignment. Requiring both differences to exceed five points left 24 in the original direction, versus 4.25 expected. Restricting to one active arm gave 55 of 144 at the zero margin, versus 21.4 expected. The mismatch survives these checks.

The placebo pattern gives evidence against interchangeable recorded reasons. Causes could include genuine drug effects, fewer other reasons to stop, competing events, unblinding or differences in attribution. Conditioning on leaving selects a post-randomisation group. These checks cannot identify the mechanism or establish individual net harm. Agreement with a benchmark in the active comparisons does not establish equivalence.

## Testing a decision rule out of sample

We averaged within-study rate differences equally across other studies of the same pair, combining dose arms by drug. Each rule chose the lower rate on its own endpoint. A training tie would split the choice equally. We compared the observed rates on the two selected arms in the held-out trial, counting identical choices as zero difference. Positive values mean more exits with the drug chosen for overall retention. Ranges resample entire drug pairs 10,000 times, keeping the fitted choices fixed.

| Evidence allowed for the choice | Pairs | Tests | Different choices | Total exit difference, pp | Side-effect exit difference, pp |
|---|---:|---:|---:|---:|---:|
| All other studies of that pair | 42 | 144 | 29 | +0.19 [−0.86, +1.10] | +0.43 [−0.45, +1.46] |
| Strictly earlier numeric publication year | 32 | 66 | 9 | +0.58 [−0.15, +1.76] | +0.42 [−0.28, +1.36] |

These descriptive ranges include zero throughout. The second test excludes undated training and test records. Publication year cannot establish when each workbook value became known. Pairs share drugs, source studies may overlap, and trial populations and doses differ. These comparisons test simple rules for aggregate outcomes. They do not reproduce the [network analysis](https://pubmed.ncbi.nlm.nih.gov/29477251/) or test prescribing in practice.

## Accounting for exclusions

Of 218 IDs without placebo, three lacked exactly two distinct drug names after dose grouping, 46 lacked numeric fields, one had [inconsistent counts](GRISELDA.md) and one had fractional counts. The remaining 167 cover 65 pairs, 23 represented only once. Of the [247 complete placebo IDs](EXIT_MIX.md), one with fractional counts was excluded for integer draws (Bosc1997a). This reduces the better-retention subset from 125 to 124 while preserving all 88 opposing cases. Multiple active arms were combined for the placebo comparison.

[Analysis](pairedexit.py) checks the V2 workbook digest and reports both benchmarks. Tested with NumPy 2.6.0 and openpyxl 3.1.5 using the extracted workbook argument. Thresholds and comparisons are exploratory.
