# Could a single collection contain shells a millennium apart?

> **Working comparison · open for review.** AI-assisted analysis of modern shelf samples. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Shell%20age%20spread). A set of individual dates on naturally stranded shells from the Gulf of Aqaba would provide a closer comparison.

**Some eastern Mediterranean seabed samples contain enough age variation to explain the gap between shells at two inland sites in Jordan.** The variation differs sharply by location. This makes collecting older material a serious possibility. How often a person walking along the shore could find such a combination remains unknown.

The [Jordan comparison](WADIAGHAR.md) gives minimum separations of about 1,160 or 1,560 years depending on which Tor Fawaz measurement we accept. A single trip to gather recently formed shells fits poorly. One trip to pick up empty shells makes a different prediction. Burial, erosion and exposure can bring together material from different centuries. The time separating shell formation dates then tells us little about the time separating human journeys.

## How much variation occurs locally?

[Albano et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7892420/) dated 149 bivalve valves on the Israeli Mediterranean shelf to assess historical biodiversity. We used the ten shallow subtidal stations, comprising 130 dated valves. Each soft-bottom station supplied 15 valves and each rocky station ten. We kept stations separate. An old valve at one station and a young one at another do not demonstrate local mixing.

| Nominal station, substrate | Median age in years | Reported 95% range | Pairs ≥1,160 years apart | Pairs ≥1,560 years apart |
|---|---:|---:|---:|---:|
| Ashqelon 20 m, soft | 769 | 28–4,733 | 14–73 of 105 | 14–70 of 105 |
| Ashqelon 30 m, soft | 1,461 | 28–5,061 | 21–88 of 105 | 14–70 of 105 |
| Atlit 30 m, soft | 53 | 0–1,449 | 8–56 of 105 | 0–14 of 105 |
| Ashqelon 25 m, hard | 26 | 1–2,912 | 9–28 of 45 | 6–27 of 45 |

The counts are **possible bounds under two ways of reading the summaries**. They span the lowest and highest results across the two calculations. We could access [the dataset description](https://doi.org/10.5061/dryad.pnvx0k6kk) but could not retrieve the individual-age workbook. We used the published table and supplement. A pair means two distinct dated valves, which need not represent separate animals. Each valve enters several pairs.

![Within-station pair count bounds depend on depth, substrate and how the printed ranges are interpreted.](beachage.png)

Both readings require at least one pair across the shorter gap at the four stations above. Three also require a pair across the longer gap. At the four nominal 10–12 m stations, at most **one pair across all four sets of within-station pairs** clears the shorter threshold in these calculations. None clears the longer one. These limits apply to the small samples, even if other shells at the sites span much longer periods.

## What does a young median conceal?

The 25 m rocky station has a median of only 26 years and an upper endpoint of 2,912. A collection dominated by recent material can still include very old pieces. Conversely, many hundreds of years could separate shells at the 10 m Ashqelon station without producing the larger Jordan gaps.

As a check on the source, correlating median ages with current divided by historical native richness at the six soft stations reproduces the reported Spearman coefficient of .17 and approximate p of .74. Counting all 720 permutations gives 528 at least as extreme in absolute value. Breaking a tie between two printed ratios of .03 gives coefficients of .03 or .31. The paper investigates possible bias in historical richness. That comparison cannot tell us whether two shells had very different ages. It also cannot apportion prehistoric species losses to human activity.

## From seabed to shore

The sampling devices were grabs and suction samplers. A station can combine separate collections. The samples do not establish that the valves were exposed simultaneously or visible to collectors. The shallowest dated stations are still underwater. The intertidal survey in the same paper has no corresponding age series. The original researchers selected three living native bivalve species for dating. Shell size, durability, appearance and human preferences all matter when extending this result to other taxa.

[A tidal-flat study at Bahía la Choya, Mexico](https://www.cambridge.org/core/journals/paleobiology/article/abs/time-and-taphonomy-quantitative-estimates-of-timeaveraging-and-stratigraphic-disorder-in-a-shallow-marine-habitat/97E0368ADFA1FB0059350711922395AA) found comparable age spans at the surface and in shallow cores, and poor correspondence between age and visible condition. That supplies an example of a process that could expose older material. We lack a matching series for the ancient shore used by the Jordan collectors. The Mediterranean comparison cannot identify their source coast.

## How the bounds work

The input gives medians and 95% ranges. As a sensitivity check we treat the endpoints first as extremes, as in a nearest-rank central range for such small sets, then as linearly interpolated 2.5th and 97.5th percentiles. We allow half a year of rounding on each summary. Neither convention is verified against individual dates. If the reported ranges include uncertainty in a different way, these pair bounds need not apply.

For each station we fit ordered nonnegative ages consistent with the three summaries. Binary indicators count pairs clearing the gap. A mixed integer solver minimises and maximises the count separately. Allowing equality on either side of the threshold and then requiring nonqualifying pairs to fall at least .001 years short gives identical extrema. These are possibilities among compatible age lists. They give no probabilities for collecting pairs.

One lower bound has a simple check. When the extremes differ by at least twice the threshold, every intermediate valve must clear the threshold against at least one extreme. The extremes also qualify together. That guarantees at least 14 pairs out of 105 at each of the two widest soft stations for the larger gap.

## Reproduce

Run `sh replay_beachage.sh` here with curl, uv and Lean via elan. The [analysis](beachage.py) verifies both hashes, reads Table 1 and the supplementary station and valve tables, and reports the sampling depths alongside nominal depths. [Numerical results](beachage.txt) · [tests](test_beachage.py) · [Lean checks](BeachAge.lean). Lean verifies two arithmetic implications of assumed ages. The tests check interpolation, small cases and feasible enumerated age lists.

Plot and table adapted from [Albano and colleagues, 2021](https://doi.org/10.1098/rspb.2020.2469), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The comparisons use years before sample collection.
