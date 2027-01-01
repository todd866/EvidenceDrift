# Where does the next boat leave from?

> **Working reconstruction · open for review.** AI-assisted analysis of a published voyage model and modern relief. This is a historical scenario, unsuitable for navigation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Sahul%20transfers).

A family landing on the west side of an island might need a boat on the east side within days. They could take their own craft around the coast, arrange another boat at the far end, or settle until the next season. The value of knowing people at the next landing depends on how much time is left.

In one scenario for the northern approach to Sahul, **roughly 51 kilometres between voyages leaves only four of 56 starting dates compatible with the second March departure. A later transfer of 186 kilometres fits comfortably inside the calendar.** The contrast comes from the order of the sailing seasons. The distances depend on where a crew could land and how it moved afterwards.

## What was missing from the seven sailing days?

[Bird and colleagues](https://doi.org/10.1038/s41598-019-42946-9) model separate voyages from sites 4, 6 and 8. The [launch calendar](SAHULCALENDAR.md) puts the first two departures in March 1–7 and the third in September 1–7. The earlier calculation gave a family instant access to the next launch point. Here I use Buru and Seram as the two intermediate islands, following the [maps in supplementary figures 8, 10 and 12](https://pmc-oa-opendata.s3.amazonaws.com/PMC6579762.1/41598_2019_42946_MOESM1_ESM.pdf#page=8).

The [published coordinates](https://pmc-oa-opendata.s3.amazonaws.com/PMC6579762.1/41598_2019_42946_MOESM2_ESM.pdf) are launch centres. The authors released model vessels within ten kilometres of each. Even choosing the nearest edges of those circles leaves about 155.6 km between sites 4 and 6 and 246.9 km between 6 and 8. The original paper gives separate distributions of end positions. I do not have individual tracks linking one departure to the next.

I give the party a distance allowance for each initial sea passage. At 0.45 m/s averaged over the full three days from site 4, that allowance is 116.64 km. The boat can land anywhere reachable on Buru. From every such landing I calculate the shortest remaining transfer to the site 6 launch area. I repeat this for the two days from site 6 to Seram and the subsequent move to site 8.

| Assumed average progress over the initial passage | Buru mixed transfer | Buru by boat | Seram mixed transfer | Seram by boat |
|---|---:|---:|---:|---:|
| 0.25 m/s | 100.7 km | 112.5 km | 212.1 km | 235.9 km |
| 0.35 m/s | 69.9 km | 76.1 km | 191.9 km | 226.6 km |
| 0.45 m/s | 50.8 km | 52.7 km | 185.9 km | 195.9 km |
| 0.55 m/s | 23.5 km | 24.4 km | 171.1 km | 180.5 km |

**These speeds are scenarios.** The original 0.25 m/s describes directed headway added to winds and currents. It does not specify total progress over the ground. I have no basis for treating any row as typical. Each minimum can also require a different landing and a different point inside the next launch circle. Chaining the minima permits free repositioning within that circle.

## How much slack was there?

The first two weeks coincide in four of the eight selected starting years. At a common launch hour the three-day passage leaves at most three days to transfer. With a 20 km daily transfer allowance and 0.45 m/s on the first passage, either mode takes three whole transfer days. March 1 is the only possible first date in each shared year, down from four dates with instant transfers. The earliest finish shifts from 183 to 186 elapsed days. March 7 to 9 at sea still leaves 176 days before September 1. Even a 196 km transfer at 20 km per day uses only ten of those days.

With 0.25 m/s total progress the constraint is stronger. Even a straight line leaves at least 155.6 − 64.8 = 90.8 km after three days. Three more days at 30 km per day would fall short. With 0.55 m/s and transfers at 20 km per day, eight starting dates remain. A party could also travel outside the selected weeks. The paper's optimal percentages cannot be carried over to those dates.

The Buru comparison gives little evidence that walking across the island would save much distance at 0.45 m/s. Going by boat adds about two kilometres on this grid. A second boat would matter more if the first needed repairs, if a crew had local knowledge of the onward route or if terrain made the land crossing costly. A community that already lived at the next departure point could send a different party altogether. The same-party timetable places no limit on how quickly a resident crew could leave.

## What changes with the map?

The table uses [ETOPO 2022](https://doi.org/10.25921/fd45-gt74) at 15 arcseconds with the waterline lowered by 75 m. With a ten-kilometre radius, changing to 30 arcseconds, lowering the waterline by 85 m or doing both puts the 0.45 m/s Buru mixed transfer between 50.5 and 51.1 km. All give four starts at 20 km per day. Changing both radii to 15 km at −75 m gives eight starts by the mixed route. The boat route gives eight on the fine grid and four on the coarse grid. It crosses the 40 km threshold.

I used eight-neighbour shortest paths with no diagonal cutting of wet or dry corners and a local planar approximation at 3.25° S. A landing crosses a shared cell edge. The boat option returns to water and travels to a wet cell in the next launch circle. The mixed option walks on connected land to any coast and pays straight-line distance from there to the next circle, assuming onward transport is available. That last segment ignores obstacles. The grid omits slopes, weather, tides, reefs, repairs and local changes in land level. The same daily allowance across modes is illustrative. Grid paths can also exceed true distances through discretisation. None of the counts measures actual successful crossings.

## Reproduction

Run `sh research/fields/diversity/replay_sahultransfer.sh`. The [replay](replay_sahultransfer.sh) checks the elevation tile by hash. [Code](sahultransfer.py) and [output](sahultransfer.txt) give distance limits and launch counts. The first three count columns use 10, 20 and 30 km per day for the mixed option and the last uses 20 for the boat. [Tests](test_sahultransfer.py) check coastline transitions, weighted starting points and corner rules. [Lean](SahulTransfer.lean) checks only the straight-line inequality and March date arithmetic conditional on the distances.
