# How much evidence for returning to work comes from people already absent?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FGUIDELINE.md). Please use public evidence only.

[WHO recommendation 11](https://www.ncbi.nlm.nih.gov/books/NBK586381/) concerns people absent for mental health reasons. It conditionally supports considering clinical care with or without work-directed care, with low certainty. This audit covers one comparison informing it, combined care versus usual care in depression.

[WHO's evidence profile, pp. 186–187](https://iris.who.int/bitstream/handle/10665/363102/9789240053076-eng.pdf#page=186) cites Nieuwenhuijsen et al. and matches three [Cochrane forest plots, printed pp. 154–155](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=158) in study counts, group totals and point estimates. The review allowed workers still at work. Returning from absence and preventing absence are different policy questions.

## Rerun by eligibility

We split by the review's trial descriptions. Require current full or partial sickness absence at entry for the restricted set. This is an exploratory trial-level restriction. It neither selects individual participants from mixed trials nor verifies the cause of each absence.

* Required — Hees 2013, Schene 2006, Finnes 2017, Vlasveld 2013 and Volker 2015. Each specified an absence fraction or duration.
* Other — Geraedts 2014 explicitly excluded current sick leave. Lerner 2012, 2015 and 2020 recruited employed people with work limitations. Kaldo 2018 used an employed sample with a minority on long-term sick leave. Some people in this stratum could still qualify for the policy.

[Recalculation](guideline.py) uses RevMan-style random effects refitted per subset, retaining original coding for comparability. Standardised differences and 95% intervals below. A negative value favours combined care under the review's convention. Counts vary by outcome.

| Outcome | Original | Absence required | Other |
|---|---|---|---|
| Days absent | 9 trials, 1292, −0.254 [−0.384, −0.124] | 5, 507, −0.188 [−0.367, −0.010] | 4, 785, −0.312 [−0.531, −0.092] |
| Depressive symptoms | 8 trials, 1091, −0.252 [−0.491, −0.012] | 4, 306, −0.005 [−0.317, +0.307] | 4, 785, −0.444 [−0.706, −0.183] |
| Work functioning | 5 trials, 926, −0.187 [−0.431, +0.057] | 2, 168, −0.071 [−0.387, +0.245] | 3, 758, −0.267 [−0.647, +0.114] |

The four trials requiring absence supplied 44.1% of the original symptom weight. Their pooled estimate is imprecise. The difference between strata is 0.439 SD, approximate two-sided normal p=.034 using separate heterogeneity estimates. Across three exploratory tests this misses .05/3. Eight of 70 balanced partitions have absolute gaps at least this large. This rank describes sensitivity to partitioning, with no assumption of random allocation of trial designs. Removing one study at a time leaves gaps of 0.348–0.597. Three of the other four symptom studies were Lerner trials. Programme, setting, comparator and recruitment are confounded. No causal treatment interaction with individual leave status follows.

## Two separate direction checks

1. The [indexed WHO annex, p. 187](https://iris.who.int/bitstream/handle/10665/363102/9789240053076-eng.pdf#page=187) renders the work-function upper limit as 0.06 lower. Cochrane reports 0.06 higher, reproduced as +0.057. The [Lean check](Guideline.lean) shows the negative upper endpoint is impossible for a symmetric interval given the rounded centre and lower endpoint. Visual confirmation of the annex remains pending. The WHO narrative explicitly treats the result as nonsignificant.
2. [Kaldo Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5749311/) reports ability of 7.2 versus 7.1. Cochrane's characteristics section (printed p. 82) recognises higher is better, yet Analysis 1.4 puts +0.04 on the usual-care side. Reversing that contrast alone yields −0.2045 [−0.4100, +0.0011]. Also reversing Finnes, which the review identifies as work ability, gives −0.2007 [−0.4088, +0.0075]. Treat the latter as sensitivity pending original-scale verification. Neither interval excludes zero. Rounding to two decimals obscures the first result.

The practical distinction is that the restricted evidence still suggests fewer absence days, while the symptom estimate is close to zero and uncertain. WHO also considered other comparators, conditions, feasibility and preferences. This analysis cannot determine how the panel would have voted. It gives no basis to claim that a table error changed a recommendation.

Pending independent verification. [Related visit audit](ABSENCE.md).

[Which arms did Cochrane use for the exercise comparison?](KALDO.md)
