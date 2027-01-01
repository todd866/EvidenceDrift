# How often did the shore reach an inland shelter?

> **Working reanalysis · open for review.** AI-assisted calculations from the [VR003 workbook](https://static-content.springer.com/esm/art%3A10.1038%2Fs41559-022-01667-5/MediaObjects/41559_2022_1667_MOESM4_ESM.xlsx). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=VR003%20surface%20constraints). A local contour map tied to the finds and physical joins between shell fragments would be especially useful.

Someone carried marine material at least 44 km inland to Varsche Rivier 003 in South Africa, according to [Mackay and colleagues](https://www.nature.com/articles/s41559-022-01667-5). The Lower Deposits date to roughly 92,000–80,000 years ago. A group could have made the journey themselves. A shell could also have passed between people who never saw one another's home ground. What can we recover about repeated contact?

**The shell locations strain a simple history in which one load broke up on a gently sloping floor and stayed there.** Under one explicit definition of a floor, 46 of 120 possible pairs of shell points cannot share one. All 12 pairs of stone objects linked in the workbook pass the same check individually. Yet with a steeper floor even the entire shell sample fits. Repeated journeys, keeping and distributing one load over time, and movement through the sediment remain live possibilities.

## What reached the shelter

The [supplement](https://static-content.springer.com/esm/art%3A10.1038%2Fs41559-022-01667-5/MediaObjects/41559_2022_1667_MOESM1_ESM.pdf) (printed pp. 45–47, table S12) describes 26 pieces. Thirteen granite limpet fragments include two apices, so at least two such animals are represented. The two marked records are just 15.3 cm apart horizontally and 1.3 cm apart in elevation. Three Argenville’s limpet pieces and two black mussel pieces bring the minimum across named species to four animals. Seven pieces are less identifiable. A single spring low tide could expose both limpet habitats.

Eight pieces are marked burnt, including two of three Argenville’s and none of thirteen granite limpet fragments. No modification by people or ochre residue was identified. Shell could travel with food or be useful in its own right. Later fire could also burn discard. Even the number of people who ate something here is unknown.

I joined mollusc context IDs to the unit and ID in the survey sheet, using the [metre grid](https://paleoanthro.org/media/journal/content/PA20160100.pdf#page=5). Sixteen match SHELL, four OTHER, five sediment buckets and one has no match. A bucket point represents a volume (supplement p. 1). I use SHELL first, then add OTHER. The one doubly plotted shell contributes its midpoint. Either endpoint gives the same main band count.

All eleven individually plotted granite pieces sit higher than each of the three Argenville’s pieces. Adding bucket locations as if precise weakens that to 37 of 39 comparisons. An inclined floor alone can sort elevations. Fragments can share a parent shell. There are no independent trials here from which to infer successive harvesting seasons.

## How wide a band does one floor need?

Allow a surface to bend in any direction with maximum grade tan(θ). A find can be up to half the total vertical thickness away from it. The 10.8° scenario borrows the **mean plunge of objects** measured at two points (supplement p. 9). The actual maximum local slope is unknown. The 5 cm thickness is an illustrative choice.

| Maximum angle | Minimum total thickness for all 16 | Bands at 5 cm | Shell pairs split at 5 cm | Largest thickness needed within any stone pair |
|---|---:|---:|---:|---:|
| 10.8° | 20.42 cm | 3 | 46/120 | 3.09 cm |
| 15° | 15.94 cm | 2 | 23/120 | 1.14 cm |
| 20° | 10.36 cm | 2 | 9/120 | 0.76 cm |
| 25° | 4.42 cm | 1 | 0/120 | 0.63 cm |

At 10.8° and 5 cm, removing any one of the 16 still gives three bands. Including OTHER gives three too. Restricting to the two named limpet species gives two, as does widening to 10 cm for all 16. The granite-only two-band result falls to one on one of eight deletions.

Stone pairs are selected for a physical relationship while shell pairs include every possible combination. Each stone pair gets its own surface. This check can show when the rule would split linked pieces. It cannot estimate a rate of false separation for shells. I take the most demanding endpoint combination for each reciprocal conjoins entry. The supplement (p. 10) describes 12 sets and limits the search to silcrete and chert. The workbook includes one pair coded hrnf among twelve. Removing it leaves every maximum unchanged. Trampling and downslope movement remain possible (p. 5).

## Why the count is exact within the model

For two points a horizontal distance d apart, take their absolute elevation difference and subtract d tan(θ). If the remainder exceeds thickness w, they cannot share a band. Conversely, if every pair passes, place a downward cone with its peak w/2 below each observation and grade tan(θ). The highest cone at each location defines one surface. At each find its own cone meets the lower bound and every cone respects the upper bound. This construction allows sharp bends.

Order incompatible pairs uphill. By the triangle inequality two successive incompatibilities imply the outer pair is incompatible too. Thus every point along a chain needs a different band. Grouping by length of the longest chain ending at each point attains that bound, since incompatible points must have different lengths. Bands may cross. They have no calendar order.

For example, records 8109, 5553 and 2189 rise by about 152 and 145 mm over horizontal distances of 269 and 436 mm. Even after allowing for 10.8°, the rises leave 101 and 62 mm. Both exceed 50 mm. The [Lean proof](InlandLimpets.lean) checks transitivity and this three-way exclusion given conservative integer bounds. It assumes the measurements and leaves the surface construction and upper bound to the argument above.

## What a witness could learn

A witness at a distribution could learn who was entitled to take a share, particularly if someone asked and left empty-handed. A future excavator could recover the same shell positions whether the carrier kept everything, honoured a distant partner's claim or surrendered a load under pressure. The [Taï chimpanzee observations](TAISHARE.md) illustrate how much information can reside in a failed request that leaves no object. The [Moroccan inventories](CARRIED.md) raise the related question of selection before transport. Inland finds can establish a long connection while almost completely losing its politics.

Run `sh replay_inlandlimpets.sh` here with curl, uv and elan. It downloads the workbook temporarily, checks its SHA-256, regenerates the [full sensitivity table](inlandlimpets.txt) with the [analysis](inlandlimpets.py), runs [exhaustive small partition tests](test_inlandlimpets.py) and checks Lean. To reuse a local copy pass the absolute directory containing it named `supp4`.
