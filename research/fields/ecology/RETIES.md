# Did the same people come back together?

> **Working reconstruction · open for review.** AI-assisted network reanalysis and simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Which%20partners%20returned).

[What returned when a coastal community rebuilt?](CHENEGA.md)

A landing could fill with people again after a long interruption. Three histories might leave much the same debris. An old crew returned. Relatives took the places of missing members. Or people assembled a new crew around a few familiar organisers. Even knowing that the gatherings were equally large would do little to choose among them.

[The comparison across a flood](FRIENDS.md) raises exactly this problem. In one inland Tsimane village, the same 56 men made 120 nominations for support outside close kin in 2009 and 119 in 2017. **Only 29 of the original pairs appeared at both ends.** Of those, 14 appeared in the intervening survey too. The apparent stability of the total hides the disappearance of 91 reports and the appearance of 90 others.

This changes my reading of the comparison. I would put the most weight on repeated reports involving close relatives and on the return of particular work partners. There is much less here to support the survival of a broad political coalition intact.

## Which pairs persisted?

I used the [original study's questions](https://doi.org/10.1017/ehs.2021.26) and the [public network matrices](https://github.com/danielRedhead/coalition-conflict-status/tree/72657c1ba1aea412c71ad3035258bc3db453bead/1-inputs/networks). Work includes sharing food or helping with hunting, fishing or cultivation. Support means someone the respondent says comes to his aid in disputes. A return means the same person naming the same helper again. Whether help actually stopped and resumed is unknown.

| Report in 2009 | Starting nominations | Also in 2014 and 2017 | Absent in 2014, back in 2017 | Missing in 2017 |
|---|---:|---:|---:|---:|
| Support outside close kin | 120 | 14 | 15 | 91 |
| Support among close kin | 92 | 43 | 9 | 40 |
| Work outside close kin | 250 | 8 | 35 | 207 |
| Work among close kin | 163 | 65 | 32 | 66 |

I retained people on all three network rosters. Close kin includes brothers, fathers and sons and the corresponding in-laws, taking a flag in either direction at any visit. Of 288 ordered pairs flagged, 284 qualified throughout. Restricting the kin group to those 284 gives 42 of 91 support nominations and 65 of 161 work nominations reported at all three visits. More distant kin can appear in the outside group.

Empty lists may include missed interviews. Restricting nominators to those naming at least one person on that type of list at every visit gives 14 of 102 persistent support reports outside close kin versus 43 of 87 among kin. For work it gives 8 of 200 versus 65 of 138. These contrasts also reflect residence, availability, family obligations and ease of recall. The panel omits people who left the roster, a serious limitation for any account of dispersal.

## How much could popular helpers explain?

A widely trusted person may appear on many lists in every survey. Even without any particular loyalty between two people, a few such helpers could generate repeated pairings. In 2017 the 14 persistent support reports outside close kin named just seven distinct helpers.

I kept the first two surveys fixed. In the last survey I kept every nomination among close kin, each man's number of nominations and each helper's total mentions. I then repeatedly picked two outside-kin nominations and exchanged the helpers, rejecting repeats, self nominations and close kin matches. I ran this separately for work and support.

| Outside close kin | Observed | Median in each of three shuffled runs |
|---|---:|---:|
| Support at all three visits | 14 | 9, 9, 9 |
| Support back after a gap | 15 | 15, 15, 15 |
| Work at all three visits | 8 | 2, 2, 2 |
| Work back after a gap | 35 | 21, 20, 21 |

The most interesting difference is between the two kinds of return. A work list that shrank sharply around the 2014 flood still contained information in its earlier pairings that reappeared years later. Particular skills, proximity, access to the same fields or obligations could all have helped. The number of returning support pairs is ordinary under the shuffle. A smaller group of supporters named every time does stand out. The [earlier analysis](FRIENDS.md) asks a different question about changing roles from worker to supporter.

## Could relatives have taken over?

For each of the 91 missing support reports, I allowed a close relative of the earlier helper to be named in his place. This covered 47. Allowing a close relative of the original respondent to name the original helper covered 51. Allowing changes on either or both sides covered **81 of 91, or 89.0%**. Each substitution uses a single recorded kin link in 2017. This rule allows a nomination within a family to connect two earlier partners through overlapping relatives.

That impressive coverage is easy to generate. The three shuffled runs gave median coverage of 89.36%, 89.36% and 89.25% among the pairs missing in each draw. Requiring the replacement nomination itself to be outside close kin still covers 75 of the original 91 in the observed data. For work the broad rule covers 169 of 207 missing pairs (81.6%), below the three shuffled medians near 86%. A family connection is weak evidence that someone inherited a particular obligation.

## A history worth carrying back to the Cape

I would picture families who could renew some old working partnerships while negotiating afresh over who would defend a claim. A skilled visitor might regain a berth after years away yet have to ask a different person to speak for him. Another person might keep the same brother's backing through several complete changes of crew. Those histories give very different meanings to [a reputation earned in youth](SKIPPERS.md). They also allow intense cooperation and political uncertainty to coexist at one landing.

An inland village provides a real alternative to an exclusively coastal account. For the Cape around 100,000 years ago, I would ask what made it possible to find a particular partner again as people moved. A predictable meeting season at a river mouth could matter as much as the productivity of the shore. Large prey gathering at an inland water source could do similar work. Neither the modern comparison nor repeated occupation proves who met again, who fought or how often anyone was struck.

## Reproduce and inspect

Run `sh replay_reties.sh` here with Python 3.12, curl and Lean via elan. The [runner](replay_reties.sh) uses the [pinned reader](friends.py), downloads nine matrices temporarily or accepts their directory in `FRIENDS_DATA`, and compares [output](reties.txt) before running [tests](test_reties.py) and [Lean](Reties.lean). The authors' [data terms](https://github.com/danielRedhead/coalition-conflict-status/blob/72657c1ba1aea412c71ad3035258bc3db453bead/LICENSE.md) apply. Only aggregates are included.

The [simulation](reties.py) uses seeds 704–706 and starts each run from the observed network. For M exchangeable nominations it discards 50M proposals then records 200 networks spaced 3M proposals apart. Invalid proposals count as steps. The output shows sorted positions 20 and 180 and the median for each run. These are descriptive simulations. Draws are dependent, uniform mixing is unproved and geography, mutuality and work groups can change. Keeping nominations among kin fixed means the shuffle cannot test why those ties persisted. The tests compare the family calculation to explicit enumeration and check swap behaviour. Lean verifies the turnover arithmetic, two-list overlap bounds and the additive identity behind exchanging helpers.
