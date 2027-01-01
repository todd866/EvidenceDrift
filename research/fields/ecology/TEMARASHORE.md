# Three surviving caves and a missing meeting ground

> **Working reconstruction · open for review.** AI-assisted landscape analysis of the Atlantic coast of Morocco. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Temara%20shore%20access). Local palaeoshoreline maps or independent constraints on crustal movement would help most.

Imagine finding shells and worked bone in separate caves. If people shared a beach, an archaeologist might recover what each party carried home and miss the place where people watched one another work. Would that geography have been possible near Témara around 100,000 years ago?

**In one reconstruction, three caves could reach a common strip of shore at every sampled date, and every eligible meeting place lies underwater today.** The conclusion depends on sea level, the distance people could travel and what counts as shore. There is no evidence here of a particular meeting or simultaneous use of the caves.

## Why these three places?

[Contrebandiers](https://escholarship.org/content/qt5dk7m3fd/qt5dk7m3fd.pdf#page=4) has worked bone in deposits dated about 120–90 thousand years ago and [evidence relevant to hide processing](HIDES.md). [El Mnasra](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0261282) lies about one kilometre away. Its subunit 8b spans 108–86 thousand years ago in the combined 95% model interval. The [shell analysis](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0338785) distinguishes food collecting from the acquisition and use of potential ornaments. [Dar es-Soltan 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6169849/) lies about 8.7 km from Contrebandiers and has a reported bone artefact around 90 thousand years old. That find is younger than the landscape snapshots below. I use the published cave positions as fixed geographic references throughout.

At the central 100,000-year estimate, water is 19.49 m below the modern grid reference. On the finer grid the nearest dry work ground within a kilometre of the sea is 1.77 km from Contrebandiers, 2.15 km from El Mnasra and 1.73 km from Dar es-Soltan 1 along model routes. The two close caves can reach the same cell within **2.15 km** each. Including the third raises the shortest possible maximum trip to **5.37 km** one way. The cost of reaching a common place could therefore be quite different from the cost of collecting food close to home.

## Could a shared place persist?

I took eleven snapshots at thousand-year intervals from 105,000 to 95,000 years ago. A work cell qualifies if it is dry, close enough to connected sea and reachable by a dry route from every cave within the trip allowance. A single cell represents an area hundreds of metres across. Several locations within it could serve different purposes.

| Grid | Distance to sea | Trip allowance | Dates with common access | Fewest cells covering all dates | Dates with a common cell above modern zero |
|---|---:|---:|---:|---:|---:|
| 15″ | 1 km | 5 km | 0 | Impossible | 0 |
| 15″ | 1 km | 6 km | 11 | 2 | 0 |
| 15″ | 1 km | 7 km | 11 | 1 | 0 |
| 30″ | 1 km | 6 km | 8 | Impossible | 0 |
| 30″ | 1 km | 7 km | 11 | 2 | 0 |
| 15″ | 2 km | 6 km | 11 | 1 | 3 |
| 30″ | 2 km | 6 km | 11 | 1 | 0 |

In the 15″, 1 km, 6 km case the union covers 2.49 km², just 14 cells. All 14 belong to today's connected ocean in the grid. At the two lowest central water levels, only two cells qualify at each date. There is no single cell common to all eleven dates. Allowing another kilometre of travel makes a fixed location possible. Alternatively, widening the coastal band to two kilometres leaves 1.07 km² of fixed options at the original six-kilometre allowance, all underwater today.

The distinction has political implications. A repeatedly useful stretch of ground could reward people who maintained access, stored tools or arranged hospitality there. Moving among several beaches might instead reward relationships with a wider set of hosts. The same families could also have moved between the caves without needing anyone's permission. A change of grid cell says little about whether anyone crossed a social boundary. The [southern Cape comparison](NEIGHBOURS.md) likewise allows continuity inland while coastal work moves.

## Where the reconstruction breaks

At 100,000 years the lower and upper published sea-level bounds are −36.28 and −9.29 m. Under the six-kilometre allowance and one-kilometre band on the finer grid, the lower case leaves 0.36 km² of common ground, all submerged today. The upper case leaves 2.31 km², of which about **1.07 km² remains above modern zero**. The coarser grid gives no such surviving option at the upper bound. These alternatives alone prevent a confident claim that the meeting ground has been erased.

I used [NOAA ETOPO 2022](https://doi.org/10.25921/fd45-gt74) over 33.5–34.5° N, 7.5–6.5° W, and the seven-record short series from [Spratt and Lisiecki](https://doi.org/10.25921/rd66-5820). The global stack supplies scenarios. It does not resolve local relative sea level, uplift, erosion, dunes, tides or ancient sediment. Modern dry ground need not preserve deposits. A submerged cell could retain archaeological material. Neither grid identifies safe entry, rocky collecting surfaces, potable water or occupation.

The 30″ grid averages blocks of four 15″ cells. It is a resolution check on the same relief. The Atlantic connects through cell sides to the western boundary. Dry paths join eight neighbours with diagonals allowed only when both bordering cells are dry. Lengths use a local approximation at 34° N and ignore slope. Each cave connects to its nearest dry cell centre by a straight segment of at most 0.21 km in these runs. The coastal band uses straight distance to a sea cell centre. The coarse one-kilometre band is barely one cell deep. Decimal places distinguish calculations and exceed geographic accuracy.

## Reproduce

Run `sh research/fields/ecology/replay_temarashore.sh` from the public root. [Replay](replay_temarashore.sh) verifies both downloaded files by SHA-256. The [calculation](temarashore.py) uses the [existing sea-level reader](shelfarea.py), shortest paths and an exact search over sets of dates served by each work cell. [Output](temarashore.txt) includes both 100,000-year bounds before the central sequence. An infinite distance means no reachable qualifying cell within the crop. [Tests](test_temarashore.py) check diagonal travel, disconnected water and all 512 three-date, three-cell coverage tables against exhaustive search. [Lean](TemaraShore.lean) checks only the logical obstruction to a fixed location when two dates have disjoint options.
