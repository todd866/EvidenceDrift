# What did a boat change for the crew?

> **Working reconstruction · open for review.** AI-assisted route simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20boat%20routes)

[Who gets remembered when a crew comes home?](SKIPPERS.md)

Two families fall out over a share of the catch. One could move to relatives on another river and paddle back to the same productive shore. But who will lend them a boat? Who else knows how to bring it in through the surf? If both families depend on the same people to make the trip, the dispute has acquired a new audience.

That possibility changes how I picture a coast around 100,000 years ago. A stretch of shore could support many small, intermittently occupied camps while much of the work of organising life happened across them. People might need to keep a promise to someone several camps away, remember who had taught their children and agree on how to divide a load before setting out. A camp census would miss much of that society. A family with its own craft could use those connections to leave a bad arrangement. A family dependent on an invitation could find the old obligations followed it down the coast.

## The journey home

On a [model of the southern Cape](REACHES.md), I asked how much shore a crew could work from a base near potential fresh water. Then I asked how often it could keep working the **same ground** from a base served by another river system. The distinction matters. In one five-hour scenario a boat added 18.12 km². Of that, 14.92 km² still depended on a single modelled outlet. Elsewhere, 12.27 km² already reachable on foot gained an alternative outlet.

All rows allow five hours for travel out and back. The outward walk is 4 km/h and the outward paddle 3.9 km/h. Transfers take 15 minutes each way in total. The first two area columns are km². The final two percentages use all ground reachable with both modes available.

| Return speeds in km/h, walk / paddle | Foot alone | With craft available | Share of single-outlet walking ground gaining another outlet | Lost if all craft unavailable | Lost if the most important outlet unavailable |
|---|---:|---:|---:|---:|---:|
| 4 / 3.9 | 313.80 | 318.24 | 0.84% | 1.40% | 5.80% |
| 2 / 3.9 | 238.49 | 256.61 | 6.27% | 7.06% | 5.26% |
| 2 / 2.6 | 238.49 | 242.76 | 0.82% | 1.76% | 5.13% |

The middle row imagines a load that slows walkers while the paddlers maintain speed. **Only in that row does losing a common fleet cost more ground than losing any one outlet.** Cutting the travel time to two and a half hours leaves only 0.71 km² of extra ground in that scenario. A short excursion and a long trip home carrying food could give the same boat very different political importance.

The speed reference comes from [an experimental East Asian voyage](https://pmc.ncbi.nlm.nih.gov/articles/PMC12189942/). Five paddlers in the dugout Sugime cruised at about 3.9 km/h in calm nearshore water. That gives one physical comparison. The Cape craft, its presence at this date, walking speeds, delays and load effects are all hypothetical. No cargo mass or crew labour cost was fitted.

For equal-length routes in the middle row, walking takes 45 minutes round trip per kilometre of outward distance. Paddling takes 400/13 minutes per kilometre plus 30 minutes per trip. It saves time beyond 78/37 km each way, about 2.11 km. With the slower return paddle that threshold rises to 78/17 km, about 4.59 km. A bay can change the relative distances.

## Could they get ashore?

In a separate favourable case, a crew paddles twice as fast as it walks. Each direction has the time for ten kilometres of walking, including one kilometre's worth of transfer time if using the boat. Opening every shore edge gives 32.17% of previously single-outlet walking ground a second option. Allowing diagonal steps within land and sea without cutting corners gives 33.90%.

I then divided the coast into roughly kilometre squares and randomly assigned each square to one of four sets. Only one set at a time allowed launches and landings. Three assignments gave twelve overlapping scenarios. The gain fell to a median 14.07% (10.75–20.08%). Losing the fleet cost more ground than losing the largest outlet in all twelve cases on the 15 arc-second grid and just **five of twelve** on the 30 arc-second grid. These are sensitivity checks. The squares say nothing about where safe beaches lay. Coarsening changes drainage, eligible bases and coast geometry together.

## What kind of society fits?

I would start with overlapping networks of [hosts](HOSTS.md) and [crews](CREWS.md). An assembly of independent crews could enforce a settlement by refusing to sail together. A single household controlling boats could impose exactly the same loss of access. The model compares the consequences of those refusals with withdrawing one outlet's bases. It assigns no probabilities to either form of government. Losing access to boats always leaves every walking route intact. Losing an outlet still permits passage through its territory.

This also gives [status contests](../face/CONTESTS.md) a setting. A strong fighter might be valuable against a rival party and costly to tolerate aboard a boat. People might reward composure at a landing, generosity after a good catch and courage in a public bout in the very same season. The crucial history for facial protection would be who repeatedly received blows, at what ages and with what consequences for survival and family life. Even a detailed map of cooperation leaves those histories open. Inland hunting parties could face similar demands for restraint and trust.

## Reproduce the comparison

Use the [walking comparison](BYPASS.md) for the base and outlet definitions. At the 100,000-year snapshot the target is dry land within one kilometre of connected sea. The water collection trip and time at work are separate. A route either stays on land or walks to a launch, paddles one continuous sea leg, then walks to work. A boat waits at every permitted launch. The return retraces the route. Each boundary step counts half on land and half at sea. The calculation uses harmonic mean speeds for each mode and half the round-trip budget. Shortest paths start from every qualifying base grouped by downstream outlet. Multiple outlets can serve one base.

Relief and sea level cannot establish fresh water, occupation, rights, surf, tides, wind, prey or the value of any particular patch. The comparison omits offshore harvesting, moving camp with a boat and the cost of building one. Another outlet might dry up at the same time or belong to the same people. Area measures none of those dependencies.

From this directory run `sh replay_oars.sh` with uv, g++, curl, sha256sum and Lean via elan. The [runner](replay_oars.sh) checks both input hashes, rebuilds drainage, compares the full [output](oars.txt) and runs the tests. See [routing and scenarios](oars.py), [independent enumeration on a small grid](test_oars.py) and [Lean](Oars.lean). The theorems check two integer distance inequalities and the logical condition for fleet dependence. They do not verify the map or the historical interpretation.
