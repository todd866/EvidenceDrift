# Did the people at Abdur share a shoreline at the same time?

> **Working analysis · open for review.** AI-assisted source audit and conditional calculation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Reef%20chronology). All time offsets in the scenarios are illustrative.

At Abdur in Eritrea, a quartz hand axe and obsidian flakes occur in the same lower shell zone at section AN-4. At AN-7 flakes lie below a dated coral. Imagine people returning to harvest a reef, processing animals, teaching younger people where to go and shifting camps as the shore moved. A connected community might leave a varied toolkit across habitats. Successive groups tracking a moving resource could also build up much of that pattern. Both processes can operate together.

**The familiar 125 ± 7 thousand years dates a collection of corals.** Four of the five retained samples come from AN-4. The fifth comes from AN-7. The distribution of tools across space is much better documented than the overlap in time needed to reconstruct a division of labour.

## Follow the sample selection

[Walter et al. (2000)](https://www.nature.com/articles/35011048) collected about 100 upper-zone corals, screened 24 by diffraction and dated six from Abdur North. Using their [Table 2](https://www.nature.com/articles/35011048/tables/2), count the duplicate assay once using the printed average. In thousands of years before present (ka), AN-4 contributes 118.1, 124.0, 119.0 and 125.9. AN-7 contributes 136.4. Follow their exclusion of 156.0 at AN-13 because of anomalously low uranium.

* Mean and sample standard deviation are 124.68 and 7.33 ka. Restoring AN-13 as a sensitivity check gives 129.90 and 14.37. The dispersion measures scatter among samples.
* AN-4 alone averages 121.75 ka. Giving the two sections equal weight yields 129.075 ka, a shift of about 4,400 years from the sample mean. Neither weighting estimates a typical human visit.
* The authors name seven northern sections with flakes or blades in place and three with bifaces. Only two and one respectively contribute retained ages. These fractions describe overlap in the report. They cannot estimate how much coastline was occupied or lost.

The reef helped create food patches and buried material that could later be exposed by uplift. The authors describe displaced coral at AN-4 and coral in growth position at AN-7. Those descriptions concern settings. They do not establish the history of each dated specimen. [Bruggemann et al. (2004)](https://www.sciencedirect.com/science/article/abs/pii/S003101820300659X) report interrupted deposition and environmental differences in toolkit distribution across a study of 25 sections. The two papers share a field record. A change in the reef could change what people did, where objects accumulated and which layers survived together.

## How close would the clocks have to be?

Try a deliberately demanding reconstruction. Pair each retained coral with a hypothetical underlying tool deposition in its section. Several corals can refer to one event. The paper does **not** establish five such pairings. Let each coral age move by up to E either way. Allow up to R between coral growth and final burial, then look back up to D from that burial to the underlying tool deposition. All three are nonnegative and may vary independently within their caps. Older ages are larger.

For a reported age C the allowed tool window is [C − E − R, C + E + D]. The shortest interval touching every window has length equal to the largest lower endpoint minus the smallest upper endpoint, floored at zero. If the windows overlap, choose a common point. Otherwise the two extreme endpoints are necessary and the segment joining them touches every other window.

| Scenario, ka | Shortest span across the hypothetical depositions |
|---|---:|
| E = 1, D = 5, no recycling | 11.3 |
| Same, allow R = 5 only at AN-4 | 11.3 |
| Same initial case, allow R = 5 only at AN-7 | 6.3 |
| E = 1, R = D = 5 everywhere, use only one AN-4 sample plus AN-7 | 0 to 6.3 depending on sample |
| E = 5, R = D = 5 everywhere | 0 |

Recycling can make a coral's burial younger. Moving the youngest end younger cannot close the gap. Moving the oldest end younger can. This matters because the reported example of displaced coral occurs at the **younger** end. The five-thousand-year allowances are stress tests with no estimated probability. E is a common sensitivity parameter independent of the reported assay errors.

With E = 1, a shared instant across all five requires R + D of at least 16.3 ka under common caps. D alone at 16.3 suffices mathematically. With no upper cap on the delay to coral burial, stratigraphic order alone permits shared earlier deposition. **There is no inferred minimum duration of human occupation here.** A single underlying horizon could predate a long succession of corals. Transport of tools would also separate discard from final deposition.

## What survives in the historical reconstruction?

Keep coastal activity across several settings in the reconstruction. Give particular weight to the local association at AN-4 when considering flexible use of different tools. Even there the same layer can accumulate over repeated visits. The evidence leaves room for generalism within individuals, specialists cooperating across patches, and knowledge passing across generations. Assigning the whole map to one political community, inferring boats or identifying the toolmakers' ancestry would each require additional links.

The highest-value field record here would tie each dated specimen's growth position and intervening erosion surfaces to a mapped tool horizon, especially at AN-7. At [Farasan](BURIEDSHORE.md) burial hid an earlier visit under a later accumulation. At Abdur the upper reef supplies much of the chronology for earlier material. The common lesson concerns how shorelines preserve history. The timescales cannot be transferred.

## Reproduce

Run `sh replay_reefclock.sh` here with Python 3.11+ and Lean 4.36.0 via elan. Check the manual inputs against Table 2 and the northern section lists in the article. The [script](reefclock.py) generates the [report](reefclock.txt). [Tests](test_reefclock.py) include exhaustive comparison with direct event enumeration on small integer grids. [Lean](ReefClock.lean) proves the pairwise inequality, the necessary common-time limit and an attaining construction in centuries. It assumes the links and verifies no geological premise.
