# Did the same people carry the same tools across Eurasia?

> **Working source audit · open for review.** AI-assisted comparison of published site tables. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Hub%20tool%20proxies). Closer sites, revised layer chronologies and evidence of local manufacture could change this comparison.

[Which tools overlap Tianyuan in time?](SDG.md)

[Which charcoal dates the proposed departure?](NEGEV.md)

**Of the four genome entries linked to the proposed Initial Upper Palaeolithic expansion around 45,000–40,000 years ago, only Bacho Kiro has a tool attribution that the paper does not mark as borrowed from elsewhere.** The closest listed archaeological comparisons for Ust’-Ishim and Tianyuan are over 800 km away. Oase has two possible labels, with the closest sites favouring the alternative.

[Vallini and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC9021735/) propose repeated expansions from a population hub and explicitly mark six of the eleven entries in Table 1 as relying on nearby sites of similar age. We measured the distances to all 21 proxy rows listed for those six in [Supplementary Table S1, pp. 3–6](https://pmc-oa-opendata.s3.amazonaws.com/PMC9021735.1/evac045_supplementary_data.pdf#page=3). The labels describe broad ways of making stone tools. Initial Upper Palaeolithic (IUP) here includes Levallois reduction alongside blade production. The authors use Upper Palaeolithic (UP) for industries with standardised blades and bladelets. S denotes Szeletian.

![Distances to the archaeological sites used to assign tool traditions. Dark dots show possible age overlap, open dots show no overlap or lack of a finite fossil interval, and diamonds use the later location table.](hubtools.png)

Dots use the 2022 coordinates. Filled dots allow overlap between the listed tool dates and the fossil's calibrated range from [Hajdinjak and colleagues, Table S1.1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8026394.2/EMS115988-supplement-Supp_Info_1_10.pdf#page=9). Open dots for Zlatý Kůň mean we lack that finite interval. Orange diamonds show the nearest comparison where substituting the 2024 sample location shifts the distance by more than 5 km.

| Genome | Listed tradition | Nearest listed site | Nearest allowing age overlap |
|---|---|---:|---:|
| Ust’-Ishim | IUP | 1,215 km | 1,215 km |
| Tianyuan | IUP | 821 km | 821 km |
| Oase | IUP | 371 km | 609 km |
| Oase | UP | 47 km | 47 km |
| Kostenki14 | UP | 25 km | 25 km |
| Goyet | UP | 24 km | 24 km |

These are great-circle distances to the paper's choices. The two Tianyuan rows share a coordinate, as do the two Kostenki rows. The comparison says nothing about whether closer sites remain unexcavated. One-sided dates such as “older than 45 ka” allow any age on that side. The overlap screen is deliberately permissive.

## Why Oase matters

The [genetic connection between Oase and Bacho Kiro](BACHOMASK.md) still fits after masking the most obvious recent Neanderthal regions. Bacho Kiro itself is one of the archaeological proxies for Oase. Counting that label as independent confirmation of the genetic connection risks using the same site twice.

The main table places Oase around 40 ka and the supplement around 38 ka. At 38 ka the three Romanian UP comparisons dated broadly to 45–40 ka look too early. The calibrated 41.86–37.95 ka interval overlaps all three. The nearest IUP proxy, Bacho Kiro, is listed as older than 45 ka. Even the younger end of the published early Bacho Kiro fossil range, 42.58 ka, precedes the oldest Oase bound by about 720 years. The IUP comparison that passes is Ořechov, whose date the authors flag as an underestimate. Neither locality proves what the Oase individual made.

## A location check

The 2022 supplement gives the Zlatý Kůň fossil and Pod Hradem comparison identical coordinates. The [original genome paper](https://doi.org/10.1038/s41559-021-01443-x) identifies the findspot as Koněprusy. Substituting the Zlatý Kůň point in [Vallini and colleagues' 2024 Data 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx) moves the sample 200 km. The closest listed Szeletian comparison moves from 0 to 195 km and the closest IUP comparison from 37 to 188 km. Goyet also moves 56 km between tables, changing its nearest proxy from 24 to 32 km. We retain both versions. These checks do not change the genetic graph.

## How early would a movement have to start?

Consider Boker Tachtit in the Negev as an illustrative departure point. The [site chronology](https://doi.org/10.1073/pnas.2014657118) distinguishes an earlier phase from a later IUP phase overlapping 47–44 ka. We compare three assumed departures. The 50 ka scenario allows an earlier precursor. We use 25 years per generation and straight-line distance divided by time to the midpoint of each fossil interval. Bacho Kiro uses the span of early finds together. The midpoints are scenarios, not estimated first arrivals.

| Destination | Distance | From 45 ka | From 47 ka | From 50 ka |
|---|---:|---:|---:|---:|
| Bacho Kiro | 1,580 km | 53 km/gen | 14 km/gen | 7 km/gen |
| Ust’-Ishim | 4,068 km | 174 km/gen | 39 km/gen | 18 km/gen |
| Tianyuan | 7,179 km | 32 km/gen | 24 km/gen | 17 km/gen |

The farther eastern endpoint need not be the hardest to reach in time. Ust’-Ishim is so early that a 45 ka start gives just 585 years to its interval midpoint. The oldest allowed ages at both Ust’-Ishim and Bacho Kiro precede that departure. Actual paths could be longer and occupation could precede the sampled deaths. This arithmetic imposes no speed limit and assumes no specific route.

A network could transmit techniques between neighbouring groups while families moved at another pace. Related migrants could also adopt different tools as they met new resources and partners. The [genetic evidence](BACHO.md) gives a reason to consider connected populations. The proxy distances leave the joint movement of people and skills much less secure. These terrestrial sites cannot decide whether a coast, river corridor or inland refuge sustained the network.

## Reproduce

Run `sh replay_hubtools.sh` here with curl, uv and Lean via elan. The [script](replay_hubtools.sh) fetches four public files. [Python](hubtools.py) verifies their hashes, parses the tables, groups the proxy rows in printed order and regenerates the [results](hubtools.txt) and chart. [Tests](test_hubtools.py) check dates, distances and the clock. [Lean](HubTools.lean) checks conditional distance and time inequalities.
