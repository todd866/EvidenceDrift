# Can the same boat make both crossings?

> **Working reconstruction · open for review.** AI-assisted comparison of route constraints. Unsuitable for navigation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Sahul%20continuous%20journeys).

Imagine a crew nearing the eastern end of Buru. The easiest point to reach before the next departure could be a poor place to start the crossing to Seram. A crew with a detailed knowledge of local waters might aim for a particular departure point. A family staying another season might have time to explore. A resident community could send its own boat instead.

The [earlier calculation](SAHULTRANSFER.md) let a boat reach one side of a launch area and depart from another at no cost. **Removing that shortcut usually preserves the number of possible starting dates in this exercise. It can sharply restrict where a crew has to be.** In one example, 347 positions work for the incoming journey and 114 for the outgoing journey. Only nine work for both.

## One position for two journeys

I follow the northern example in [Bird and colleagues](https://doi.org/10.1038/s41598-019-42946-9), using their [launch centres and windows](https://pmc-oa-opendata.s3.amazonaws.com/PMC6579762.1/41598_2019_42946_MOESM2_ESM.pdf). An incoming crew leaves site 4, lands on Buru within three days and continues by boat to a wet grid cell in the site 6 launch area. The outgoing journey starts at that exact cell, reaches Seram within two days and continues by boat to the site 8 launch area. The final crossing from site 8 to Sahul is outside this calculation.

There are [four shared March windows](SAHULCALENDAR.md) in the selected modern weather years. Launching on March 1 gives three days after the first passage to reposition before March 7. At an illustrative 20 km per day that allows 60 km. Starting on March 2 allows 40 km. I always allow the second launch on March 7 and enough waiting to use the next September window. The Seram allowance is a separate budget for total travel between voyages, irrespective of how much time is spent ashore.

The example uses a ten-kilometre radius around each site, 15 arcsecond relief, a waterline 75 m below the grid reference and average progress of 0.45 m/s during each initial passage. This gives distance limits of 116.64 and 77.76 km. These are assumed speeds over the ground. Bird and colleagues added directed headway to currents and wind. Their marine simulation did not impose these limits.

| Seram transfer budget | Possible outgoing cells | Shortest Buru transfer reaching one | Cells meeting both requirements on March 1 | With 1 km tolerance | With 2 km tolerance |
|---:|---:|---:|---:|---:|---:|
| 198 km | 27 | 60.79 km | 0 | 0 | 0 |
| 200 km | 114 | 58.75 km | 9 | 0 | 0 |
| 202 km | 297 | 56.16 km | 57 | 11 | 0 |
| 205 km | 466 | 54.70 km | 115 | 44 | 2 |
| 220 km | 1,041 | 52.69 km | 306 | 190 | 81 |
| 260 km | 1,468 | 52.69 km | 347 | 216 | 91 |

At 198 km the separate calculations would allow four starts, one per shared year. No continuous journey fits. At 200 km all four return. The close spacing of these budgets was chosen to examine the transition. A few kilometres of modelling error could move it.

The tolerance test requires **every** grid centre within the specified distance to work on both sides. Land and positions outside the launch area count as failures. A crew may choose a different path for each position. This is a conservative spatial test of the available choices. It gives no estimate of navigation error, skill or the chance of a successful crossing.

## Which constraint matters most?

I first crossed four transfer budgets (180, 200, 220 and 260 km) with four speeds and eight map settings. Separate paths allowed at least one start in 78 of 128 combinations. Requiring a common position reduced the number of dates in just three of those 78. All three still had at least one date. Seven of the 78 had no position passing the one-kilometre test even on March 1. The finer budget sweep on the original map then revealed the complete loss at 198 km. The grid of scenarios is a sensitivity check, with no frequency interpretation for ancient voyages.

At 0.45 m/s and 200 km, changing the waterline to −85 m leaves ten compatible cells. Averaging the terrain into 30 arcsecond cells leaves two at each waterline. The coarse cells have about four times the area. None of these configurations has a position passing the one-kilometre test. Increasing the assumed speed to 0.55 m/s on the original map gives 1,442 compatible positions for March 1. If all 260 km of later travel are available at 0.45 m/s, every position a party can reach from Buru also works for the next leg. The free repositioning assumption then costs nothing in the count.

A family able to stay and provision itself on Seram might spread its onward travel across months. A party tied to a short visit, a seasonal food patch or a particular host could face a much smaller travel budget. The geography makes that difference worth considering. These islands could also have been settled in separate generations. No transfer budget or social arrangement is measured here.

## How to check it

The [terrain model](sahultransfer.py) lowers the waterline on [ETOPO 2022](https://doi.org/10.25921/fd45-gt74). I find every Buru shore reachable from the first launch area, then the shortest water path from those shores to each site 6 cell. For the other side I reverse the search. I retain every Seram shore within the onward budget from site 8 and compute the shortest initial crossing from each site 6 cell to that set. Reversal works because the water paths have equal cost in both directions. Actual currents break that symmetry. The model omits wave conditions, reefs, changes in shoreline shape, food and boat repairs.

Run `sh research/fields/diversity/replay_sahuljoin.sh`. The [script](sahuljoin.py) and [output](sahuljoin.txt) give the Seram budget, outgoing cell count, minimum compatible Buru transfer, separate and joined date counts, compatible positions for March 1 through 4, incoming March 1 positions and the two tolerance counts. Infinity indicates no qualifying departure point. The [tests](test_sahuljoin.py) check forward versus reverse search, small calendars by enumeration, incompatible journeys, tolerance distances and output consistency. [Lean](SahulJoin.lean) checks that the two separate counts alone permit any overlap from zero to 114. Locating the nine shared cells requires the maps.
