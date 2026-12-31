# Which babies counted as small?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fobstetric.md). Please use public evidence only.

The [Canadian guideline's methods](https://ars.els-cdn.com/content/image/1-s2.0-S1472648325005802-mmc1.pdf#page=3) specify birthweight below the tenth percentile for small for gestational age (SGA) and above the ninetieth for large (LGA). Its own COMPETE entry on page 35 distinguishes these outcomes from low and high weight in grams.

In [supplementary Figure 7](https://ars.els-cdn.com/content/image/1-s2.0-S1472648325005802-mmc3.docx), the two COMPETE rows labelled by gestational age match **both fixed-weight rows** of [trial Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12193059/#pmed.1004630.t004). Neither matches the corresponding singleton percentile row. The assigned-group order throughout is natural then hormone replacement.

| Guideline label | Figure event counts | Trial events under that label | Matching trial row |
|---|---:|---:|---|
| Gestational diabetes | 27 / 33 | 27 / 33 | Same |
| Hypertensive disorders | 23 / 16 | 23 / 16 | Same |
| Pre-eclampsia | 8 / 4 | 8 / 4 | Same |
| Preterm birth | 22 / 25 | 22 / 25 | Same |
| Large for gestational age | 19 / 13 | 38 / 27 | Above 4,000 g |
| Small for gestational age | 14 / 13 | 10 / 6 | Below 2,500 g |

The first four checks concern event counts only. The trial reports these among 248 and 201, while the guideline uses 448 and 454 randomised women. The last two compare singleton counts among 232 and 180 births. The original extraction sheet would be needed to establish the mechanism. The mismatch is verifiable without inferring intent.

## The patient-level difference

The [902-record workbook](https://doi.org/10.1371/journal.pmed.1004630.s010) labels its first weight column in grams. Interpreting the values as kilograms reproduces the published singleton means of 3354.7 and 3344.7 grams and both fixed-cutoff rows. We used the trial's SGA and LGA flags, without independently assigning growth centiles.

| Among 412 singletons | Both | Percentile only | Grams only | Neither |
|---|---:|---:|---:|---:|
| SGA vs low weight | 9 | 7 | 18 | 378 |
| LGA vs high weight | 32 | 33 | 0 | 347 |

Only nine of the 27 low-weight babies also carried an SGA flag. Replacing one definition with the other changes 25 classifications. For LGA the fixed threshold misses 33 of 65 flagged babies.

[Lean](Obstetric.lean) proves necessary and sufficient conditions for two binary classifications with given totals to disagree on exactly d people. For SGA the margins alone permit any odd count from 11 to 43. Linking outcomes within participants identifies 25. For LGA the observed 33 is the smallest possible disagreement.

## Propagation and consequence

The [GRADE evidence summary](https://ars.els-cdn.com/content/image/1-s2.0-S1472648325005802-mmc4.docx) carries the SGA estimate into its three-trial, 2,735-participant row. It rates certainty moderate, with a downgrade for imprecision and none for indirectness. The [main guideline](https://cfas.ca/_Library/Clinical_Practice_Guidance_Documents_/FET_RBMO.pdf#page=9) addresses obstetric and perinatal complications collectively in statement 4. We cannot establish how much weight the panel gave this outcome.

[Replay](obstetric.py) reproduces the six pooled estimates and intervals to printed precision. Change the COMPETE events alone, keeping all assigned women as denominators. This compares the chance per assignment of a qualifying singleton birth or, separately, of any qualifying infant including twins. Count each mother once in the latter analysis.

| Odds ratio (95% CI) | Printed inputs | Singleton flags | Any infant flagged |
|---|---:|---:|---:|
| SGA | 1.23 (0.75–2.04) | 1.45 (0.83–2.53) | 1.50 (0.88–2.55) |
| LGA | 1.43 (0.78–2.63) | 1.43 (0.89–2.28) | 1.46 (0.92–2.33) |

Those are sensitivity analyses. None isolates growth conditional on birth, and none excludes an odds ratio of one. The unchanged rounded LGA estimate hides substantial disagreement about which infants count. Other studies' definitions still need confirmation. No change in care is established.

The workbook hash is pinned in [members.py](members.py). The forest rows were transcribed manually from DOCX images 15–20 in order. The last two captions carry inconsistent figure numbers. File SHA-256 digests for methods, forests and GRADE respectively are b012776818dc66638ec50f4c28a4783574025d5fa006af0c69051a326b05761f, ca554f52f36e72a67a7ee3088b708afdc91be10e0c4fd5a85d1b3783c498c7d5 and 496087862a4521a6b6b53f251c95bf958edc08b72ecacc4f060c22bd6ae32901.

[Fresh versus frozen](fresh.md) checks the two size outcomes in a separate five-study comparison.
