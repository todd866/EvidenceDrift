# How strong is the freshwater evidence at Tianyuan?

> **Working source audit · open for review.** AI-assisted recalculation from printed observations. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Tianyuan%20sulfur). Original elemental measurements and comparable late Pleistocene fish from the same catchment could substantially change this assessment.

[How much hunting can coexist with freshwater food in Crimea?](AASOURCE.md)

**Freshwater foods remain a plausible part of this person's diet. The two fish used to identify that source both fall outside the study's cited fish collagen ranges.** The most secure observation is a difference between the human and the sampled terrestrial animals. We cannot translate that difference into a fish percentage.

This is an important inland comparison for the idea that aquatic resources favoured the development of specialised skills. Rivers and lakes could reward some of the same skills as coasts. Even secure evidence of fish eating would leave open how people acquired food, who shared it and whether the skill travelled with an expanding population.

## What survives without the fish?

[Hu and colleagues, Table 1 and Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC2706269/) report a human bone collagen nitrogen isotope value of 11.1‰. It is 6.36‰ above the mean of all 11 herbivores, 6.0‰ above the five in the human's layer and 5.2‰ above the two deer. The authors use a typical predator–prey enrichment of 3–5‰. One deer fits individually at 4.5‰, with a carbon difference of 1.6‰. That keeps selective feeding on terrestrial prey in play. A single deer gives little evidence about a lifetime diet.

The sulfur comparison gives a different constraint. The human value of 4.1‰ lies 3.1–3.8‰ below the three measured terrestrial animals. All three come from layers I or II. The human and both deer come from layer III. Neither deer has a sulfur result. The possible terrestrial explanation from nitrogen therefore lacks a direct sulfur check.

## What happens to the freshwater baseline?

The cave yielded no fish bones in the study. The authors used two fish from Donghulin dated by site context to roughly 11,000–9,000 years ago, about 30,000 years later than the human. They argued that shared regional geology makes these informative through time. That is a reason to consider the comparison. It does not measure variation among water bodies, food webs or periods.

The paper describes all six samples as within modern collagen ranges, citing [Nehlich and Richards, 2009, reference 40](https://doi.org/10.1007/s12520-009-0003-6). That reference gives separate criteria for fish and mammals. The ratios below refer to numbers of atoms in collagen, distinct from the isotope values used to infer diet.

| Sample | Carbon to sulfur | Nitrogen to sulfur | Passes both cited ranges? |
|---|---:|---:|---|
| Mammal ranges | 300–900 | 100–300 | |
| Human and three other mammals | 572–639 | 209–235 | Yes, as printed |
| Fish ranges | 125–225 | 40–80 | |
| Donghulin fish 1 | 385 | 108 | No |
| Donghulin fish 2 | 336 | 93 | No |

A second check uses the identity (C/S) ÷ (N/S) = C/N. The human values imply 623 ÷ 223 = 2.79 against a printed 3.3. All four mammalian rows imply less than 3 after allowing for rounding, yet report 3.2 or 3.3. Using carbon's atomic mass in place of nitrogen's in the N/S calculation would reconcile all four with the elemental percentages. This is a numerical diagnostic. The original worksheet would be needed to establish what happened.

For fish 1 the two atomic ratios and the printed carbon and nitrogen percentages jointly imply 0.1797–0.1808% sulfur under ordinary rounding. The table gives 0.13%. Fish 2 is internally consistent. Neither passes the fish ranges even if we keep the reported ratios. These discrepancies warrant checking the measurements. They do not establish that the isotope readings are wrong.

## Why a precise dietary fraction is hard to defend

As a diagnostic, take the published 1‰ diet-to-consumer drop literally. The human would need a dietary sulfur value of 5.1‰. Even the mean of the two fish is higher at 5.45‰, and the land mean is 7.57‰. A linear mix of these means would require 116.5% of sulfur from fish. This impossible answer exposes the limits of an exact fit. The 0.35‰ shortfall is smaller than the reported ±0.5‰ sulfur measurement error. A freshwater source is quite compatible with that uncertainty.

If half the sulfur came from the measured land baseline, the other half would need to average 2.63‰. At a quarter from land it would need to average 4.28‰. Sulfur shares need not equal shares of dietary protein or calories. The original study makes a qualitative inference. These calculations are our sensitivity tests.

## A consequence for the dispersal chronology

[Freshwater carbon can make bones appear older](https://doi.org/10.1186/2050-7445-1-24). No local correction follows from these sulfur data. We varied the **net offset in the dated human bone**, subtracting it from the [34,430 ± 510 radiocarbon years](https://pmc.ncbi.nlm.nih.gov/articles/PMC1871827/) before IntCal20 calibration. We kept charcoal dates fixed and independently paired calendar ages.

| Hypothetical offset in radiocarbon years | Median human age, calendar BP | Within 1,000 years of [Locality 1 north charcoal](SDGONE.md) | Within 1,000 years of [Locality 2 CL6 charcoal](SDG.md) |
|---:|---:|---:|---:|
| 0 | 39,559 | 12.8% | 66.0% |
| 500 | 38,814 | 1.6% | 28.9% |
| 1,000 | 38,213 | 0.09% | 9.7% |

The zero-offset comparison remains the reference. If a substantial offset were established independently, Tianyuan would move farther from the earlier blade evidence. The timing of a sampled death still leaves room for much earlier arrival and long-lived technical traditions.

## Reproduce

Run `sh replay_tyfish.sh` with curl, uv and elan. [Code and numerical inputs](tyfish.py) use manually checked Table 1 values, atomic masses 12.011, 14.007 and 32.06, and half-unit rounding at printed precision. [Output](tyfish.txt) includes the four charcoal comparisons and wider stress tests. Calibration follows [the earlier analysis](NEGEV.md). [Tests](test_tyfish.py) check mass conversion and range limits. [Lean](TyFish.lean) checks the printed fish thresholds, mammal ratio bounds and a conditional mixture inequality. Preservation, dietary behaviour and reservoir offsets remain empirical questions.
