# Who had the run of a coastal cave?

> **Working reconstruction · open for review.** AI-assisted measurements of published graphs. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Contrebandiers%20mark%20frequencies). Especially useful would be the original denominators, fragment counts and a crosswalk between samples. The reason for the scale difference below remains open.

A hunting party could butcher animals in a sheltered spot, move on to another camp and leave a meal for scavengers. A community that returned every year could enjoy reliable access even if carnivores spent more nights there. At Contrebandiers on Morocco's Atlantic coast around 100,000 years ago, **people and carnivores both had access to animal remains. I favour substantial human use with opportunities for scavenging or separate visits.** The case for frequent competition over the same carcasses is much weaker.

A consequential choice hides in the graphs. Depending on which summary we read, carnivore tooth marks in two layers appear about three times as common as human cut marks, or about a third as common. That changes the imagined scene. Neither ratio measures nights of occupancy.

[What changes when the excavation includes the rear of the cave?](ZONES.md) The labels in the wider graph sum to 7,657. The caption gives 6,603. The follow-up varies the eligible counts.

## One square, two scales

The [excavation article, p. 185](https://paleoanthro.org/media/journal/content/PA20120145.pdf#page=41) reports 723 bones from square I17, away from the back where the researchers expected more denning. The [regional volume, pp. 242–247](https://temaracity.com/docs/Prehistoire%20de%20la%20region%20de%20rabat%20temara%202012.pdf#page=244) gives seven sample sizes summing to 723. I aligned the layers and measured the bar lengths against each graph's printed axis. Across all seven, cut frequencies agree within 0.25 percentage points and hammerstone percussion within 0.2. The same fragments may underlie both accounts. I count them as one comparison.

| Layer | Bones in volume | Cut marks, both summaries | Teeth, article Fig. 39 | Teeth, volume Fig. 174 |
|---|---:|---:|---:|---:|
| 4A–4D and 5A | 385 | about 1–18% across layers | no visible bars | no visible bars |
| 5B | 74 | about 13–14% | 41% | 4.1% |
| 5C | 264 | about 13% | 50% | 4.9% |

I give the lower reading more weight. The [individual plots, Figs. 172–173](https://temaracity.com/docs/Prehistoire%20de%20la%20region%20de%20rabat%20temara%202012.pdf#page=247) also put high-confidence tooth marks near 4% and 5%. There is a complication even within the volume. Figure 167 shows about 5% on the tooth-mark row for 4A where the summary shows none. Different coding, denominators or plotting conventions need checking. I would avoid assigning exact counts or declaring a disappearance.

[Dating, p. 166](https://paleoanthro.org/media/journal/content/PA20120145.pdf#page=22) places layer 5 broadly in MIS 5c–5d and layer 4 probably in 5c. The dates overlap. These layers cannot time a rapid takeover.

## What changes with wider coverage?

The [later analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC8478944/) reports human processing throughout the sequence. I measured [Figure S7](https://pmc-oa-opendata.s3.amazonaws.com/PMC8478944.1/mmc1.pdf#page=12), covering 6,603 large-mammal bones across several excavation areas.

| Layer | Listed specimens | Cut marks | Tooth marks |
|---|---:|---:|---:|
| 4 combined | 1,188 | 11% | 4% |
| 5A | 393 | 16% | under 1% |
| 5B | 301 | 10% | 8% |
| 5C | 901 | 15% | 9% |

This wider view preserves the concentration in 5B and 5C relative to 5A and 4. It also shows tooth marks beyond those two layers. These samples may overlap. The original square included bones without the same stated large-mammal restriction.

There is a useful check on any attempt to combine the studies. Suppose the earlier bones all entered the later totals with unchanged labels, and percentages use the listed sample sizes. Even 39% of 74 exceeds 9% of 301. Likewise 48% of 264 exceeds 10% of 901. **The high reading cannot fit simple sample expansion under those assumptions.** The lower reading can. A change of eligibility or scoring would break this argument.

## Could the larger samples alone explain the concentration?

As an illustration, the low summary suggests about 3 and 13 marked fragments in 5B and 5C. If 16 marks were placed uniformly on distinct fragments among all 723, the chance all would land in those 338 is about 4 in a million. Allow four additional marks in 4A and the chance of at least 16 of 20 there is about 0.22%. The pair of layers was picked after seeing the plots. These are sample-size checks, unsuitable as discovery probabilities.

Now suppose the marks came from just two visits, each leaving a cluster in one layer chosen with probability proportional to sample size. The chance both land in that pair rises to **22%**. The remains of a single carcass can contribute many fragments. We do not know the number of visits, preservation differences or how much time each deposit represents. Even the high reading allows all cut and tooth marks to be on different bones.

The historical distinction is between access to shelter, access to discarded food and danger to people. Visitors could make a cave safer for one another during a [work session](HIDES.md) while attracting scavengers afterwards. Separate occupations centuries apart also fit. At [nearby caves](https://pubmed.ncbi.nlm.nih.gov/25281232/) the balance shifts between layers and sites. I would reconstruct a [short stretch of coast](RANGES.md) with changing opportunities to use particular shelters. Inferring a predator-free coast, permanent control by one group or a corresponding skeletal adaptation would require much more. The most useful next evidence would be marks crossing one another on the same bones, their order, and refits tying fragments to individual carcasses across the cave.

Run `sh research/fields/ecology/replay_dens.sh` with curl, sha256sum, uv and Lean 4.36.0. [Replay](replay_dens.sh) verifies three PDFs. [Code](dens.py) uses hand-calibrated axes and median pixel edges. [Output](dens.txt) retains extra digits for comparison. [Tests](test_dens.py) check plot agreement and combinatorics. [Lean](Dens.lean) checks conditional count bounds only. No raw specimen counts were recovered from the bars.
