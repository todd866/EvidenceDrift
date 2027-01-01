# Could a single episode of Neanderthal contact look prolonged?

> **Working simulation · open for review.** AI-assisted comparison of two public genetic maps. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Recombination%20clock). The most valuable follow-up would use the original map builds, ancient sampling masks and segment caller.

**A map swap readily shifted the date. It rarely produced strong evidence for a long period of contact.** This matters for the [Ranis travel calculation](RANISCLOCK.md). If gene flow continued while people were moving, the average date can precede much of the contact. If the spread of dates arose entirely from measurement, the constraint on leaving a single meeting place would weaken.

A recombination map translates a stretch of DNA into the amount of genetic shuffling expected along it. Long surviving stretches usually indicate more recent contact. A map that consistently shrinks lengths makes a pulse look older. A map that shrinks some and stretches others could also make people who mixed in one generation appear to have mixed over many.

## Try both directions

We generated 400,000 candidate segments from a single pulse 80 generations ago on each of two [stdpopsim maps](https://popsim-consortium.github.io/stdpopsim-docs/main/catalog.html), HapMap II and the sex-averaged 2010 deCODE map, both converted to GRCh38. We measured the same physical endpoints on the other map. A second pass rescaled each measuring chromosome to match the generating map's total genetic length over their common span. This separates disagreement over total length from finer local variation. Neither map is ground truth for Pleistocene people.

After retaining lengths above 0.2 centimorgans we grouped them into batches of 240. The date column is the median fitted single-pulse age. The last two columns count batches in which allowing extended contact increased log likelihood by at least the stated amount.

| Generating → measuring map or control | Generations | Batches | Gain ≥ 4.65 | Gain ≥ 9.3 |
|---|---:|---:|---:|---:|
| HapMap → HapMap | 79.85 | 1,420 | 0 | 0 |
| HapMap → deCODE | 95.56 | 1,347 | 0 | 0 |
| HapMap → deCODE, totals matched | 78.90 | 1,393 | 0 | 0 |
| deCODE → deCODE | 80.03 | 1,419 | 2 | 0 |
| deCODE → HapMap | 64.81 | 1,443 | 6 | 1 |
| deCODE → HapMap, totals matched | 78.18 | 1,403 | 3 | 0 |
| Extended contact, mean 79 and k = 2.4 | 74.88 | 1,342 | 1,167 | 797 |
| Extended contact, mean 81 and k = 2.9 | 76.88 | 1,348 | 997 | 586 |

The last two rows are positive controls generated from the joint time fits in [Sümer et al., Supplementary Table 13.4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11839475.1/41586_2024_8420_MOESM1_ESM.pdf#page=115) without map error. The smaller reported joint statistic is 9.3. We show both 9.3 and half of it because a log likelihood gain and twice that gain are different conventions. These are comparison benchmarks. The [full results](mapclock.txt) also include 2.5, the gain discussed in the supplement, and sensitivity runs at 270 segments or higher cutoffs. The runs reuse simulated material. Their counts cannot be pooled as independent evidence.

**A failed attempt to explain the duration is informative.** Local map disagreement remained substantial after rescaling. For example, among segments longer than the cutoff on HapMap, the middle 90% of rescaled deCODE lengths ranged from 62% to 138% of the generating lengths. Yet none of the 1,393 batches reached even the lower benchmark. A wide range of errors alone tells us little about the shape of the resulting length distribution.

## What can still mimic a long history?

There is an exact ambiguity in the idealised length model. Suppose X has an exponential distribution with rate t, the age of one pulse. If a positive, independent multiplier R converts measured lengths to true lengths, the measured X/R has rate tR given R. Choose R to follow a gamma distribution with shape k+1 and scale 1/k. Then tR has exactly the segment-age distribution under the [Iasi, Ringbauer and Peter extended model](https://pmc.ncbi.nlm.nih.gov/articles/PMC8557420/). The two constructions have identical measured length distributions even after a cutoff. This is a deliberately chosen error distribution with mean above one. The empirical map swaps need not produce that form or independence.

The simulations address one specific rival to prolonged contact. The [ancient genome study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11839475/) used an African American map and deCODE. Our pair differs and our simulations start with known endpoints. Uncertain ends, missed short segments, merged calls, selection, shared genealogy and uneven coverage could affect the result. The two positive controls also favour our fitting family by construction. The frequencies above give no probability that the historical contact was prolonged. Repeated meetings, movement and later exchange through neighbouring groups remain possible. No map comparison locates those meetings in the Gulf or establishes where technology spread.

## How to reproduce it

The [simulation](mapclock.py) integrates interval rates on all 22 autosomes. It draws starts uniformly in generating genetic distance over the shared physical span, reserving 16 cM at the right edge. One draw per direction exceeded that buffer and was discarded. Rates are constant between map markers. We use 240 and 270 as illustrative batch sizes near the scale suggested by the single-exponential fits in Supplementary Table 13.2. For example, the deCODE log likelihoods 393.45 and 401.67 divided by log(rate) − 1 at rates 80.78 and 77.26 imply approximately 116 and 120 segments. These sizes assume independent calls.

For a migration-time gamma density with mean t and shape k, segments are weighted by age, giving shape k+1. Conditional on length exceeding c Morgans, the excess has a Lomax distribution with shape k+1 and scale k/t+c. The code profiles scale for nine k values from 2 to 100 and includes the single pulse. The finite grid can miss an intermediate optimum. [Tests](test_mapclock.py) compare the profile to separate scalar optimisation of the unconditioned density divided by survival, integrate over segment ages and check a known doubling of rates. [Lean](MapClock.lean) checks a scaling identity and the batch fraction bounds at 4.65 given the printed counts.

Run `sh replay_mapclock.sh` here with curl, uv and elan. The script downloads the two archives, checks SHA-256 digests, reproduces the report with seed 97013 and runs the checks. No individual genome data are needed.
