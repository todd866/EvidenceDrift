# How much does the extraction change the comparison?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FGRISELDA.md). Please use public evidence only.

[The 2018 network meta-analysis](https://pubmed.ncbi.nlm.nih.gov/29477251/) released [GRISELDA version 2](https://doi.org/10.17632/83rthbp8ys.2). The [screen](griselda.py) verifies the workbook against the publisher's SHA-256 and reads cached values in DATA. It retains fractional estimates and skips nonnumeric pairs, including stars. Results below describe direct comparisons. They do not reproduce network estimates or rankings.

## One trial, two representations

In [the review's acute window](NESTING.md), protocol E-1721 contributed 38/99 versus 34/98 responses and 52/99 versus 35/98 remissions. GRISELDA rows 612–613 specify eight weeks and mark all four counts imputed. They give 35 versus 40 responders and 20 versus 23 remitters. The recorded completer-plus-imputed Ns are 59 and 60. The review's exact acute visit remains unverified. No original acute figure was recovered. These estimates cannot adjudicate the review's source numbers.

Keeping randomised denominators, comparator orientation and the [same pooling method](check.py), we can separate a change in extraction from a change in study set. OR above one favours mirtazapine over paroxetine.

| Input | Response OR (95% CI) | Remission OR (95% CI) |
|---|---|---|
| Three Cochrane comparisons | 1.27 (0.94–1.70) | 1.58 (1.16–2.15) |
| Same three, E-1721 replaced by GRISELDA estimates | 1.14 (0.83–1.56) | 1.27 (0.91–1.77) |
| All five direct GRISELDA comparisons | 0.95 (0.65–1.37) | 1.15 (0.86–1.55) |

The first two trials match exactly on both outcomes. Substitution alone moves the remission p-value from .0035 to .1682. A different visit, analysis population, imputation or threshold could contribute. The two extra trials are E-1569 and E-1639. Separately, rows 636–639 preserve the two fluvoxamine protocols [previously traced to a combined review row](STRATA.md).

## A warning lost in the data

Among 1,199 arms in 522 distinct study IDs, 976 supplied numeric counts of both total withdrawals and side-effect withdrawals. Only row 644 (E-1639, mirtazapine) gave more side-effect withdrawals than total withdrawals, one versus zero. The [2011 IQWiG report, Table 36 and footnote j, PDF pp. 159–161](https://www.iqwig.de/download/a05-20c_abschlussbericht_1-1_bupropion_mirtazapin_und_reboxetin_bei_depressionen.pdf#page=159) explicitly warns of conflicting trial-report entries. [Table 113, PDF p. 374](https://www.iqwig.de/download/a05-20c_abschlussbericht_1-1_bupropion_mirtazapin_und_reboxetin_bei_depressionen.pdf#page=374) records one withdrawal due to adverse events. The workbook carries both values without the warning in that row. This does not establish the extraction route or what analysts knew.

[Lean](Dropout.lean) checks incompatibility under a shared population, window and withdrawal definition. The five-study Mantel–Haenszel OR for all-cause dropout moves from 0.838 to 0.849 if the zero becomes one, or 0.867 excluding that trial. The discrepancy matters little to that point estimate.

Of 1,031 arms with numeric response and remission, 17 across 11 study IDs had more remitters. This is a screening flag only. Different measures, thresholds, baselines and imputation can break containment. None of 1,091 numeric response or 1,041 numeric remission counts exceeded randomised N. No estimate of field-wide error prevalence follows.

Working note. Retain both sources and their qualifiers. Independent verification pending.
