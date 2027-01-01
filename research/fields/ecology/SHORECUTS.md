# Could a connected coast leave all its meeting places underwater?

> **Working reconstruction · open for review.** AI-assisted spatial analysis of the Témara coast. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Temara%20meeting%20cells). Local relative sea levels and dated shelf relief would improve the reconstruction.
[Follow-up using interpolated coastlines](SHOREDGE.md) finds a modern distance discrepancy and a surviving mainland chain on both grids at the higher water level at 100 thousand years. The central one-kilometre result persists.


At the central sea-level estimate for 100,000 years ago, **58 model cells near the Atlantic shore were reachable from at least two of four Moroccan localities. Removing any 20 meeting cells still leaves all four connected. Every one of the 58 lies in the model's present ocean.**

This is a result about geography. It assumes people could travel up to five kilometres each way on dry ground and meet within one kilometre of the water. It uses the finer grid and published excavation positions. We have no count of actual encounters. One repeatedly used place, many places, and no meetings at all remain possible.

## Where a reply might travel

The [earlier reconstruction](TEMARAFAMILIES.md) links Contrebandiers, El Mnasra, El Harhoura 2 and the Dar es-Soltan locality by separate potential meetings. A party could collect food with one neighbour and pass news to another farther along the beach. The [El Mnasra chronology](https://doi.org/10.1371/journal.pone.0261282) and [shell finds](SHELLSIZE.md) give reasons to take shore use seriously. Broad occupation intervals cannot establish that the groups lived there together. Even with contemporaneous visits, [their timing](TEMARATIDES.md) could prevent a reply.

Suppose shell collection brought people together close to the water. A shell brought back to a cave might survive there while the place where someone learned of another group's needs lies offshore. Suppose instead people carried the catch inland before sharing it. That change alone moves possible encounters onto ground still accessible on foot.

## How far inland would meetings need to extend?

I let the meeting area extend inland from the ancient water while holding the trip allowance fixed. The table gives the smallest width allowing a chain through meeting cells above modern zero elevation at 100,000 years. The two sets of site coordinates give the same displayed widths.

| Global sea-level scenario | Finer grid, 15″ | Coarser grid, 30″ |
|---|---:|---:|
| Lower, −36.28 m | 2.78 km | 2.96 km |
| Central, −19.49 m | 1.48 km | 1.79 km |
| Upper, −9.29 m | 0.60 km | 1.20 km |

At the upper water level even the one-kilometre result changes with resolution. At the central level, widening the band to two kilometres leaves 23 of 131 shared cells above zero on the finer excavation map. It takes seven deletions to break the remaining chain. On the coarser map only three of 29 remain, and losing one particular cell suffices.

Across eleven central estimates from 105 to 95 thousand years ago, the one-kilometre band has **zero shared cells above modern zero on every date** in all four map settings. Yet the full band always connects the four. The two-kilometre band retains a chain above zero at five dates on the finer grid and three on the coarser grid. Three kilometres suffices on every central date. With lower water levels even two kilometres never suffices in these runs.

This supports a narrow reading of the missing record. There are many ways for near-water contact to leave its meeting ground offshore. A general claim that the geography of coastal social life has vanished would miss the short distances needed to bring some of it back onto surviving land.

## Counting places that hold the chain together

For each candidate cell I list which bases could reach it. Divide the four bases into two nonempty groups in all seven distinct ways. A cell crosses a division if at least one base on each side could reach it. Each division must have a crossing for a connected chain. The fewest crossing cells over the seven divisions gives the smallest number of meeting cells whose removal could disconnect the chain. A cell serving three bases counts once per division. Deleting a meeting opportunity leaves travel routes unchanged. For the width calculation, take the closest eligible crossing to the ancient water in each division, then the largest of those seven distances.

I also compared the surviving cells with an equally sized uniform subset of the shared cells using exact inclusion and exclusion over the seven divisions. On the central two-kilometre excavation maps the expected counts of connected dates under this comparison are 4.76 and 2.22, against five and three observed. These numbers give little reason to infer that submergence preferentially removed crucial links beyond the number of places lost. In the narrow central band there are no surviving shared cells to compare.

## Limits and replay

The [ETOPO 2022 grid](https://doi.org/10.25921/fd45-gt74) supplies modern relief. The [global sea-level series](https://doi.org/10.25921/rd66-5820) supplies alternative water levels without probabilities. Neither resolves local uplift, sediment, cliffs or the ancient shape of the beach. The coarser cells average four fine cells. They are too large to treat the displayed precision as field accuracy. Distance to the ocean uses cell centres. The elevation filter applies to meeting places alone. Ancient routes can also cross ground now underwater. A submerged deposit can survive and an exposed one can erode.

Run `sh replay_shorecuts.sh` here with uv and Lean 4.36.0. [Replay](replay_shorecuts.sh) pins three input hashes and dependencies. [Code](shorecuts.py) uses the [existing route model](temarashore.py) and [site inventory reader](temarafamilies.py). [Results](shorecuts.txt) use 0 for central, 1 for lower and 2 for upper. [Tests](test_shorecuts.py) compare cuts and random subsets against direct reachability in 330 small examples and test all 32 site masks in a width example. [Lean](ShoreCuts.lean) checks only the arithmetic of losing fewer than the minimum crossing count and of losing every crossing.
