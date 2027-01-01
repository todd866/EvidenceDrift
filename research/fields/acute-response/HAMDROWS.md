# Did the study labels shift in the depression forest plot?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHAMDROWS.md). Please use public evidence only.

In [Chai et al., Figure 4](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2026.1962608/pdf#page=9), all 30 standardised effects reproduce from the printed arm summaries. Yet two rows alone contain more observations than their named trials could supply as distinct participants.

* Boggio 2008 shows 46 and 91, totalling 137. The [original trial](https://pubmed.ncbi.nlm.nih.gov/17559710/) randomised 40 people in total.
* Liu 2026 shows 74 and 76, totalling 150. The [original report](https://pubmed.ncbi.nlm.nih.gov/42035805/) describes 66 randomised participants and 31 completing treatment and imaging.

Those rows cannot be read literally as two groups of distinct participants in the cited trials. A reporting or sorting error could leave a correctly calculated pooled result attached to incorrect study labels. We do not know whether the same assignments entered the network analysis.

## Two runs of consecutive matches

We compared each plotted pair with [Table 1](https://doi.org/10.3389/fpsyt.2026.1962608), accepting either arm order and any two listed arms in multi-arm trials. We matched Ranjkesh across a year discrepancy. Nineteen pairs match their own study. Eleven differ, including eight that match another study. Smaller denominators alone may reflect missing follow-up.

| Figure 4 label | Plotted pair | Next label in Figure 4 | That next study's Table 1 pair |
|---|---|---|---|
| Bulubas | 28, 29 | Luo | 29, 28 |
| Luo | 46, 45 | Dominiak | 45, 46 |
| Dominiak | 10, 21 | Boggio | 21, 10 |
| Rong | 8, 7 | Heikman | 7, 8 among three arms |
| Heikman | 10, 15 | Liu | 15, 10 |
| Liu | 74, 76 | Du | 76, 74 |

All six also match in reversed column order. The other two matches are Du to Wang and Wu to Bulubas. These are clues for checking the extraction sheet. The table itself is fallible. For example, the [Du abstract](https://pubmed.ncbi.nlm.nih.gov/40935252/) reports bilateral temporal dosing groups of 72 and 71. Relabelling Liu as Du on sample size alone would not resolve that conflict.

Holding the 19 matches fixed, we permuted the 11 mismatched pairs over their positions and retained assignments in which all 11 still mismatch. Of 20,886,576 possible assignments, 240 give six or more adjacent matches in a common direction, allowing either previous or next. We ignored arm order for this test. A dynamic count and independent combinatorial enumeration agree. This diagnostic was chosen after seeing the pattern. It compares with uniform scrambling, not with realistic clerical processes or a prespecified hypothesis. It says nothing about intent.

## How much does this affect the pooled result?

| Random-effects sensitivity | Rows | Standardised mean difference (95% interval) |
|---|---:|---:|
| As plotted | 30 | −0.90 (−1.27 to −0.54) |
| Exclude Boggio and Liu labels | 28 | −1.00 (−1.39 to −0.61) |
| Omit the largest absolute effect, Zhang | 29 | −0.73 (−1.05 to −0.41) |
| Keep only exact Table 1 arm pairs | 19 | −0.97 (−1.41 to −0.53) |
| Exact pairs without Zhang | 18 | −0.70 (−1.04 to −0.36) |
| Omit all absolute effects above two | 24 | −0.37 (−0.61 to −0.14) |

The [replay](hamdrows.py) uses approximate Hedges correction, inverse variance and DerSimonian–Laird pooling. It recovers the printed 971 and 987 totals and pooled estimate. Q is 387.13 versus 387.16 printed. The six-effect exclusion selects on results and is only a stress test. The [Zhang report](https://pubmed.ncbi.nlm.nih.gov/41707731/) describes 57 completers. The plotted SDs of 0.30 produce an effect of −10.62. The abstract alone does not verify the SDs or endpoint.

The negative pooled direction survives every exclusion above. Permuting whole rows without changing their contents would preserve the grand mean exactly. It could still move a large effect from one treatment to another. As in the [safety audit](SAFETYARMS.md), the plotted controls include active comparisons. These calculations cannot establish a common effect against sham or validate any particular treatment ranking.
