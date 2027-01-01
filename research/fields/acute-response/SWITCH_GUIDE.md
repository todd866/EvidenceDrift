# What did “better tolerated” mean in a switching pathway?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSWITCH_GUIDE.md). Please use public evidence only.

The [NHS Greater Glasgow and Clyde pathway, page 3](https://www.rightdecisions.scot.nhs.uk/media/4s1liz4m/mhs-mrg-49-difficult-to-treat-depression-pathway.pdf#page=3) describes agomelatine and fluoxetine as “better tolerated than placebo”. Its third reference is [Cipriani et al. (2018)](https://pubmed.ncbi.nlm.nih.gov/29477251/). The two drugs and the single worse comparator, clomipramine, match the review's **all-cause discontinuation** results. For fluoxetine, the withdrawal endpoint specific to adverse events points in the opposite direction.

## What the source actually measured

The [review, printed pages 1360–61](https://research-information.bris.ac.uk/ws/files/159142305/1_s2.0_S0140673617328027_main.pdf#page=5) reports network odds ratios against placebo. Values below one indicate fewer withdrawals. Intervals are 95% credible intervals.

| Drug | Withdrawal for any reason | Withdrawal attributed to adverse events |
|---|---|---|
| Fluoxetine | 0.88 (0.80–0.96) | Higher, interval excludes one |
| Agomelatine | 0.84 (0.72–0.97) | 1.21 (0.94–1.56), inconclusive |
| Clomipramine | 1.30 (1.01–1.68) | Higher, interval excludes one |

The review reports higher adverse-event withdrawal odds with intervals excluding one for 20 of 21 drugs. It gives a range across those drugs in the main text. We have not assigned either end of that range to fluoxetine. A separate [direct check of 32 fluoxetine comparisons](EXIT_MIX.md) gave −3.17 percentage points overall and +4.16 points for side effects. Those equal-study averages answer a different statistical question.

The ambiguity is present upstream. The review's methods explain why retention reflects both benefit and tolerability. Its abstract uses “more tolerable” for some head-to-head acceptability comparisons. That wording concerns other drugs as comparators. It does not establish fewer adverse-event exits against placebo.

## How far the wording travelled

* **Scottish local pathway.** The October 2023 version discusses applying the finding when switching in treatment-resistant depression. The review excluded trials with at least 20% treatment-resistant participants. The pathway acknowledges indirectness, says there is no strong basis to prefer a switch and advises considering side effects, medical history and patient preference. It lists October 2025 for review. Present use is unverified.
* **[CANMAT update, Table 3.5 and preceding discussion](https://s18637.pcdn.co/wp-content/uploads/sites/4/CANMAT-2023-Update-on-Clinical-Guidelines-for-M.pdf#page=17).** The guideline calls retention a proxy, specifies discontinuation for all causes and separates tolerability issues including weight gain, sedation and sexual dysfunction. A compact table can preserve the distinction.
* **[NIHR evidence summary](https://evidence.nihr.ac.uk/alert/the-most-effective-antidepressants-for-adults-revealed-in-major-review/).** The summary defines acceptability through dropout and describes stopping. Under “What did this study do?” it also says “the trials were all placebo controlled”. That conflicts with the review's inclusion of head-to-head evidence and the [workbook check](exitmix.py). Only 304 of 522 study IDs contain a placebo arm. The other 218 are a workbook count, distinct from the review's more restricted head-to-head analysis.

A more precise switching summary would say that fewer participants stopped fluoxetine for any reason than placebo in acute depression trials, while more stopped because of adverse events. Neither endpoint establishes the best switch after treatment failure.

These documents were selected by targeted wording searches. They establish a change in how a result was described. They cannot show how often this happens, who copied whom, whether prescriptions changed or whether anyone was harmed.

[Source checker](switchguide.py) verifies three PDF hashes and locates the relevant passages. It checks two phrases in the live NIHR page and prints its current hash. Page numbers in its output count PDF sheets. Interpreting the passages requires reading them in context.
