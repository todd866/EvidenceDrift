# Marine ornaments and inland ancestry at Ostuni

> **Working source audit · open for review.** AI-assisted analysis of published archaeological observations, dates and terrain. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Ostuni%20ornaments). A specimen concordance for the right arm would help.

[How far did people at Paglicci travel?](PAGLICCI.md)

**People placed marine shells with the dead at this southern Italian cave on at least two occasions centuries apart.** The younger burial, Ostuni1, combines hundreds of shells with [genetic affinities to people buried far inland](HUBARCHIVE.md). Calling the group either coastal or inland loses information. Relatives, objects and skills can travel on different schedules. A family might spend a season at the shore, acquire shells from visitors, or inherit finished ornaments while maintaining marriage ties across a much wider area.

This is a late example of how a genetic map can miss activities. The burials are far too recent to locate a proposed population centre 70,000–45,000 years ago. A regional hub could concentrate exchanges even if most ancestry came from elsewhere. These finds cannot assign any fraction of the Out of Africa genetic signal to such a hub.

## How often did this happen?

[Fu et al., supplement p. 10](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/FuQ_nature17993-s1.pdf#page=10) report marine ornaments at both heads and direct rib dates. [Coppola and Pellegrino, pp. 208–210](https://www.ostunimuseo.it/docs/pubblicazioni/2023%20CISAM_SanDomenico_10_Coppola-Pellegrino.pdf#page=6) describe a few shells of one kind and cowries under the older skull. Excavation was incomplete. A difference in recovered numbers cannot establish a change in rank, wealth or access.

| Published ranges in years before 1950 | Ostuni1 | Ostuni2 | Possible difference inside ranges |
|---|---:|---:|---:|
| Fu | 27,430–27,810 | 28,640–29,310 | 830–1,880 |
| [AADR v62 via Poseidon](https://github.com/poseidon-framework/aadr-archive/tree/7406a4162bbde48dbae41dc8e68381a30ce0116e/AADR_v62_1240K_EuropeAncientSouth) | 27,376–27,810 | 28,787–29,496 | 977–2,120 |
| Coppola and Pellegrino, wider ranges | 27,916–28,566 | 29,466–30,204 | 900–2,288 |

These are three presentations of the same two radiocarbon measurements, MAMS-11449 and 11450. We add 1950 to the magnitudes of reported BC dates and subtract endpoints within each source. We have no explanation here for the differing calibrations. The differences are arithmetic bounds conditional on the intervals, with no joint probability attached. Dietary reservoir effects remain unmodelled. Burial dates cannot date collection, establish continuous occupation or distinguish cultural transmission from repeated adoption.

## Did people make the ornaments beside the grave?

[Baills and Coppola, pp. 27–30, 35](https://www.ostunimuseo.it/docs/pubblicazioni/2023%20SMA-Esterno%20Parures%20Pal%C3%A9o%202023.pdf#page=2) give 700 shells for the headdress, 20 on the right and 41 on the left. Coppola and Pellegrino describe over 600 on the head, 29 on the right forearm, another 14 at the wrist and about 41 on the left. Even excluding the wrist leaves 29 versus 20. The reports may count different sets. The figure of 761 belongs to the first description alone.

We recovered all 34 exterior shells from Tables 1 and 2. Thirteen lack layer assignments. The remaining counts reproduce Figure 1B exactly, from oldest to youngest.

| Layer | All shells | Perforated Tritia neritea | Broken T. neritea |
|---|---:|---:|---:|
| US9 | 1 | 1 | 0 |
| US6 | 1 | 0 | 1 |
| US6A | 5 | 1 | 1 |
| US4A base | 13 | 5 | 1 |
| US4A top | 1 | 1 | 0 |

The authors propose local manufacture from breakage, possible tools and unworked shells. The earliest shell-bearing layer has just one perforated specimen. Using the dates in their own introduction, US9 falls **261–1,310 years after Ostuni1**. The other lower date in Figure 1B, 26,339–25,779 BC, overlaps Ostuni1 if used instead. The text explicitly assigns 25,221–24,549 BC to US9. The section also gives 9692 where the text gives 9752 BC for the older end of the uppermost interval. Neither issue dates an individual shell. The assemblage supports local work more readily than a claim that the excavated debris came from making this particular headdress.

## Where was the shore?

| Archive point to nearest modelled marine cell | Central distance | Scenario range |
|---|---:|---:|
| Ostuni1 | 24.2 km | 17.1–28.9 km |
| Ostuni2 | 22.6 km | 16.3–27.3 km |
| Present terrain at zero metres | 6.9 km | |

We use [NOAA ETOPO 2022](https://doi.org/10.25921/fd45-gt74) at 15 arc seconds within 39–42° N and 16–19° E. Four-neighbour flooding from Adriatic and Ionian points excludes isolated depressions. Central levels use the short stack from [Spratt and Lisiecki](https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt) at Fu range midpoints. We take extremes over both stacks and their published limits, linearly interpolating through the age envelopes shown above at endpoints and intervening thousand-year knots. Higher water can only expand the connected area. This is a sensitivity range. Local sea level, terrain change, site coordinates, habitat suitability and walking routes add uncertainty. Nearest water need not be the collecting ground.

The younger central estimate is close to the previous coarse 25.4 km estimate, although the modern estimate changes considerably. Neither shell sourcing nor a marine diet follows from distance. Shell provenance and wear histories would help distinguish repeated local procurement from long circulation of finished pieces.

## Reproduce

Run `sh replay_ostuni.sh` here with curl, uv and Lean via elan. The [script](replay_ostuni.sh) checks input hashes, reruns the [inventory](ostuni.py) and [shore model](ostunishore.py), compares the [report](ostuni.txt), runs [tests](test_ostuni.py) and checks [interval implications in Lean](Ostuni.lean). Inventory summaries in words and diagram dates were manually read. Lean checks the supplied arithmetic only.
