# Can a trial summary tell us who stayed better?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTWOWAVES.md). Please use public evidence only.

[Dunlop and colleagues](https://pubmed.ncbi.nlm.nih.gov/2236453/) reported little difference in average improvement in mild depression, yet found a favourable pattern of persistent or delayed persistent response on fluoxetine. These claims can coexist. How much of the second claim could a reader recover from the first?

**Even adding the full score distribution at each visit and the correlation between visits can leave the treatment ranking undecided.** This is a mathematical result about a two-visit definition. We have not replicated the authors' pattern analysis or established that their conclusion was wrong.

## What the FDA tables actually show

The [Cipriani dataset](https://doi.org/10.17632/83rthbp8ys.2) links Dunlop 1990 to Study 62a. The abstract describes 372 people randomly assigned with baseline Hamilton scores 15–19. The [FDA review, p. 83](https://digitalcollections.ohsu.edu/record/3293/files/fdadrug_22.pdf#page=83) describes 381 assigned in the mild stratum, scores 14–19, with nine omitted after missing visit three. The 372 thus match the analysis population. Whether anyone actually scored 14 remains unclear.

The table gives improvement over placebo in Hamilton points. Each cell shows **mild / moderate**. Positive values favour fluoxetine. The weekly analyses use those observed at the visit. The endpoint carries forward the last available score. See FDA [tables 5](https://digitalcollections.ohsu.edu/record/3293/files/fdadrug_22.pdf#page=91), [11](https://digitalcollections.ohsu.edu/record/3293/files/fdadrug_22.pdf#page=97), [17](https://digitalcollections.ohsu.edu/record/3293/files/fdadrug_22.pdf#page=105) and [23](https://digitalcollections.ohsu.edu/record/3293/files/fdadrug_22.pdf#page=111).

| Dose | Week 3 | Week 6 | Carried forward |
|---|---:|---:|---:|
| 20 mg | +0.02 / +1.90 | +0.49 / +4.28 | +0.41 / +4.09 |
| 40 mg | −0.86 / +2.38 | +0.85 / +3.38 | +0.22 / +3.89 |
| 60 mg | −1.11 / +0.61 | +1.27 / +3.92 | −0.43 / +1.51 |

The moderate group has a larger estimated advantage in all nine comparisons. In the mild group the largest estimate shifts from 60 mg at week six to 20 mg with carry-forward. These are correlated descriptive contrasts from one trial with [differential attrition](PROTOCOL62.md). They do not establish a treatment interaction or an optimal dose.

## What those tables cannot settle

For illustration count a person as responding at both visits if their Hamilton score falls by at least half at weeks three and six. This allows relapse between assessments. It excludes delayed responders. Count missing visits as failing this criterion.

The [integer examples](twowaves.py) match the mild 20 mg and placebo sample sizes and printed baseline and improvement means at both visits and the carried endpoint. They also match the review's **imputed** endpoint responder counts of 41 and 21. These are synthetic examples. They do not enforce review SDs, intermediate weekly scores or individual withdrawal dates.

| Synthetic group | Responded at both visits | Among those observed at both |
|---|---:|---:|
| Fixed placebo | 9/56 (16.1%) | 9/36 (25.0%) |
| 20 mg, first arrangement | 14/107 (13.1%) | 14/68 (20.6%) |
| 20 mg, second arrangement | 21/107 (19.6%) | 21/68 (30.9%) |

The same reversal occurs under either denominator. The 107 and 56 are the review arm totals after the initial exclusions. All eight integer counts from 14 through 21 are feasible. These examples establish possibility, not probability or sharp bounds.

## Four people make the difference

Take four people who all started at 17. List their improvements at weeks three and six.

* Before the exchange, the pairs are (6,11), (10,5), (4,2), (8,8).
* After it, the pairs are (10,11), (6,5), (8,2), (4,8).

Each visit retains exactly the same values. The sum of products stays at 188. Only the second arrangement has anyone responding at both visits. With 17 other successes fixed, this single exchange moves 17/107 below 9/56 to 18/107 above it.

[Lean 4.34.1](TwoWaves.lean) proves that no rule using every additive marginal summary and the cross-product of this block always gets the ranking right. The Python check embeds the exchange in the larger groups and verifies the marginal counts and all pairwise second moments separately within each baseline and missingness group. Lean does not validate the source transcription or the clinical definition.

For this question the missing datum is small. Publish the count meeting the response criterion at both visits by arm, alongside the numbers missing each visit. For the paper's richer trajectory claim, readers would also need its pattern definitions, visit histories or transition counts sufficient to apply them, and handling of early exits.
