# Did everyone need to meet on the same beach?

> **Working reconstruction · open for review.** AI-assisted comparison of possible meeting networks along the Moroccan Atlantic shore. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Temara%20meeting%20networks). The dates allow many histories of intermittent use.
[A follow-up on submerged meeting places](SHORECUTS.md) asks how many shared cells must disappear to break the chain and how far inland encounters could still leave a trace on land.


A family could collect mussels with one group and visit a different beach with another. News about a productive patch, a marriage proposal or a method of working skins could move between people who rarely saw one another. Even if the families left traces at separate caves, the shore where they learned from each other could be submerged.

Across eleven landscape snapshots around 100,000 years ago, **a chain of separate shore meetings could link four locations within a five-kilometre trip from each base. No single shore cell was within that allowance of all four.** This result holds on two related relief grids with two sets of site locations. The distinction depends on the distance allowance. The calculation measures opportunities for contact and says nothing about whether encounters were friendly, hostile or frequent.

## A chronology check changes the question

The [earlier reconstruction](TEMARASHORE.md) included Dar es-Soltan 1 as a geographical reference. Its reported bone artefact is younger than the study window. I checked the [regional occupation inventory](https://osf.io/download/g3x6w/) accompanying [Timbrell and colleagues](https://doi.org/10.1038/s41598-025-95573-y) against each thousand-year snapshot from 105 to 95 thousand years ago, including range endpoints.

* The Dar es-Soltan 1 entry overlapping the window spans 104–120 thousand years ago. It covers two snapshots. Dar es-Soltan 2 has a 90–113 thousand year entry and shares the same inventory coordinate. I treat the northern end as **one locality** throughout. The excavation-coordinate run uses Dar es-Soltan 1 as its geographic proxy.
* At [El Harhoura 2](https://www.sciencedirect.com/science/article/pii/S0047248414001869), two entries cover 81–103 and 102–114 thousand years ago. Together they touch all eleven snapshots. The [faunal record](MOSAIC.md) is also relevant to people sharing this landscape with large animals.
* At [Contrebandiers](HIDES.md) and [El Mnasra](MNASRA.md), at least one entry per site covers each snapshot. A broad dating interval can encompass millennia with no human visits. The inventory includes multiple layers and subdivisions. The rows cannot establish contemporaneous families.

I used the [three published positions from the earlier work](TEMARASHORE.md) plus the position reported in the [El Harhoura 2 field study](https://www.israbat.ac.ma/wp-content/uploads/2016/09/14-%20Nespoulet%20et%20al.%20%28151-168%29.pdf#page=4). The inventory position for Contrebandiers differs by 1.31 km. The other three differences are at most 0.22 km.

## How far does someone have to travel?

Two bases are linked if each can send someone to the same dry cell within one kilometre of the Atlantic. Each link may use a different place and a different trip. Trips begin at the bases. Nothing requires a person to finish the whole chain in one day. I found the shortest one-way travel allowance that connects everyone, then repeated the calculation without El Harhoura 2.

| At 100 thousand years ago | One place for Contrebandiers, El Mnasra and El Harhoura 2 | One place for all four | Chain linking four | Chain omitting El Harhoura 2 |
|---|---:|---:|---:|---:|
| 15″, excavation positions | 3.426 km | 5.370 km | 3.239 km | 4.767 km |
| 15″, inventory | 4.019 km | 6.035 km | 3.213 km | 4.763 km |
| 30″, excavation positions | 3.826 km | 5.637 km | 3.444 km | 5.321 km |
| 30″, inventory | 4.638 km | 6.475 km | 3.434 km | 5.358 km |

Decimals distinguish calculations and exceed geographic accuracy. The [earlier six-kilometre scenario](TEMARASHORE.md) illustrates the sensitivity. At that allowance the four locations could reach one common shore cell on 11 of 11 dates using the finer grid and excavation positions. Using inventory positions reduces that to two dates. A kilometre-scale location difference matters when a trip barely fits.

## Would a family at El Harhoura 2 have leverage?

At five kilometres, dropping that base breaks the shore chain at seven of eleven dates on the finer grid and all eleven on the coarser one. This could make intermediaries valuable if encounters had to coincide with coastal work. **Two changes remove much of that apparent advantage.**

First, allowing a meeting anywhere on dry ground connects the other three on every central date under all four map settings. At four kilometres even this wider option fails to connect the three on any central date. Travel cost matters as much as the restriction to shore work.

Second, an unrecorded camp could supply the same links. I searched for dry base cells from which someone could separately meet parties from each of the other three bases on shore within the five-kilometre allowance. This is a stronger requirement than simply joining the network. The base must stay in the same cell across all eleven central snapshots. Its meeting places can move.

| Grid and positions | Persistent candidate area | Within today's model ocean |
|---|---:|---:|
| 15″, excavation | 24.0 km² | 12.1 km² |
| 15″, inventory | 19.4 km² | 10.0 km² |
| 30″, excavation | 16.4 km² | 10.0 km² |
| 30″, inventory | 10.0 km² | 7.1 km² |

These areas include cells near known sites. They measure geographic opportunity with no filter for fresh water, shelter, cliffs or ownership. None is evidence for an undiscovered settlement. The model leaves room for both drowned intermediaries and alternatives on surviving land. A cave can appear indispensable in a map of excavations while the people occupying it faced many potential competitors for that position.

## Checks and limitations

I reused the [dry-route calculation](temarashore.py), [NOAA ETOPO 2022](https://doi.org/10.25921/fd45-gt74) and [Spratt and Lisiecki's global stack](https://doi.org/10.25921/rd66-5820). The coarse grid averages four fine cells. The sea-level scenarios do not reconstruct local uplift, erosion or sediment. With both published bounds added to each central date, the five-kilometre chain connects all four in 33 of 33 scenarios in every map setting. A single shared shore cell works in seven scenarios on the fine excavation map and zero on the other three. These scenarios have no probability weights.

Run `sh research/fields/ecology/replay_temarafamilies.sh` from the public root. [Replay](replay_temarafamilies.sh) checks three source hashes and pins dependencies. The [analysis](temarafamilies.py) minimises the longer trip for each pair, then uses a minimum spanning tree to find the smallest allowance connecting the network. [Tests](test_temarafamilies.py) compare 729 small weighted graphs with direct reachability and check candidate bases against individual routes. [Lean](TemaraFamilies.lean) checks only the logical difference between common and separate locations. [Output](temarafamilies.txt) reports the full sensitivity grid and the candidate areas for central estimates.
