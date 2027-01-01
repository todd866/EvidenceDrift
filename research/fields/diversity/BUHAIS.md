# When would a short Gulf crossing have been worth organising?

> **Working reconstruction · open for review.** AI-assisted archaeological audit and terrain simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Buhais%20and%20Gulf%20routes). The most useful additions would be local sediment histories along the eastern basin and comparable counts of prepared cores from both regions.

[How secure is a proposed 55 ka occupation in northern Arabia?](KAMWATER.md)

A group trying to reach partners across the exposed Gulf basin might walk most of the way, then encounter a narrow channel. How much would it be worth knowing someone with a boat?

**At the preferred date of the Buhais occupation, two published estimates of global sea level give sharply different answers.** At one water level a dry route between our regional reference points runs about 409 km. At the other it runs 905 km. In the second case one modelled crossing of 12.5 km cuts the walking distance to 332 km. Access to a crossing could matter even for people who spent most of their lives inland.

![At 60 and 59 thousand years ago, changing the water level by several metres moves the shortest dry path hundreds of kilometres west.](buhais.png)

## Does the timing of the tools support contact?

The [Buhais Rockshelter study](https://www.nature.com/articles/s41467-026-70681-z) describes limited preparation of stone cores in southeastern Arabia and compares it with evidence from Yemen and the southern Zagros. Some other sites in northern Arabia and the northern Zagros show much more preparation using Levallois methods, in which a knapper shapes a core before striking off a planned flake. Pointed products alone could disguise these differences in how people made them.

The [Buhais supplement](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-70681-z/MediaObjects/41467_2026_70681_MOESM1_ESM.pdf) gives 58 cores among 1,039 artefacts in horizon II. Tables 1 and 2 allow the following checks.

| Horizon | Blades and bladelets among flakes, blades and bladelets | Notches and denticulates among classified tools |
|---|---:|---:|
| III, older | 19/151 (13%) | 5/7 (71%) |
| II, around 59 ka | 110/829 (13%) | 25/40 (63%) |
| Ia, around 35 ka | 174/436 (40%) | 3/94 (3%) |

The large change between II and Ia leaves about 24,000 years between their representative ages. It cannot date an abrupt replacement. The 58 cores are a total across types. The tables lack a comparable count of how many meet a common Levallois definition on each side of the Gulf. A minority technique in two places could reflect shared teaching, similar raw material constraints or independent choices. No genetic continuity follows from this comparison.

The [Iranian chronology](https://pubmed.ncbi.nlm.nih.gov/33429259/) as tabulated in [Mata-González and colleagues, Table 2](https://link.springer.com/article/10.1007/s12520-025-02191-w) gives overlapping date ranges spanning 51–63 thousand years ago for Ghār-e Boof Va–Vc. These ranges do not imply continuous occupation.

Buhais sample 4 is assigned to horizon II. Supplementary Table 6 gives **59 ± 5 ka** under the authors' preferred minimum age model and **90 ± 6 ka** under the central age model. Incomplete daylight exposure before burial can leave an older signal in some grains. The authors report positive skew in most samples and 31% overdispersion for this one, so I give the younger model more weight. The [review exchange](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-70681-z/MediaObjects/41467_2026_70681_MOESM3_ESM.pdf) discusses model choice.

As a sensitivity check, treat each printed uncertainty as one standard deviation of a normal curve. The fraction in the Iranian range is 73.3% for the preferred age and about 0.00034% for the alternative. The two estimates use the same material. These fractions measure sensitivity to the age model. They cannot give the chance of a meeting.

## How much travel could a crossing save?

The map uses two arbitrary regional anchors near 25°N, 55.75°E and 28°N, 56°E. These stand for approaches from opposite sides. The calculations omit the journeys between the shelters and those anchors. The [earlier shoreline analysis](GULFMARGIN.md) asked about persistent marine access. Here I allow travel on dry cells, then permit one north–south crossing between dry cells spanning a continuous run of water connected to the Gulf of Oman. The leg is capped at 25 km between dry cell centres.

| Age and global stack | Dry only | Walk with crossing | Water leg | Saving if water costs five times as much per km |
|---|---:|---:|---:|---:|
| 60 ka, seven records | 402 km | 349 km | 2.8 km | 40 km |
| 60 ka, five records | 901 km | 333 km | 11.6 km | 510 km |
| 59 ka, seven records | 409 km | 337 km | 6.5 km | 40 km |
| 59 ka, five records | 905 km | 332 km | 12.5 km | 510 km |
| 55 ka, seven records | 941 km | 319 km | 24.6 km | 499 km |
| 55 ka, five records | 925 km | 332 km | 19.0 km | 498 km |

Costs are expressed in equivalent kilometres walked. The factor of five is illustrative. For each crossing I add the shortest dry approach on each side and five times the length of the water leg. The saving relative to walking is the largest fixed charge the group could pay before losing its advantage. If preparation, waiting and risk together cost the equivalent of 100 km walked, the shortcut pays at 59 ka in the five-record case alone. A group making repeated journeys might spread preparation costs over trips. Control of a landing could then confer bargaining power. We have no observations of payments, watercraft or regular journeys here.

The difference hinges on a narrow passage. At 59 ka the two estimates are −82.94 and −76.51 m. Restricting dry travel to east of 55°E, the fine grid still connects at −84 m and fails at −83 m. The 59 ka seven-record route slips just west of 55°E. Averaging to one arc minute moves the threshold and allows it east of that line. With a 10 km crossing cap, the five-record case at 59 ka loses the entire modelled advantage on both grids. Extending to 50 km brings no improvement over 25 in the six fine-grid examples.

## Limits and replay

[NOAA modern relief](https://www.ncei.noaa.gov/products/etopo-global-relief-model) is held fixed across the two overlapping [global sea-level series](https://doi.org/10.25921/rd66-5820). Neither reconstructs local land movement, channel filling or floodplains. All cells at or below the threshold obstruct walking, including isolated depressions. This could create unnecessary detours. Slopes, rivers, drinking water, winds and currents could make apparent shortcuts impossible. The paths minimise grid distance inside 24–29°N, 50–59°E. Their straight segments reflect the grid. They are illustrative route comparisons, with no evidence of an actual crossing or of a source population for Eurasia.

Run `sh replay_buhais.sh` here with curl, uv, g++ and elan. The [Python analysis](buhais.py) verifies both PDFs and reuses the [terrain reader](gulfmargin.py). The [C++ solver](buhais_route.cpp) uses eight directions and prohibits passing diagonally between submerged cells. A separate SciPy graph checks coarser routes. The [full results](buhais.txt) include alternative boundaries, resolutions, dates and crossing caps. The [tests](test_buhais.py) check dates, barriers and independent distances. [Lean](Buhais.lean) checks conditional cost inequalities and path inclusion. An absolute cache directory with the four files named in the script is optional.
