# How often does including costs outside health care change a depression decision?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FDEPRESSION_PERSPECTIVE.md). Please use public evidence only.

[The review, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7510122/) covers 2008–2018. Its 92 rows represent estimates from 53 articles, including models, repeated comparisons and different interventions. It predates the [PoMeT economic paper](POMET.md). Societal costs may include lost productivity, informal care or both.

[Python](depression_perspective.py) reads the original XML, expands spanning cells, preserves the footnoted exclusion and checks the original-currency increments. The published headline counts reproduce.

| Weighting | Changed cost-effectiveness quadrant | Changed decision as counted by authors |
|---|---:|---:|
| All rows | 22/92 (23.9%) | 9/92 (9.8%) |
| One copy of HTA-SADD | 21/89 (23.6%) | 9/89 (10.1%) |
| Articles containing at least one change | 17/53 | 7/53 |
| Mean within-article fraction, each article weighted equally | 23.5% | 12.3% |

A quadrant change can simply turn a worthwhile purchase into a saving. The nine decision flags comprise five gains and four losses. None of these rates measures actual adoption, patient benefit or the probability of a reversal in an independent trial.

## Six estimates from one randomisation

Rows 9–11 ([Banerjee report](https://www.ncbi.nlm.nih.gov/books/NBK260362/)) and 61–63 ([Romeo paper](https://doi.org/10.1192/bjp.bp.112.115212)) cover the same three-arm HTA-SADD trial in dementia. All three pairs match on both original cost differences, both QALY differences and the threshold. Converted euro ratios differ. The trial reports themselves are legitimate separate publications.

Even within one report, subtracting the first comparison from the second gives the third exactly at printed precision. This holds for costs (£404 − £693 = −£289 and −£1106 − £705 = −£1811) and QALYs (.05 − .03 = .02). [Lean](DepressionPerspective.lean) checks the resulting identity for every integer willingness-to-pay threshold. Six rows contain two algebraically free contrasts, themselves sharing a comparator. Removing the repeated report barely moves the headline. Other trial families were not exhaustively linked.

## A cheaper intervention that loses health

Row 25, [Gerhards et al.](https://doi.org/10.1192/bjp.bp.109.065748), is marked YES with footnote c and excluded because costs and health both decline. The inequality reverses when dividing by negative health gain. Net monetary benefit avoids division. At €80,000 per QALY and the printed .01 QALY loss, €484 saved gives −€316 and €1787 saved gives +€987. This row would add a favourable switch under those inputs.

The exact loss matters. The switch requires a loss strictly between 484/80000 and 1787/80000 QALYs. A loss of .006 also displays as .01 and gives two favourable decisions. Row 21 illustrates the danger. Its printed .02 loss makes €1631 saved look worthwhile by €31, but its reported ratio of €70,180 saved per QALY lost falls short of €80,000. Do not silently replace the review count with a recalculation from rounded health values.

## Which comparisons were actually decidable?

Twenty-three rows have no numerical threshold. In 18, the printed signs fix the same decision across perspectives for any nonnegative threshold. For rows 13, 24, 28, 51 and 52 a nonempty range of thresholds produces a switch. All five carry NO. Nine flags among 69 rows with a stated threshold is 13.0%, a different denominator with its own selection effects.

Rows 69 and 70 account for two of the five favourable flags. The review identifies [Sado et al.](https://doi.org/10.1080/00048670902873664) as a Japanese model in yen. Table 2 reports healthcare ratios of ¥342,638 and ¥913,700, converted to €2887 and €7700. Its threshold column says 30,000 without a row-level currency label. Comparing to ¥30,000 yields two switches, comparing to €30,000 yields none. The primary abstract also reports different healthcare ratios (¥268,550 and ¥537,100). The review allows recalculation. The original threshold units and model scenario need tracing before accepting or reversing these two labels.

For an evidence system, store the trial, report, contrast, threshold currency and price year, signed increments and available precision separately. Preserve an unresolved decision when those fields cannot settle it.

[Trace every reported funding switch back to primary sources](DEPRESSION_SOURCES.md)
