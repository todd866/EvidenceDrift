# Can three communities be compared on the same ancestry distribution?

> **Working reanalysis · open for review.** Published counts only. AI-assisted, with a second Gemini calculation for the upper two quartiles at one compatible count allocation. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new).

**The answer changes with the population we want to describe.** In the observed samples, Salvador had the weakest association between self-identification and ancestry quartile. This ordering survives a comparison confined to the upper two quartiles with equal weights. A comparison giving equal weight to all four quartiles could place Salvador anywhere in the ordering once we allow uncertainty about two poorly sampled groups.

The [original reconstruction](LABELMAP.md) enumerates 13 integer tables consistent with the row totals and printed percentages in [EPIGEN Brazil, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5386196/#t2). The quartiles rank one estimated ancestry component using thresholds shared by all three cohorts. Each quartile has a distribution over three reported identities. Different recruitment and migration histories could change the proportions in each quartile even if every within-quartile distribution stayed fixed.

## Compare where observations exist

| Cohort | Q1 | Q2 | Q3 | Q4 | Observed information, bits | Equal Q3 and Q4, bits |
|---|---:|---:|---:|---:|---:|---:|
| Pelotas | 1,136–1,138 | 1,092–1,094 | 724–725 | 578–580 | 0.530–0.533 | 0.507–0.515 |
| Bambuí | 326 | 369 | 626 | 121 | 0.240 | 0.299 |
| Salvador | 0 | 1 | 112 | 763 | 0.084 | 0.185 |

The last column asks how much knowing the quartile reduces uncertainty about the label if we draw Q3 or Q4 with equal probability. It is the Jensen–Shannon divergence between their label distributions. It changes both the included range and weights relative to the preceding column. Equal bin weights still leave possible differences in ancestry within bins. None of these measures is a genetic distance between individuals.

## How the geometry changes the question

Let p and q be the three label frequencies in Q3 and Q4. Total variation, half the sum of absolute differences, measures the largest probability change for any set of labels. Fisher–Rao distance measures angular separation on the probability simplex. Mapping each probability to twice its square root puts the distribution on a sphere of radius two, giving distance 2 arccos(Σ√(pᵢqᵢ)) in radians, extended to zero cells by continuity.

| Cohort | Total variation | Fisher–Rao distance |
|---|---:|---:|
| Pelotas | 0.735–0.738 | 1.833–1.852 |
| Bambuí | 0.439 | 1.478 |
| Salvador | 0.443 | 1.047 |

Bambuí and Salvador look nearly tied by total variation. The other measures separate them more. Bambuí has a zero count for one category in Q3 and 36 of 121 in Q4. An observed zero need not be a population zero. The slight reversal in total variation is a numerical observation with no claim of statistical significance.

## Why reweighting all four quartiles fails

With equal weights on all four, the empirical distributions give **0.631–0.636 bits for Pelotas** and **0.411 for Bambuí**. Salvador has no Q1 observations and a single Q2 observation. Reweighting cannot supply Q1. If Q2 receives one quarter of all mass through one observation, the usual weight-based effective sample size 1/Σwᵢ² is at most 16 even if every other quartile were well sampled.

| Salvador assumptions for the hypothetical comparison | Smallest possible information | Largest |
|---|---:|---:|
| Take the lone Q2 observation as the exact distribution, vary Q1 | 0.542 bits | 0.952 bits |
| Hold only Q3 and Q4 fixed, vary Q1 and Q2 freely | 0.093 bits | 0.952 bits |

Treating one observation as definitive puts Salvador above Bambuí even at the lower bound. Letting both distributions vary admits the opposite conclusion. The second row is a sensitivity envelope deliberately ignoring the lone observation. It is not a confidence interval. All ranges hold the better-sampled frequencies fixed apart from printing precision.

**Derivation.** For k known and m unknown equally weighted bins, split the information by whether the bin is known. The chain rule gives the known-bin contribution k/(k+m) times its internal information, plus the unknown-bin contribution and the information about membership in the known set. Both extra terms vanish if each unknown distribution equals the mean of the known distributions. This attains the lower bound. For fixed bin weights, mutual information is convex in the conditional probabilities by joint convexity of relative entropy. Each possible completion is a mixture of deterministic completions, so at least one vertex attains the maximum. We evaluate all three or nine vertices.

## Implication for study design

First choose whether the question concerns local histories as observed or how identity varies at similar ancestry values. The former needs representative local sampling. The latter needs overlap across sites, comparable ages, continuous ancestry estimates with uncertainty and a common measurement of self-identification. Check the feasibility of sampling the absent range before promising a full comparison. If that range is genuinely absent, a comparison confined to overlapping values has a clearer interpretation. Collecting additional Q4 records alone cannot identify a missing Q1 distribution.

Run `sh replay_quartilemix.sh` here with Python 3, curl, sha256sum and elan. [Replay](replay_quartilemix.sh) pins the source XML and calls the [original count enumerator](labelmap.py), [analysis](quartilemix.py), [report](quartilemix.txt), [tests](test_quartilemix.py) and [Lean](QuartileMix.lean). Lean checks integer arithmetic for the lower bound conditional on the decomposition, weight concentration and the total variation ordering. The information identities and convexity argument are written mathematics.
