# Did sharing precede a place on the crew?

> **Working model · open for review.** AI-assisted simulation with invented crews and published season totals. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Crew%20calendar). No individual records are used.

[Claims that survived absence](ABSENTSHARE.md) distinguish corporate and craft entitlements from later help between crew members.

A family sends fish to a neighbour who stayed ashore. Weeks later the two households send people out in the same boat. Perhaps the gift helped someone decide whom to trust at sea. Reverse the order and another history comes into focus. People who already know how to work together may keep a place open for someone recovering from illness.

**Two constructed seasons preserve every person's daily attendance, the sizes of all crews each day and every pair's total trips together. For 384 pairs, every day when only one person sails comes before their first shared trip in one season and after their last in the other.** Even a detailed attendance register can leave the direction of a relationship unresolved.

## What the fieldwork recorded

In [Nolin's Lamalera study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3294417/), observers recorded men returning in large boats over 88 hunting days in 2006. The study reports 907 hunts and 6,870 person-days. Of those, 6,780 were linked to 300 men. After residence, pedigree, lineage and participation filters, 215 regular hunters contributed 6,049 days. The paper counted shared boat days for 23,005 pairs and adjusted for participation by fitting equal margins.

After the season, 317 households reported recurrent food transfers. Either side could report a tie. The author describes crew members helping when someone could not go out. That is a valuable field observation. The published network analysis compares how lineage and pedigree relate to each activity. The household reports do not date every transfer or say who first gained a berth because of one. The underlying boat observations contain timing that the season matrix discards.

This also qualifies the [earlier crew comparison](CREWS.md). Membership in a productive group creates exposure to common losses at sea. It can simultaneously provide protection against a different loss, being unable to work while the others go out. The same partner can be poor insurance against bad weather and good insurance against a personal injury.

## A calendar experiment

The program matches the six seasonal totals above and the 215-person subset size. All rosters, membership filters implicit in the subset, attendance patterns and pair assignments are hypothetical. It does not fit the actual pair matrix, daily fleet sizes, lineage composition, catches or household network. Each invented person sails at most once per day. The 90 unlinked observations have distinct placeholders. The other 85 identified participants outside the regular subset can sail more than five days because the published filters also considered eligibility.

Take 192 of the 215 regulars and organise them in six blocks. In each block four teams of eight normally sail intact. On seven days, two teams each send four members to form a mixed boat, with the remaining halves forming another. The other two teams do likewise. Each mixed boat joins 16 pairs across the original teams. Four boats in each of six blocks give 384 focal pairs.

Each person sails 28 days, seven with their focal partner. For the other 21 trips each, the two teams can sail on the same day in separate boats or on different days. The program builds all 22 possible counts of days apart in each direction. It holds fixed even the full list of boat rosters across the season, allowing the date of a roster to change. Other participants fill the remaining 235 launches.

| Days sailing without the partner, per direction | Days with only one sailing, summed over focal pairs | Chance of at least two opportunities each way at 0.1 per day | At 0.3 per day |
|---:|---:|---:|---:|
| 0 | 0 | 0% | 0% |
| 2 | 1,536 | 0.01% | 0.81% |
| 14 | 10,752 | 17.25% | 90.73% |
| 21 | 16,128 | 40.36% | 98.89% |

These are hypothetical probabilities for one pair. Suppose each day when only one sails independently produces a transferable surplus with probability p. Square the probability of at least two successes in n trials because the two directions use disjoint days. Seasonal conditions could link those days. Several partners might also claim the same surplus. Pair-days count opportunities to consider someone, not portions of food. A household may have other earners or stored food. Nothing here requires an actual gift.

## Holding daily attendance fixed too

For the timing comparison keep 14 days apart per direction. Each block has seven early and seven late days when all four boats sail. On one set of dates use mixed boats and on the other use intact teams. Swap the two sets. The 28 days when just one partner sails all fall between them. The program verifies identical daily attendance, identical daily crew sizes and identical seasonal co-crew counts for every pair. It moves only the assignment of people to boats on those full days.

One can put exactly the same hypothetical gifts on the intervening dates in both calendars. Their timing relative to joint work reverses. Even the earlier gift could reflect years of shared history before the observation period. To distinguish recruitment from support, connect dated catches and divisions to household transfers, past service, invitations and refusals. Knowing who was eligible but left ashore would help distinguish exclusion from voluntary absence.

On a much older coast, a landing might be where visitors learned whom to approach through [watching a distribution](RECEIVERCHANGE.md), where established crews fulfilled obligations, or both. The season totals show why it is worth reconstructing the order of work and distribution before assigning political authority to whoever controlled a landing.

## Replay

Run `sh replay_crewcalendar.sh` here with Python 3 and Lean 4.36.0 via elan. The [simulation](crewcalendar.py) checks all calendars and their reversals. The [results](crewcalendar.txt) include the 0.5 sensitivity case. [Tests](test_crewcalendar.py) enumerate short catch histories and independently recount attendance. [Lean](CrewCalendar.lean) bounds days apart given attendance and shared trips. The proof covers the counting constraints. The simulated rosters demonstrate attainability. [Replay script](replay_crewcalendar.sh).
