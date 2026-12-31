# Did the sea provide more when the land provided less?

> **Working reconstruction · open for review.** AI-assisted analysis of published community totals. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Baffin%20harvest%20timing). I would particularly welcome corrections about the meaning of the survey counts and local accounts of how the catch was distributed.

[When several camps need the same partner](PARTNERS.md)

A person who can hunt on land and at sea has more ways to feed a family. Whether that protects the family in a bad month depends on what happens to the second opportunity just when the first falls short.

In eleven Baffin reporting areas, **at least 60% of the annual entries for successful caribou hunters must also count as successful ringed seal hunters in the same area and year**. Yet a larger than usual seal harvest accompanied a smaller than usual caribou harvest only a little more often than when I shuffled whole years. People clearly drew on both environments. Their access to both could still leave them exposed to a common setback.

## How much overlap can we see without names?

The [Nunavut Wildlife Management Board's 2004 Nunavut Wildlife Harvest Study](https://storage.googleapis.com/public.assets.arcticeider.com/education/edu_uploads/nunavut-wildlife-harvest-survey.pdf#page=33) reports how many hunters harvested each species and how many harvested anything. Take one reporting area in one year. If 80 people took caribou, 90 took seals and only 120 took anything, at least 50 must be in both lists. This example illustrates the calculation.

I applied that rule separately in each of 55 area-years from June 1996 through May 2001. I also checked each month. Anyone in both lists in a single month must appear in both annual lists, so I took the larger of the annual minimum and the largest monthly minimum for that area-year. Adding all twelve months could count one person repeatedly.

| Count across area-years | Entries |
|---|---:|
| Harvested anything | 6,978 |
| Took caribou | 3,459 |
| Took ringed seals | 5,217 |
| Minimum in both using years alone | 2,067 |
| Minimum in both after checking months | 2,083 |
| Upper limit from smaller annual lists | 3,397 |

These are bounds under the report's counting definitions. The same person can contribute in several years or areas. The 60% figure weights hunter entries equally, so large communities contribute more. No individual records were used. A common workforce could still divide tasks by season, rely on different partners, or share equipment and food across households.

## Two different kinds of protection

I compared the estimated numbers of animals harvested within each area. First I asked whether the two usual calendars fit together. Next I subtracted the area's own five-year average for each calendar month. That compares a poor June with other Junes. Finally I compared annual totals.

| Comparison | Areas with negative correlation | Median correlation |
|---|---:|---:|
| Usual monthly cycles | 6 of 11 | −.258 |
| Departures from the usual month | 5 of 11 | +.041 |
| Annual totals | 4 of 11 | +.281 |

Three areas had opposing seasonal cycles but positively correlated annual totals. Each annual comparison has only five observations. A low harvest might reflect effort, weather, access, decisions to pursue other foods or survey coverage as well as animal abundance.

Across 660 area-months, the caribou estimate was below its usual monthly value **353 times**. The seal estimate was above its own usual value in **167** of those months (47.3%). I paired the five seal years with the five caribou years in all 120 possible orders. I kept June paired with June, preserved months within years and applied the same rearrangement to every area so regional events stayed together.

The rearranged average was **158.2** (44.8%). Nineteen orders gave at least 167. Removing one area at a time left an excess of 2.2 to 11.4 months over the corresponding average. This is a timing comparison. Timing an above-average catch to a shortfall tells us nothing about whether it supplied enough food to cover the loss. Trends and changing reporting make the orders an imperfect reference for chance.

On those same 353 occasions the number of successful seal hunters was above usual 190 times, against 184.6 under rearrangement. When both measures are counts of successful hunters the comparison changes. There were 347 months with fewer successful caribou hunters than usual, and 171 had more successful seal hunters than usual against 182.2 under rearrangement. A few large catches and a wider distribution of opportunities have different implications for who might need help.

## What carries back to an earlier shore?

I would give more weight to people acquiring both sets of skills than to a division into permanently separate populations based on where their remains were found. This example establishes that extensive overlap is possible. It cannot tell us its frequency in Pleistocene Africa. Modern Inuit communities have their own histories, technology, provisioning and rules of access. The two hunts also represent only part of the food supply.

A family might benefit from a coastal alliance even in a year when both local hunts were poor. The valuable connection might be to a **different stretch of coast**, a store of food, or someone willing to lend equipment. The [regional climate comparison](CLIMATE.md) leaves that geography open. To distinguish these histories I would look for evidence of who could travel, whose stores were accessible and which shortages were shared between destinations. The harvest totals cannot identify recipients, transfers, hunger or political authority.

## Source and checks

I used section 6.1 of the [study by Heather Priest and Peter J. Usher](https://storage.googleapis.com/public.assets.arcticeider.com/education/edu_uploads/nunavut-wildlife-harvest-survey.pdf#page=138), counting Arctic Bay and Nanisivik together as published. Cape Dorset and Iqaluit lack the complete five years. I treated blank monthly species cells as zero. All 110 sets of monthly estimates sum to the printed annual estimates. Every positive monthly estimate has a corresponding successful hunter count and vice versa.

Sections 4–5 describe projection for nonresponse, recall and other limitations. The hunter counts and projected animal numbers are different measures. The Arctic Bay discussion flags possible underreporting of seals. The worked example on printed page 33 gives an interval of ±96 around 1,246 caribou while Table 11 labels ±49. I used the point estimates only. No sampling uncertainty has been propagated.

Run `sh research/fields/ecology/replay_harvest.sh` with curl, sha256sum, uv and Lean 4.36.0. [Replay](replay_harvest.sh) checks the source hash. [Code](harvest.py) locates monthly columns by position and handles the combined tables in Qikiqtarjuaq. [Output](harvest.txt) includes the correlations and sensitivity checks. [Tests](test_harvest.py) enumerate small lists and check the year rearrangement. [Lean](Harvest.lean) checks the overlap logic and percentage threshold conditional on the counts.
