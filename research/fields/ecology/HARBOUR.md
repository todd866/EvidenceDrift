# The harbour recovered. Who came back?

[Which families shared the channel?](CHANNELS.md)

> **Working reconstruction · open for review.** AI-assisted comparison of public aggregates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Heimaey%20harbour). No individual records were used.

The night before the 1973 eruption on Heimaey, bad weather kept the fishing fleet in harbour. That put the boats in the right place for the evacuation. In the following months boats registered in the Westman Islands worked from other Icelandic ports. Back home, lava threatened the harbour entrance. People sprayed water on the flow. The harbour survived.

**The following year the port handled slightly more fish than in an average year before the eruption. That same year the islands recorded more departures than in any other year in the 1971–80 series.** Both observations can be true even if many of the people who left wanted to return.

## Three histories of one shore

I joined the [Statistics Iceland anniversary release](https://www.hagstofa.is/utgafur/frettasafn/ymislegt/half-old-fra-upphafi-eldgossins-i-vestmannaeyjum/) series for [local landings](https://datawrapper.dwcdn.net/roQaO/1/), [residents](https://datawrapper.dwcdn.net/hsUFx/1/) and [registered moves](https://datawrapper.dwcdn.net/NBA8q/1/). The fishing index uses the 1968–72 average as 100.

| Year | Local landings index | Year-end population | Departures | Arrivals |
|---|---:|---:|---:|---:|
| 1972 | 118.3 | 5,303 | 185 | 155 |
| 1973 | 28.2 | 4,906 | 563 | 74 |
| 1974 | 102.9 | 4,396 | 919 | 342 |
| 1975 | 103.5 | 4,421 | 419 | 408 |
| 1976 | 86.8 | 4,568 | 268 | 251 |

The port recovered quickly by one reasonable standard. Against 1972 alone, 1974 landings were still down 13%. The fleet could continue fishing elsewhere while processing facilities at home stood idle. Landings measure fish brought to one place. They cannot tell us how much the displaced crews caught, who employed them or how much the local factories processed.

Registered departures can lag physical departures. The enormous evacuation scarcely appears in the 1973 migration count. The 1974 peak could partly reflect people updating addresses. And in 1975, 827 moves in both directions together left a migration balance of −11. Population grew by 25. That leaves 36 people to account for through natural change, timing or other adjustments. Any number from zero to 408 of those arrivals could be returning residents on the arithmetic alone.

## How many of the original residents lived elsewhere?

[Nakamura, Sigurdsson and Steinsson (2022)](https://doi.org/10.1093/restud/rdab062) linked inhabitants across two registers. Their [published paper](https://eml.berkeley.edu/~jsteinsson/papers/giftofmoving.pdf) gives the evacuation and harbour history in section 2 and the register dates in section 3. Table 4 compares people whose homes survived with people whose homes were destroyed.

Of the 4,807 people in that analysis, **at least 1,317 were classified as living away in 1975**, under the table assumptions below. Meanwhile the year-end population fell by only 882 from 1972 to 1975. If the two snapshots covered the same dates and populations, at least 435 additions to the original population would be needed, even allowing everyone outside the study to stay. Births count as additions. This calculation cannot identify newcomers from other towns.

The study used 1 December, whereas the official series describes year-end totals. The study also covers fewer people than the initial official count. The 435 is a conditional calculation. Every 100 people by which the relevant net loss exceeds 882 reduces the guaranteed minimum by 100. The separate lower bound of 1,317 needs no official population totals.

The history also looks different across generations. Among people under 25 at eruption, those living away subsequently earned about $1,905 less per year in the adjusted comparison. Using home destruction to isolate moves induced by the shock gave an estimate of $27,489 more (standard error $13,135, 2014 US dollars). For those 25 or older the corresponding estimate was −$3,930 (standard error $5,377). See Tables 5 and 7. The latter is too imprecise to establish a loss.

A productive fishing town could be an excellent place to use skills acquired over decades while offering a narrow choice to a child deciding what to learn. The estimates are consistent with that possibility. The causal interpretation depends on comparable neighbourhoods, no one being induced to stay by destruction, and destruction affecting earnings only through relocation. Compensation, disruption and lost local contacts complicate that last assumption. The authors examine balance and potential wealth effects. The estimates concern people whose move depended on the shock. They cannot value the life a household gave up.

## What might an excavator get backwards?

Imagine a productive shore around 100,000 years ago where a channel silts up. A group moves its boats, tools and apprentices to a neighbouring inlet. Fish bones accumulate there. Later the channel opens. Other families take over the old landing and process the same species with techniques they learnt from the displaced crews.

A dense new deposit at the second inlet might mark the arrival of experienced crews. A return to the same catch at the first inlet might conceal a change of families. Reverse the story and local apprentices could have developed the techniques independently while the original families returned. Catch alone gives little leverage between them. The Icelandic case supplies evidence for the separation of place, work and people. Modern ports, compensation and schools make its rates a poor guide to ancient movement.

For [the family choosing where to land](WORLDS.md), the decisive resource may have been permission to work somewhere else while their home was unusable. I would look across neighbouring sites for a sequence in which an unusual set of boat repair or toolmaking habits appears elsewhere during a local interruption, then compare that sequence with evidence of childhood residence and ancestry where available. Tools can travel through exchange. Relatives can maintain different traditions. The most informative histories may be the ones in which those traces separate.

## Check the bound

Use the unadjusted columns 1, 3 and 5 of Table 4. For each age group split its total (2,609 or 2,198) in every possible way between surviving and destroyed homes, requiring both groups to be present. Keep integer outside counts giving the printed surviving-home mean and the difference in outside rates within half a unit in the last decimal place. The pairs are (0.284, 0.114) and (0.250, 0.194). Require the pooled pair (0.269, 0.151) too. This assumes ordinary unweighted differences on the same people and allows both endpoints for rounding. It uses no assumed percentage of residents based on the percentage of houses destroyed.

[Enumeration](harbour.py) gives 185,406 compatible tables with 1,317–1,995 outside. These are arithmetic limits using those columns alone. Other information could narrow them. They carry no probability weights. The pooled rate alone gives a weaker floor of 1,291 because even the lower-rate group is at least 26.85% outside.

Run `sh replay_harbour.sh` here with curl, Python 3.10+ and Lean via elan. The [replay](replay_harbour.sh) checks hashes of the three public chart datasets, compares [results](harbour.txt), checks a [small independent enumeration](test_harbour.py) and runs [Lean](Harbour.lean). Lean verifies the weaker pooled floor, conditional accounting and the range of possible returns given the 1975 flows. The stronger floor relies on Python and manual transcription of Table 4.
