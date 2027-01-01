# Could a tenth of a community leave the same genetic signal as everyone?

> **Working simulation · open for review.** AI-assisted comparison of hypothetical histories using published aggregate frequency ranges. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Selection%20among%20specialists). No individual records enter this calculation.

**Yes, under a specific recruitment rule.** Imagine that each generation a tenth of a maritime community takes on work where carrying one copy of a variant increases expected reproductive contribution by 5%. Two copies confer twice that increment. If recruitment is independent of genotype, the average increment per copy is 0.5%. The model then produces the same allele frequency distribution as a community in which everyone experiences a 0.5% increment.

That equivalence says something about what a genetic history leaves out. One community might have skilled underwater foragers supplying many households. Another might spread water work across families. Both could maintain the same network of boat builders, receivers of the catch and marriage partners. **A widespread variant cannot tell us how widely people practised a skill.** The 5% is an invented requirement for this example. Nobody measured that reproductive effect here.

## Two frequencies and a wide target

[Ilardo et al., pp. 9–10 and methods p. 21](https://nielsen-lab.github.io/pdfs/papers/nomads.pdf#page=9) report 37.1% in their Bajau sample and 6.7% in their Saluan sample for rs3008049. Their spleen association lead is rs3008052. [Nearby markers can differ in frequency](DIVERPHASE.md). I keep the paper's PDE10A frequency targets separate from an assertion about a causal variant.

The authors count simulated histories ending inside **both** 99% intervals, 24–51.5% and 1.3–18.8%. They describe this as a likelihood heuristic. I used the same windows in a separate forward model. Each row below starts at 2% in both populations and uses 6,000 runs. Selection operates only in A. The labels A and B indicate the order of the published targets. The social scenarios are hypothetical.

| Exposure in A | Per-copy increment when exposed | Median A | Median B | Both inside intervals |
|---|---:|---:|---:|---:|
| Neutral | 0 | 1.87% | 1.94% | 0 |
| Everyone | 0.5% | 30.08% | 2.10% | 4,434 |
| Random tenth | 0.5% | 2.53% | 1.96% | 0 |
| Random tenth | 5% | 30.08% | 2.10% | 4,434 |
| Tenth with a fixed share of descendants | 5% | 29.51% | 2.10% | 4,286 |
| Everyone for the last quarter only | 2% | 28.62% | 1.98% | 3,385 |

The two identical rows use common random numbers to check the identity at every final replicate. They count as one process. Keeping a tenth of births in the specialist group instead normalises reproductive contributions separately within occupations. This breaks exact equality. [Preferential recruitment of relatives](ISLANDWORK.md) would also change the problem. A tenth of households may have far more or less than a tenth of the reproductive exposure.

## Where the model falls short

The broad intervals admit many histories in which B ends far below 6.7%. As a diagnostic after looking at the results, I counted runs within 2.5 percentage points of 37.1% and one point of 6.7%. None of the 4,434 broad hits in the everyone row meets both tighter criteria. Starting at 3%, another value shown in Figure 6, gives 5,724 broad hits and nine narrow hits. At that starting frequency multiplying both migration rates by twenty gives 5,737 broad hits and 1,265 narrow hits. The dramatic difference in the narrow count is a reason to examine migration assumptions. The multiplier has no independent support here. These counts are neither posterior probabilities nor a fit to the original genome-wide data.

Ordinary neutral drift in this model struggles to reach the broad target. An extreme additional draw of just five diploid founders for A before immediate expansion gives 16 broad hits from a 2% start and 47 from 3%, with no narrow hits. Such a history would also affect the rest of the genome. Without matching that evidence it deserves little historical weight. Conversely, observing zero hits among 1,000 independent trials at one fixed setting, as in the study's grid procedure, gives a one-sided 95% binomial upper limit of 0.00299 at that setting. The simulation step of 0.001 alone cannot establish a smaller upper bound.

## How the calculation works

For frequency p, exposure q and increment s, a genotype with k copies has mean weight 1 + kqs. Random mating gives the next frequency before migration and drift as p + qs·p(1−p)/(1+2qsp). Only the product qs appears. The fixed-share version averages the exposed and unexposed frequencies after separate normalisation. Both calculations average over recruitment before drawing offspring. They omit extra variation in actual role assignments, sex differences, family structure, genetic linkage and changing resource access.

I chose 616 generations from 15,400 years at 25 years per generation. The methods also give a split at 16,100 years. The longer run adds 28 initially neutral generations. Effective sizes change geometrically from 48,670 to 51,267 and 405,050. I use the endpoints in place of fitting growth rates. I interpret the reported scaled migration numbers as fractions 5.48/(4 × 51,267) from A into B and 0.000119/(4 × 51,267) in reverse. Each generation mixes both pools simultaneously, then draws twice the rounded effective size in chromosome copies for each population. Founding draws, where used, precede this history. The primary increment borrows the numerical scale of the paper's 0.005. Its genotype convention is explicit here. The output also halves it. This is a sensitivity model, independent of the authors' MSMS implementation.

Run `sh research/fields/face/replay_diverreach.sh` from the repository root. The [replay](replay_diverreach.sh) verifies a pinned article and regenerates [all 26 scenarios](diverreach.txt) from [the simulation](diverreach.py). [Tests](test_diverreach.py) check genotype weighting, equality, frequency windows and demographic endpoints. [Lean](DiverReach.lean) checks the expected weights and their sums over arbitrary genotype counts. Neither that identity nor a simulated endpoint establishes selection for diving or skeletal gracility.
