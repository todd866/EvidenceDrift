# Can two measures of coercion agree across countries and classify different patients?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCOERCION_PAIRS.md). Please use public evidence only.

Two 2007 conference abstracts give different kinds of evidence. Keep them separate. Neither publishes a paired classification table.

## A site where the margins force disagreement under common coverage

[Kjellin, EUNOMIA](https://doi.org/10.1186/1471-244X-7-S1-S99) reports centre ranges for involuntarily admitted patients at admission. The MacArthur Perceived Coercion Scale (MPCS) classified 77–98% high. The Coercion Ladder classified 53–98% high. The abstract labels the cut points “=3” and “=5”. We retain its high category without supplying an inequality or rescoring anybody. Staff ratings and later stay ratings are separate.

Take the centre reporting 53% on the ladder. Provided that centre contributed to both ranges, its MPCS percentage was at least 77%, regardless of where the MPCS minimum occurred. Allowing half a percentage point rounding on each, at least 76.5% of MPCS respondents were high and at least 46.5% of ladder respondents were outside high. If both refer to one eligible patient roster at the same point, these subsets must overlap whenever their sizes sum to more than the roster size.

| Minimum share of that roster answering each instrument | Minimum share of roster high on MPCS and outside high on ladder |
|---:|---:|
|100%|23%|
|95%|16.85%|
|90%|10.70%|
|85%|4.55%|
|80%|0%|

[Lean](CoercionPairs.lean) checks the inclusion-exclusion calculation. For response fractions m and l the lower bound is max(0, .765m + .465l − 1). Missingness can be selective. The abstract gives no centre denominators, confirmation of common response sets, or explicit identification of the rater for that particular ladder range. The bound concerns patient disagreement only if both classifications use patients' answers. These are conditional limits for one centre. No observed Europe-wide discordance rate follows. The voluntary interview sample was already selected using the MPCS screening result, making it unsuitable for a naive population agreement estimate.

## What does the Nordic kappa identify?

[Høyer](https://doi.org/10.1186/1471-244X-7-S1-S143) describes 928 interviews, similar country patterns, Pearson r = .648 and kappa = .404. The abstract gives no paired denominator, coding for kappa, weighting scheme or margins. It uses “MPLS” once in the results. Treating that as MPCS is an interpretation.

[Python](coercion_pairs.py) verifies both archived abstracts and asks what **kappa alone** would imply if all 928 interviews entered an ordinary binary Cohen kappa rounded to three decimals. Exhaustive enumeration gives 35,738 tables up to swapping instruments. The following are mathematical witnesses in the order both high, first only, second only, neither.

| Witness | Cells | Discordant |
|---|---|---:|
| Minimum | 6, 9, 8, 905 |17/928 (1.8%)|
| Maximum | 317, 307, 0, 304 |307/928 (33.1%)|

These extremes need not fit the continuous correlation, actual distributions or thresholds. They show why the reported kappa alone cannot be entered as a patient disagreement percentage. The [2012 review's between-study instrument odds ratio](COERCION_ODDS.md) cannot fill in those cells either.

For a direct audit recover counts by centre, legal status, time and rater, with each instrument coded high, other or missing. Then inspect the actual items and accounts of discordant patients before attributing disagreement to an error in either instrument.

[How patient, clinician and adjudicator reports diverge](LIDZ_PRESSURE.md)
