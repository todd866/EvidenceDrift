# Who gains most from a promise of shelter?

> **Working reconstruction · open for review.** AI-assisted analysis of possible journeys near Témara, Morocco. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Temara%20shelter%20agreements). The households, agreements and closures are hypothetical.

Suppose two families promise to take one another in when a shelter becomes unsafe. They offer exactly the same right. **One family gains a fallback from four additional places along the shore. The other gains one from twenty.** That difference emerges from the shape of the coast and the agreements each family already has.

On this reconstruction the larger beneficiary might offer food, labour or a future favour to secure access. The imbalance could disappear if people changed their collecting grounds or slept in the open. A record of who could call on whom would matter especially if obligations were settled months apart. This gives a political dimension to the [timing of visits](TEMARATIDES.md) even without permanent ownership of a cave.

## A return journey around 100,000 years ago

Take four possible bases, from south to north. A party leaves home and walks up to five kilometres to work on dry ground within one kilometre of the Atlantic. While there, it learns that home is unavailable. How many of its original destinations allow a walk of at most five kilometres to an agreed host? Each destination counts once however many hosts it can reach.

| Home | Reachable shore cells | With one local partner | Add M–H | All homes welcome visitors |
|---|---:|---:|---:|---:|
| C · Contrebandiers | 36 | 32 | 32 | 32 |
| M · El Mnasra | 36 | 32 | 36 | 36 |
| H · El Harhoura 2 | 43 | 23 | 43 | 43 |
| D · Dar es-Soltan locality | 42 | 23 | 23 | 23 |
| Average share across homes | | 71.5% | 85.9% | 85.9% |

Local partners are C–M and H–D. M and H share 21 reachable cells. For M, 17 already have a fallback at C. For H, only one already has a fallback at D. This is how identical rights deliver different gains. Opening all remaining doors adds no further destinations here, though it can give a party more choices.

At the northern end even universal hospitality leaves 19 of 42 destinations without a backup. A party that insisted on a guaranteed return could avoid those places altogether. If it did, the organisation of shelter could affect which shell beds people exploited and what they carried back to excavated sites. We have no map of the productivity of these cells.

## When nearby hosts fail together

The [animal remains](CAVEUSE.md) give little basis for estimating how often people had to move. A den in one cave might affect only one household. A conflict over access might exclude visitors from both southern shelters or both northern ones. In the latter scenario we close the pair containing home, leaving paths and the opposite pair open.

* With local partners alone, every backup fails in a paired closure. Adding M–H restores 26.8% coverage averaged across homes. Open access gives 39.2%. The wider network now matters.
* If each family can maintain just one reciprocal agreement, there are three ways to pair everyone. The best arrangement across the two areas on this map is C–D and M–H. C and D share no reachable cells, so the entire 26.8% comes from M and H. Maximising the average can leave two families with nothing.
* Let q be the fraction of closures that affect both neighbours, the same for every home and destination. Local agreements retain 71.5% times (1 − q). The best pairing across areas keeps 26.8% in either case. Using unrounded counts, the latter wins above q = 19381/30994, about 62.5%. There is no estimate of q here.

## How much depends on the map?

The table uses the central sea level at 100 ka, published site positions and 15 arcsecond relief. I repeated the calculation for eleven dates from 95 to 105 ka, three sea levels per date, two coordinate sets and two related resolutions. The [site chronology](TEMARAFAMILIES.md) permits gaps of thousands of years. Dar es-Soltan 1 supplies a geographic proxy for the locality where the inventory includes Dar es-Soltan 2. Simultaneous residence is an assumption.

**In all 132 five-kilometre scenarios M–H was the unique best connection between the two existing pairs** when adding a single reciprocal agreement. It led both for single closures and for paired closures, hence for any uniform mixture. The same ranking held at six kilometres. At four kilometres all four possible additions tied in 36 scenarios. A home without reachable shore cells gets zero coverage, which occurs only at four kilometres. The output excludes zero local coverage from the division for q. A negative crossing means the distant arrangement already leads at zero.

At five kilometres the threshold for switching exclusive pairs ranges from 44.7% to 69.3%. These scenarios share inputs and are sensitivity checks. The fixed grouping of closures favours ties across that boundary by construction. The size of the advantage depends on the geography. Different hazard boundaries, unequal household sizes, refusal, hosting costs, inland camps or boats could change the ranking.

I used [ETOPO 2022](https://doi.org/10.25921/fd45-gt74), the [Spratt and Lisiecki sea-level stack](https://doi.org/10.25921/rd66-5820) and the [occupation inventory](https://osf.io/download/g3x6w/). The [route method](TEMARASHORE.md) connects dry cells by shortest planar paths without cutting wet corners. Modern relief with a changed waterline misses ancient dunes, local sea-level changes and slopes. Equal weight per home and then per cell measures geographic opportunity. It cannot tell us the distribution of actual journeys, danger or political power.

## Reproduction

Run `sh research/fields/ecology/replay_shorehosts.sh` from the repository root. The [replay](replay_shorehosts.sh) verifies three input hashes. See the [calculation](shorehosts.py), [results](shorehosts.txt) and [tests](test_shorehosts.py) against direct enumeration on all 256 four-home, two-cell access patterns. In the output each pairing is named by C’s partner, double requires two available alternatives and block closes the home pair. [Lean](ShoreHosts.lean) checks the central threshold and the equal coverage arithmetic given the counts. It cannot validate the map or establish any ancient agreement.
