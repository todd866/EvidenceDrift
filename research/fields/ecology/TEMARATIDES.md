# Could a reply get back before the season ended?

> **Working reconstruction · open for review.** AI-assisted comparison of hypothetical calendars on reconstructed Moroccan shores. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Temara%20timing). A seasonal reading tied to an individual ancient collection event would be especially useful.

A visitor brings word that a family at another camp needs help. Someone carries the request north on the next collecting trip. Can the family learn the answer before it has to move on?

In one [Témara shore reconstruction](TEMARAFAMILIES.md), the answer depends on how often a single group returns to the water. Give each group two visits during a season. A request can travel all the way through the network, yet **no arrangement of those visits can carry a reply back**. Give the intermediary a third visit and a round trip becomes possible. In another reconstruction a second intermediary can carry the reply without anyone making an extra trip.

## Where the calendar comes from

At Guy-Ville near El Harhoura, [Jeanjean and Nespoulet, pp. 166–168](https://www.researchgate.net/publication/376150914_La_collecte_de_moules_sauvages_sur_la_plage_de_Guy-Ville_El_Harhoura_Temara_Maroc_Archeologie_et_ethnologie_regards_croises_en_milieu_urbain) describe modern mussel gathering concentrated from March through October. Storms, low spring tides, household finances and demand all affect attendance. Commercial collectors work lower on the cliff than people collecting for home use. Even simultaneous visitors to one beach can spend their time in different places.

The [ancient shell record at El Mnasra](MNASRA.md) gives reasons for visiting different parts of a shore. I found no calendar in these sources that places ancient groups on particular tides together. The eight opportunities below are invented windows within a season, with no assigned dates or correspondence to eight modern months. The archaeological age ranges cannot establish simultaneous occupation.

## Three ways to connect four camps

C stands for Contrebandiers, E for El Mnasra, H for El Harhoura 2 and D for the Dar es-Soltan locality. A group can reach any dry work cell within five kilometres along the [model paths](TEMARASHORE.md) and within one kilometre of the Atlantic. At a given landscape snapshot I kept the largest combinations of camps able to reach each place, discarding combinations contained in others. Each letter group below indicates who *could* meet at a single location.

| Possible meetings | Geography | Schedules allowing C's request to reach D | Schedules allowing a reply to reach C |
|---|---|---:|---:|
| CEH and HD | Only H connects the two grounds | 40,768 (6.63%) | 0 |
| CEH and EHD | Either H or E can connect them | 77,392 (12.59%) | 924 (0.15%) |
| CE, EH and HD | Three separate links | 2,744 (0.45%) | 0 |

Each row counts the same 614,656 calendars. Each of four camps independently chooses two of eight opportunities, giving 28 choices per camp. Every calendar has equal weight by construction. Camp members remember the message between visits. A recipient can give an immediate answer to the visitor who brought the request. Reaching a different meeting place takes another opportunity. The model asks whether *some* choice of destinations works given those attendance dates. People might fail to coordinate or deliberately avoid one another. These percentages describe feasibility within this exercise.

On the finer grid the first pattern occurs at seven of eleven central sea-level snapshots and the second from 101 to 98 thousand years ago, including 100 thousand years ago. Both coordinate sets give that result. On the coarser grid the excavation positions give the first pattern throughout. The inventory positions give the third at four dates and the first at seven. **The availability of a second intermediary at 100 thousand years ago is sensitive to grid resolution.**

## Why timing matters to political relationships

In the first pattern, ignoring order and combining every possible encounter over the season connects C to D in 154,336 calendars (25.11%). Only 40,768 permit the request to move in the required order. H must hear the request in the south, carry it north and return south with the answer. Two visits cannot cover all three. With two intermediaries, H could take the request north and E could carry the answer south.

Holding the first pattern fixed gives three further checks.

* **Seasonal concentration.** If everyone chooses two visits from the same four opportunities, 348 of 1,296 calendars (26.85%) permit delivery. The reply remains impossible.
* **A regular visitor.** If H alone makes three visits, 11,956 of 1,229,312 calendars (0.97%) permit a reply across eight opportunities. Concentrating everyone into four opportunities raises that to 78 of 864 (9.03%).
* **Seasonal separation.** Give C the first four opportunities and D the last four, leaving E and H free to use all eight. With two visits each, 4,392 of 28,224 calendars permit delivery. Reverse those seasons and none permits it. The unordered count stays at 5,328.

A household able to keep someone near the coast through another round of collecting could help other families confirm obligations. Caches, hospitality or access to other foods might make that extra visit affordable. The same apparent position of influence could disappear if people met inland, sent a dedicated messenger, split into several parties or waited for another season. A durable object could also preserve a request beyond the stay of the person who made it. The calculation supplies no evidence that one family held authority.

## Reproduce

Run `sh research/fields/ecology/replay_temaratides.sh` from the public root. [Replay](replay_temaratides.sh) verifies the same relief, sea-level and occupation files as the [four-location analysis](TEMARAFAMILIES.md). The [code](temaratides.py) counts schedules by remaining visits and the possible locations of the request and its answer. It keeps alternative paths open without counting one calendar twice. The unordered comparison pools possible links, including alternatives that require different destinations during the same window. It is an optimistic benchmark.

[Results](temaratides.txt) encode C, E, H and D as 1, 2, 4 and 8, adding the numbers for a shared place. They include fixed opening orders for the two-ground cases. [Tests](test_temaratides.py) independently enumerate all four-window calendars for the three patterns and check event order. [Lean](TemaraTides.lean) checks only the timing fact that three strictly ordered visits cannot fit into two distinct windows.
