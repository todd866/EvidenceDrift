# Could you inherit a place to go?

[Who could put twenty boats to sea?](CREWS.md)

> **Working reconstruction · open for review.** AI-assisted reanalysis of published aggregates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Hosts%20and%20inheritance)

Imagine a family leaving a crowded landing after a quarrel. Someone across the bay knows their mother and will make space for them. The children grow up learning routes from two sets of adults. A generation later the landing still draws a skilled crew, even though different families now organise the trip.

That history depends on two things coming apart. **A relationship can survive a generation even when a family's place in the local hierarchy changes.** And a relative willing to receive you needs some way to keep everyone fed. This is where the [Cape food comparison](TIDES.md) left off.

## What a visitor brought

Among the Ju/’hoansi, exchanging gifts through hxaro could sustain mutual assistance and access to other camps. [Wiessner's account, pp. 2–3](https://wiki.santafe.edu/images/images/d/df/Wiessner.pdf#page=2) reports that 93% of recorded extended visits in two census periods went to partners. That measures destinations among visits. We lack a count of people who wanted to leave and could not. The same account puts inherited ties at roughly 45% of partnerships in a sample of 59 people. Several siblings could carry on the same connection.

[The later field comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC9564820/) describes families dispersing when resources failed. Guests could hunt and gather around the host camp. With longer settlement, nearby food became depleted and guests had less to contribute. Hosts were more reluctant to support long stays with purchased food. Travel and changes of residence continued, including moves between spouses' villages and separation of kin after disputes.

That changes my reading of a productive coast. Concentration could **reduce** the freedom to move if newcomers exhausted nearby ground. A guest bringing a boat, local knowledge or extra hands for a short tide might instead expand the host's catch. The balance could change within a season. A count of acquaintances misses the difference.

The comparison spans /Kae/kae in Botswana and Nyae Nyae in Namibia, with major changes in land access, state support and livelihoods. It cannot isolate the effect of cash or settlement. The [earlier account](https://pmc.ncbi.nlm.nih.gov/articles/PMC4191796/) reports 3.3 months annually with partners over 1964–74, the later one 4.4 in its discussion of 1974. I keep those summaries separate. Neither supplies a rate of refuge after conflict.

## How much standing passed to children?

The [first Table 2, p. 8](https://wiki.santafe.edu/images/images/d/df/Wiessner.pdf#page=8) compares exchange networks relative to age peers. Seven of 16 children of widely connected parents matched them. Nine fell below. Three of four children of parents with narrow networks moved up. The key missing detail is **how far**. A child moving down from the top might land in the middle or at the bottom.

I interpreted similar as the same age-relative category. Let *a* of the nine downward moves go all the way to narrow and *b* of the three upward moves go all the way to wide. That leaves 40 possible tables.

| Parent group | Child narrow | Child average | Child wide |
|---|---:|---:|---:|
| Narrow | 1 | 3 − b | b |
| Average | 1 | 6 | 1 |
| Wide | a | 9 − a | 7 |

Compare all 224 pairs of observations from different parent groups. Score +1 if the child of the better-connected parent also has more connections by category, −1 for a reversal and zero for a tie. These comparisons reuse observations and carry no independent sample size of 224.

| Moves across both boundaries | Possible total scores, min to max |
|---:|---:|
| 0 | 93 to 93 |
| 5 | 8 to 38 |
| 6 | 0 to 27 |
| 7 | −8 to 16 |
| 9 | −24 to −6 |
| 12 | −48 to −48 |

A reversal takes **at least seven** extreme moves among the 28 observations. With four going all the way down and three all the way up, 73 comparisons preserve order and 81 reverse it. If moves tend to be short, the evidence favours persistence. The table gives no probability for any completion. The score concerns relative network size. It does not measure authority, generosity or inherited physiology.

## A check against partner counts and a maritime economy

[Smith and colleagues, Table 5 and Fig. 1](https://faculty.washington.edu/easmith/Smith_etal_2010-CA_HG.pdf#page=10) estimate how strongly parental quantities predict offspring quantities on a logarithmic scale. Approximate 95% intervals below use the reported coefficient plus or minus 1.96 standard errors.

| Measure | Pairs | Estimate | Approximate interval |
|---|---:|---:|---:|
| Ju/’hoansi exchange partners | 26 | 0.208 | −0.015 to 0.431 |
| Lamalera food-sharing partners | 119 | 0.251 | 0.149 to 0.353 |
| Lamalera boat shares | 121 | 0.122 | −0.060 to 0.304 |

The first estimate lends some weight to modest persistence. The 26 pairs cannot be equated to the 28 observations above or treated as an independent replication. At Lamalera the point estimate for sharing exceeds that for boat shares. Comparing their uncertainty properly would require the covariance. Kin, residence and participation in another lineage's crew could all influence access.

## What I would carry back to the Cape

I would give serious weight to a coast where families passed on introductions and return routes while crews repeatedly changed leadership. A durable monopoly would additionally require that rivals could be excluded from useful alternatives. A history of complete independence has to explain how people maintained access across long absences. In either case, [repeated teaching](CAMPS.md) could outlast any particular leader.

For the history of fighting, imagine who could take children and leave, who would lose a berth by doing so, and who could expect relatives at both landings to intervene. Even the direction of the effect on violence is open. An alternative residence can defuse a quarrel or supply allies for its next round. No facial measurement resolves that choice. These recent societies illustrate possibilities for a coast around 100,000 years ago. They do not establish which institutions existed there.

## Reproduce

Run `sh replay_hosts.sh` here with Python 3 and Lean 4.36.0 via elan. The [enumeration](hosts.py) and [output](hosts.txt) cover every number of extreme moves. [Tests](test_hosts.py) reconstruct the published directions and compare direct pair counts with the formula 93 − 11a − 23b + ab for every completion. [Lean](Hosts.lean) checks the extrema and reversal threshold given that formula. The category interpretation and the historical account are assumptions outside the proof.
