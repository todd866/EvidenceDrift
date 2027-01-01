# Which ancestral branch was closer to Neanderthals?

[Follow-up with the released cobraa-path decoder](PATHCONTROL.md) checks both the divergence gap and the frequency of low-A regions. The fixed-tree example below produces too few low-A regions with that decoder.

> **Working reanalysis · open for review.** AI-assisted digitisation and sensitivity analysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Archaic%20affinity). The most useful check would rerun the original ancestry decoder on simulated genomes with known local mutation rates and archaic relationships.

The [80/20 study](https://www.nature.com/articles/s41588-025-02117-1) proposes that the larger ancestral branch, A, also gave rise to the ancestors of Neanderthals and Denisovans. **I recover a substantial association in both panels of Figure 5. Its interpretation depends on whether sorting DNA by inferred ancestry also sorts it by other causes of divergence.**

The distinction matters for geographical reconstructions. Even if A gave rise to both archaic groups, the later presence of their descendants in Eurasia tells us little about where A lived when it separated from B. It gives no reason to assign the smaller 20% to Eurasia by default. The [comparison of deep structure with free mixing](COBRAAFIT.md) is a separate result.

## What is actually on the graph?

The authors used seven African-ancestry genomes and compared 10 kb regions with two archaic genomes. Their horizontal axis estimates the share of the two human DNA copies in a region derived from A. A region with one copy from each source should score around one half. The smallest displayed score is about 0.417. There is no cluster near zero from which to read off a distance for B alone.

I extracted the centres of 3,142 plotted markers from [Figure 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC11985351.1/PMC11985351.1.pdf#page=6). The caption describes subsampling. These are plotted marks, not independent genomic observations. One Altai marker above the plotting frame is excluded and has no effect on either selected group. Eleven Denisovan points within 0.001 differences of zero on the negative side were rounded to zero. I chose two bands to compare regions near half A with those near all A.

| Archaic comparison | A score below 0.60 | A score at least 0.90 | Difference in means |
|---|---:|---:|---:|
| Altai Neanderthal | 19.89 differences per 10 kb (283 marks) | 11.19 (922) | 8.70 |
| Denisovan | 20.31 (285) | 11.23 (922) | 9.08 |

The mean scores in the bands are approximately 0.508 and 0.977 in both panels. Each of the seven plotted series gives the same direction in both comparisons. The two panels share modern genomes and much of the archaic genealogy.

## How strong would a connection to A have to be?

Here is a deliberately restrictive model I added. Let q be the share of archaic ancestry from A in a two-source mixture. This differs from the fraction of A ancestry in present-day humans. Suppose the archaic source is independent of the human source at a locus, with the same q in both bands. Suppose cross-source distance C is the same in either direction and within-source distances are between zero and C. All three distances must be stable across bands. The expected distances for human A and B copies then obey

    D_A = q W_A + (1−q) C ≥ (1−q) C
    D_B = q C + (1−q) W_B ≤ C

Take the plotted scores as calibrated group means a and b, with a < b. Treat the observed divergence means L and H as expectations at those scores. Linear mixing gives L = a D_A + (1−a) D_B and likewise for H at b. Since D_A ≥ (1−q) D_B, the conditional requirement is

    q ≥ (L−H) / (b L−a H).

The result is 0.633 for Altai and 0.642 for Denisovan. **These are sensitivity thresholds under the stated assumptions, not estimated archaic ancestry proportions or statistical confidence bounds.** The calculation uses the two observed bands but still depends on a linear relationship extending to the unobserved endpoint. The original paper did not fit this mixture.

* Widening the bands to below 0.70 and at least 0.80 gives 0.631 and 0.641. Omitting scores below 0.50 or at least 0.99 gives 0.600 and 0.620.
* Allowing the mean A scores to shift by up to 0.10 in the least favourable direction gives 0.568 and 0.577. With only the ordering of the bands, allowing actual means of zero and one reduces the requirements to 0.437 and 0.447.
* Holding the high-A divergence fixed, the low-A mean would need an extra 3.57 or 3.93 differences per 10 kb from other causes to admit q = 0.5. If the two means can move equally in opposite directions, the corresponding changes are just 1.45 and 1.60 each.

## Can sorting manufacture an association?

The study's decoder uses the pattern of sites where the two modern human copies differ. The archaic comparison also uses a randomly sampled human copy. A mutation unique to one human copy contributes to the first statistic and has a one-half chance of contributing to the second. A shared input can correlate them even with a fixed genealogy.

I simulated 400,000 windows per setting on one tree with no A or B. Two modern tips each receive independent Poisson mutation counts averaging five, and the remaining path to the archaic averages nine. These are illustrative counts chosen near the scale of the graph. I put the 18% of windows with the most differences between modern copies into the low-A proxy group and the 59% with the fewest into the high-A proxy group. Those shares approximate the plotted band sizes. Random noise breaks ties. This deliberately direct sorting rule is a stress test. It bypasses the actual hidden Markov model, which uses information from neighbouring sites as well.

| Variation in a shared local mutation multiplier | Same-site divergence gap | Gap using fresh sites with the same multiplier |
|---|---:|---:|
| None | 3.45 | −0.02 |
| 10% | 4.24 | 0.93 |
| 20% | 6.30 | 3.33 |
| 30% | 9.17 | 6.58 |

The multiplier is lognormal with mean one and the indicated coefficient of variation. With a constant rate, the expected gap is half the difference in the two groups' average modern heterozygous counts. Independent sites remove it. With variable rates, sorting can also select faster-mutating windows, and even independent sites carry that effect. The 30% example matches the scale of the observed contrast. We have no calibration establishing that this much residual variation occurs in the study, or that its decoder sorts windows this strongly. The toy experiment does not explain the complete joint distribution or undo the separate evidence for deep structure.

A stronger analysis would run cobraa-path unchanged under known A, B and symmetric archaic histories, preserving recombination, masking and local rate variation. Split the sites used for decoding and comparison, then check whether the association survives matching on independently estimated local rates. The simulation shows why splitting sites alone can be insufficient.

## Replay

Run `sh replay_archaiclink.sh` here with curl, uv and elan. The [code](archaiclink.py) uses the [existing hash check](cobraafit.py) for the public PDF. [Output](archaiclink.txt) includes thresholds and the full simulation sweep. [Tests](test_archaiclink.py) solve the mixture equations independently and check the fixed-rate control. [Lean](ArchaicLink.lean) checks only the equal-mixture inequality and a conservative arithmetic bound given rounded inputs. No individual genome sequences are used.
