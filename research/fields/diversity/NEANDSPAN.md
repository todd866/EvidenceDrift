# Would two encounters look like 20,000 years of contact?

> **Working simulation · open for review.** AI-assisted comparison of hypothetical histories of human ancestry in Neanderthals. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Early%20contact%20duration). A useful extension would run the original ten genetic summaries on simulated histories with different contact durations.

[What changes with a genome from inside the contact period?](NEANDWINDOW.md)

**Two short bursts of gene flow can leave almost the same distribution of ancestry lengths as sustained contact.** In a deliberately matched example, even a classifier given both histories and all their parameters would choose correctly at most 50.93% of the time using the simulated length counts. Chance is 50%.

For a reconstruction of life around 100,000 years ago, that leaves room for very different social histories. Neighbouring groups could maintain ties across generations. Alternatively, groups could meet during separate expansions and lose contact in between. Even steady contact need not produce steady gene flow. People could share food, routes and techniques much more often than they had children together.

## What we compared

[Li and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC12885488/) find support for early modern human ancestry in Neanderthals. Their strongest later contributions on a discrete grid are 0.5% at 100,000 and 120,000 years ago for two different Neanderthal lineages. Our [audit of their simulations](NEANDRETURN.md) found considerable uncertainty in recovering both date and fraction. Here we ask a different question about duration.

We spread a total contribution of 0.5% evenly over 120,000–100,000 years ago. Every alternative contributes the same amount. All include a separate 5% contribution at 200,000 years. Compare that extended history with **one alternative at a time**, giving each history equal prior probability.

| Alternative for the later contribution | Estimated optimal accuracy |
|---|---:|
| One burst at 100,000 years | 98.0% |
| One burst at 120,000 years | 98.0% |
| One burst at 110,000 years | 62.1% |
| One burst at 109,000 years | 59.3% |
| Two equal bursts at about 104,226 and 115,774 years | 50.6% |
| Three weighted bursts at about 102,254, 110,000 and 117,746 years | 50.02% |

The first two alternatives are easy to reject in this experiment because they shift the average time substantially. Allowing an intermediate date removes most of that advantage. The point at 109,000 years minimises the distance between predicted count distributions on a 100-year grid. These are constructed dates, with no claim to archaeological precision.

![The accuracy bound dips near the middle of the contact interval. The older sample retains more information about duration in these examples.](neandspan.png)

The chart shows upper bounds for **single bursts**. The dotted line marks the interval midpoint. For the wider 130,000–96,000-year interval discussed as a possible travel window by Li and colleagues, the closest single burst is at 110,500 years. Estimated accuracy rises to 71.9%. Two matched bursts reduce it to 53.2%. The choice of travel window does not locate the contact.

## Why the dates matter

Recombination breaks inherited segments into shorter pieces. The clock stops at the death of the sampled individual. A contribution 110,000 years ago has 30,000 years to break up in an 80,000-year-old sample and 58,000 years in a 52,000-year-old one. Both can preserve the same average contribution with different length distributions.

Take a uniform interval with midpoint m and half-width h. Two equally weighted bursts at m ± h/√3 have the same mean, variance and third central moment. Three bursts at m and m ± h√(3/5), with 4/9 of the contribution at the centre and 5/18 at each end, match through the fifth moment. The length predictions vary smoothly with time. Matching these moments makes them particularly close. These are examples chosen to be hard to distinguish. They say little about how common such histories were.

## What the simulation sees

We draw on [work on extended admixture](https://pmc.ncbi.nlm.nih.gov/articles/PMC8557420/) and use a simplified rare-ancestry model in the human-to-Neanderthal direction. For a contribution of fraction f made g generations before a sample, the expected number of segments at least x Morgans long is

```
60 f g exp(−g x)
```

This assumes 60 Morgans of diploid map length, 25 years per generation and exponential lengths with mean 1/g Morgans. Contributions add without replacement of earlier ancestry. Bin counts are independent Poisson variables, with expected counts obtained by differencing adjacent tails. Uniform contact uses 32-point Gaussian quadrature. We pool the two episodes within each sample and keep the two samples separate.

We start at 0.05 centimorgans, use bins 0.005 centimorgans wide and pool lengths above 2 centimorgans. Li et al. use a 0.05 centimorgan threshold for shared segments called by IBDmix. Our ideal ancestry tracts have a different definition. The simulation treats the samples as independent, ignores drift, selection, common genealogy, masking and calling errors, and omits the paper’s divergence and allele-sharing statistics. **The bound applies only to these simulated observations.** We have not measured the power of their full method against prolonged contact.

## Verification

For two vectors of expected counts a and b, define D as the sum of squared differences between their square roots. The sum of square roots of paired probabilities for independent Poisson counts is exp(−D/2). Applying Cauchy–Schwarz to the difference of the two probability distributions bounds optimal equal-prior accuracy by

```
(1 + √(1 − exp(−D))) / 2.
```

We also estimate accuracy by drawing 10,000 observations under each history and averaging the larger of the two posterior probabilities. In the main two-burst example D is about 0.000343. In the closest single-burst comparison the 61.88% bound changes by less than 0.01 percentage points with fivefold finer bins or twice as many quadrature points. The [report](neandspan.txt) also varies the cutoff, removes the older contribution and considers extra independent sample pairs.

Run `sh replay_neandspan.sh` here with curl, uv and Lean via elan. The [analysis](neandspan.py) checks the two published peak settings via the [supplement reader](neandreturn.py). All length observations are synthetic. [Tests](test_neandspan.py) verify moment matching, tract totals, the effect of common background and direct probability summation in small cases. [Lean](NeandSpan.lean) checks only the first moment and the rounding of the symmetric offsets.
