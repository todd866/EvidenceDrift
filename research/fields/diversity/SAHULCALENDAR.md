# Seven days at sea, six months on the route

> **Working reconstruction · open for review.** AI-assisted audit of a published voyage calendar. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Sahul%20voyage%20calendar). This is a historical scenario, unsuitable for navigation.

A boat that can carry a family for three days need not carry six months of food. A family that spends six months moving between islands must still eat, find water, repair equipment and learn when to leave. That could mean living off local resources, joining relatives, bargaining with residents or becoming residents themselves. Each arrangement changes who can travel and which skills can spread.

[Bird and colleagues](https://doi.org/10.1038/s41598-019-42946-9) illustrate a northern approach to Sahul through sites 4, 6 and 8. **The three modelled voyages total seven days. The shortest itinerary following the selected launch weeks takes 183 days**, even if every crossing succeeds and the party can move instantly from each landing to the next departure point. The paper models separate crossings. I added the requirement that the same party make them in order.

## What the dates actually date

A [hand stencil on Muna](https://doi.org/10.1038/s41586-025-09968-y) has a reported minimum age of 67,800 years from overlying mineral deposits. [Madjedbebe](https://doi.org/10.1038/nature22968) in northern Australia has a proposed occupation age around 65,000 years, with [debate about the association of objects and sediments](https://pmc.ncbi.nlm.nih.gov/articles/PMC6112744/). Neither site dates a particular boat trip. Subtracting these two numbers would give no useful estimate of transit time. The [maternal lineage chronology](LANDFALL.md) concerns another set of events.

The sailing study considered visibility at sea levels relevant to 50 and 65 thousand years ago. Its ocean simulations use weather and currents from 1993–2007. Dates below refer to that modern analogue. There is no basis here for assigning a March departure to the first people who reached Sahul, or for moving this timetable back to 100,000 years ago.

## Fitting the voyages together

I extracted the optimal columns of [Supplementary Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6579762.1/41598_2019_42946_MOESM2_ESM.pdf). The last column below comes from the plotted optimal panels of [Supplementary Figures 8, 10 and 12](https://pmc-oa-opendata.s3.amazonaws.com/PMC6579762.1/41598_2019_42946_MOESM1_ESM.pdf#page=8).

| Site | Launch window | Selected years out of 15 | Days at sea | Modelled arrivals |
|---|---|---:|---:|---:|
| 4 | March 1–7 | 8 | 3 | 87.4% |
| 6 | March 1–7 | 7 | 2 | 68.2% |
| 8 | September 1–7 | 15 | 2 | 91.6% |

Only 1995, 1996, 1998 and 2002 appear in both March lists. Launching from site 4 on March 4 in any of those years permits a March 7 departure from site 6. The party arrives March 9 and must wait 176 days for September 1, reaching the final destination on September 3. Starting March 5 misses the second window. The calculation uses a common hour of departure and whole days. The original simulations varied launch hour within each day.

I allowed each party to wait as long as needed and chose the first eligible onward date. Leaving earlier can never remove a later opportunity under that rule. A transfer allowance covers time to reach the next departure site, rest, repair or secure permission. I apply it after each intermediate leg. Zero is deliberately generous. The simulated endpoints need not coincide with the next launch point.

| Minimum transfer time | Starts finishing that year | Within 730 days | Median elapsed days |
|---|---:|---:|---:|
| None | 16/56 | 36/56 | 548 |
| One day | 12/56 | 34/56 | 549 |
| Three days | 4/56 | 30/56 | 551 |
| Four days | 0/56 | 28/56 | 731 |

All 56 starts have a completion date inside the archive in this example. The medians describe earliest possible completion from uniformly counted start dates, conditional on successful legs. They do not measure an ancient travel-time distribution.

## How much is imposed by the selected weeks?

* Repeat the same weeks in every year. With immediate transfers, 60 of 105 starts finish that year. Three starts run beyond the archive. Among the 102 with observed completion dates the median falls to 186 days.
* Keep the published years and move only the site 6 week two weeks later. Now 28 of 56 starts can finish that year even with a week between voyages. Moving that window one week earlier reduces same-year completions to zero even with instant transfers. Neither change carries the published arrival rates with it.
* Prepend site 1 as a generous timing exercise for approaching Sulawesi. Using the table's one-day optimal duration and assuming instant onward access across Sulawesi, 9 of 77 starts fit the same year. Two days per transfer eliminate all nine. I use the table here because the main methods give a general optimal range of two to seven days. This extension omits the journey across the island.

Multiplying the three published percentages would assume the next group of launches has the right timing and success distribution. For example, suppose each selected site 4 date has equal weight and 87.4% is rounded to the nearest tenth of a percentage point. Of all site 4 launches, **15.9% to 28.6%** could both reach the first target and start on a date compatible with same-year completion at zero transfer time. At most 40/56 could succeed outside those dates, and only 16/56 start inside them. This bound says nothing about success on the next two legs. The selected weeks and years also rely on information that crews may have lacked before leaving.

## What could persist across seasons?

The calendar makes a staged history plausible. Families could settle for a season, learn the next crossing from people already there and send a different crew onward. Under that history a route could carry knowledge, spouses and equipment across more islands than any individual travelled. A single party could also make the journey with long stays. The [founding population simulations](LANDINGS.md) aggregate arrivals by year and cannot distinguish those arrangements. Evidence of repeat visits, local provisioning or material carried back in the opposite direction would be especially useful.

Run `sh research/fields/diversity/replay_sahulcalendar.sh` from the repository root. The [script](sahulcalendar.py) verifies the table hash and reads the launch windows. The 87.4% figure is a manual plot reading. The [output](sahulcalendar.txt) includes all scenarios and censored starts. [Tests](test_sahulcalendar.py) compare earliest departures with exhaustive small schedules and check overlap bounds. [Lean](SahulCalendar.lean) checks the first transfer rule, minimum elapsed time and the first-leg bound given the stated inputs.
