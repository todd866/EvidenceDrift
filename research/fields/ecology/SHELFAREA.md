# Which part of a coastal community would we find?

[What did people carry to the springs before the sea came in?](OFFSHORE.md)

[The shore moved. What stayed in the same place?](CORRIDORS.md)

[How far was the shore from Blombos at the same water levels?](TRANSECT.md)

> **Working reconstruction · open for review.** AI-assisted calculation using modern relief and a global sea-level record. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20shelf%20area). This is a landscape scenario. It does not locate settlements.

Imagine a party working beside the water and taking food uphill to a hearth. Someone repairs equipment at the water's edge. Children learn how to open the catch by the fire. The shell and charcoal could survive on land while the ground where the equipment was used now lies beneath the sea. One household could leave us a record dominated by its work away from the water.

**For the southern Cape at the central 100,000-year estimate, about 78% of the first kilometre of land beside the ancient sea is underwater today. In the next nine kilometres the figure is about 7%.** This makes it quite plausible that a surviving camp preserves a different part of coastal life from the activities that made the camp viable.

## Two ways of losing a coast

I measured land in a fixed window from 20° to 26° E and 33° to 37° S. At each sea level I counted which parts of that land fall under the modern ocean. The first three columns after age describe the ancient land. The last column asks a different question about the land now submerged.

| Thousands of years ago | Sea level relative to today | First km now submerged | First 10 km now submerged | Of all drowned ground, share then farther than 10 km from sea |
|---:|---:|---:|---:|---:|
| 100 | −19.49 m | 78.5% | 13.4% | <0.1% |
| 88 | −46.60 m | 99.2% | 47.4% | 4.9% |
| 82 | −29.64 m | 93.5% | 23.6% | <0.1% |
| 21 | −120.01 m | 100% | 99.8% | 75.0% |

Around 100,000 years ago the model loses about 891 km². Around 21,000 years ago it loses about 41,878 km² in the same window. In the latter case the lost country includes an enormous interior. The [regional geological reconstruction for the glacial maximum](https://www.sciencedirect.com/science/article/abs/pii/S0277379119301179) describes floodplains, meandering rivers and wetlands. The [grazer evidence](GRAZERS.md) gives another, much earlier example of terrestrial life on the shelf. Treating every drowned square kilometre as seafaring habitat would erase the inland part of this history.

### A consequence for the surviving sample

At 100,000 years the first kilometre retains 21.54% of its area on land and the one-to-ten kilometre ring retains 93.26%. The outer ring therefore keeps **4.33 times the fraction** that the inner strip keeps. If each zone originally had the same total number of activity places spread uniformly within it, and all other survival and discovery rates were equal, a survey on dry land could encounter more than four outer places per inner place.

The equal totals are an illustration. Across the entire ten-kilometre belt, activity per square kilometre would have to be about 6.44 times higher on the ground now submerged than on the ground still dry for half of all activity to have occurred on the submerged part. The map cannot tell us whether people concentrated that strongly. Fresh water, navigable channels, shelter and who controlled access could matter more than distance alone.

## How uncertain is the first kilometre?

- **Water level.** At the reported 100,000-year lower and upper sea-level bounds, the drowned share of the first kilometre is 97.5% and 43.9% respectively. The corresponding ten-kilometre shares are 32.4% and 5.3%. Those are runs at two global record endpoints, not local confidence intervals. The higher water estimate leaves most of the first kilometre on land.
- **Place and time.** Across six one-degree longitude strips, the central first-kilometre result ranges from 50.6% to 95.2%. At eleven thousand-year steps from 105,000 to 95,000 years ago it ranges from 72.8% to 96.8% for the whole window. These scenarios share the same terrain.
- **Resolution.** Averaging elevations in two-by-two blocks before flooding changes the 100,000-year first-kilometre result from 78.5% to 76.7%. A kilometre spans only a few original cells. A beach or landing can be smaller than one. Widening the strip to two kilometres gives 54.7% at the original resolution.
- **Changing ground.** The calculation holds the modern seabed fixed. [Seismic profiles and sediment cores](https://www.sciencedirect.com/science/article/abs/pii/S0277379119305608) show buried channels and successive deposits. Local relative sea level, erosion, dunes, tides, burial and uplift can change the result. Dry ground can lose its archaeology. Submerged ground can preserve it.

## Which history gains weight?

I would give more weight to a division of labour between the water's edge and [camps with reused hearths](STAYS.md). Losing the places where people handled equipment could leave a misleading impression of how they spent their time. A family collecting shellfish on foot and a crew maintaining boats both face this sampling problem. The calculation does not choose between them.

That also limits what we can reconstruct from bodies. People eating the same food may have differed in immersion, travel and exposure to disputes over access. If a surviving shelter sampled only some of them, a precise analysis of their teeth or bones would still leave the organisation of work open. A similar problem arises [inland when some stone sources are easier to recognise](CENTROIDS.md).

## Reproduce

Run `sh replay_shelfarea.sh` here with curl, sha256sum, uv and Lean 4.36.0 via elan. The [replay](replay_shelfarea.sh) retrieves and verifies the S30E015 surface tile of [NOAA ETOPO 2022](https://doi.org/10.25921/fd45-gt74) and [Spratt and Lisiecki's sea-level stack](https://doi.org/10.25921/rd66-5820), using the seven-record short series and its published bounds as supplied. Modern water is set at zero. I do not subtract the fitted stack's value at year zero.

[Code](shelfarea.py) uses 15 arc-second cell centres with half a degree of padding. Water spreads from the southern edge through cells at or below each level sharing an edge. Isolated depressions below that level count as neither sea nor dry land. Areas use spherical latitude weights. Straight-line distance to a sea cell uses a fixed longitude scale at 35° S. The window clips the shelf, especially at low stands. [Output](shelfarea.txt) rounds areas and percentages independently. [Tests](test_shelfarea.py) check water connectivity, distances, total area and the two disjoint bands. [Lean](Shelfarea.lean) checks the four-to-four-and-a-half ratio bound given intervals for the retained shares. It cannot verify the ancient terrain.
