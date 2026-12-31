# Who went without while the store filled?

> **Working reconstruction · open for review.** AI-assisted simulation using published harvest estimates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Opening%20reserves). The historical observations and the simulated policies come from different periods.

Imagine finding two storehouses at the beginning of a hard season. One is full and the other empty. The first community might have enjoyed a bumper harvest. It might also have kept food while its neighbours faced shortages. The second might already have met those neighbours' claims.

**In a simulation using five years of Baffin harvest estimates, waiting to share until the last two years improved the result during those years. Sharing throughout worked better over the full five.** A snapshot of the reserves would have favoured the arrangement that left more of the earlier shortfalls uncovered.

## A reason to carry food across the boundary

[An account from the Fifth Thule Expedition](https://en.wikisource.org/wiki/Material_Culture_of_the_Iglulik_Eskimos/Chapter_4#Caribou_Hunting) describes Iglulik families caching caribou in the warmer months and drawing on those stores in winter. Therkel Mathiassen also describes loss to animals and the importance of hides. He reports younger men often heading inland while older men stayed near a productive coast or fishing lake. The account describes guns, sledges and dogs. It cannot supply storage times or rules of distribution for an earlier African shore.

It gives a reason to revisit [the previous comparison](PARTNERS.md). I started the last two years with empty stores there. How much would change if food saved in the first three years remained available?

## What the simulation measures

I used the [Nunavut Wildlife Harvest Study](https://storage.googleapis.com/public.assets.arcticeider.com/education/edu_uploads/nunavut-wildlife-harvest-survey.pdf#page=33) for eleven Baffin reporting areas from June 1996 to May 2001. I held each area's target for each calendar month at its average estimated harvest for that month in the first three years. Targets are retrospective benchmarks. They measure neither dietary needs nor what anyone expected in advance.

For each species, I tally every amount below the target in each area in the final two years. The table shows how much of that gap each policy filled, counting immediate transfers and withdrawals. Each model starts empty in June 1996. Stock lasts six further months, with older food used first. Pooling lets food move freely anywhere in the group. When areas first combine stores, each unit keeps its original age.

| Policy | Caribou gap filled in final two years | Ringed seal gap filled in final two years |
|---|---:|---:|
| Remain local | 24.5% | 16.1% |
| Share starting June 1999 | 40.7% | 30.7% |
| Share throughout | 36.6% | 29.0% |
| For comparison, share with stores reset in June 1999 | 27.3% | 29.0% |

Pooling throughout left the equivalent of about 516 caribou above the benchmark in usable stores entering June 1999. No ringed seal stock remained usable then. Keeping stores local until June 1999 left about 906 caribou and 219 seals. These are simulated balances in units of estimated animals. Hunting success, usable meat, storage capacity and access to a cache are different things.

## The earlier cost

Across the first three years the targets sum to the harvest by construction. From an empty start, every unit left over or lost to expiry must therefore have a matching unit of unmet target somewhere earlier. That is a consequence of this benchmark. A real community could accumulate a reserve without anyone going hungry.

| Policy | Caribou gap over all five years | Ringed seal gap over all five years |
|---|---:|---:|
| Remain local | 5,943 | 14,263 |
| Share starting June 1999 | 5,087 | 12,426 |
| Share throughout | 4,063 | 10,389 |

Here the entries are sums of unfilled amounts, rounded to the nearest animal equivalent. Lower is better. Delaying sharing improved the final two years by about 216 caribou equivalents, but cost about 1,240 in the first three. For seals the later gain was about 219 against an earlier cost of 2,256. A community that valued avoiding a particularly bad winter more than reducing total shortfalls might still choose to wait. The survey cannot settle whose claims took priority.

## What changes under different assumptions?

- With twelve months of storage instead of six, continuous sharing covers 37.1% of the later caribou gap and 29.0% of the seal gap. Delayed sharing covers 46.5% and 36.7%.
- Spreading the same annual target evenly across months makes predictable seasonal peaks available for storage. With six months of storage, continuous sharing then covers 57.6% and 39.4% of the later gaps. The denominators change too. Continuous sharing still leaves the smallest total gap of the three policies over all five years.
- The [monthly data](HARVEST.md) are survey estimates subject to nonresponse and recall. The figures do not measure actual stocks or transfers. People could change their hunting, draw on other foods or use stores from before the survey. The simulation changes allocation alone.

## A camp is a sample of a social world

For the coastal reconstruction, a cache can link a summer hunting party, the family that marked its location, and the people entitled to draw from it months later. A political question follows. Who may open a store when the people who filled it are elsewhere?

The age split in the Iglulik account also suggests a rival explanation for differences between inland and coastal remains. Different generations of the same families could spend different parts of the year in each place. If that affected who died or was buried there, the samples might differ even with shared ancestry. [Brow development](../face/GROWTH.md) and [recruitment into demanding roles](../face/GRIP.md) make age and work histories worth reconstructing before assigning different anatomies to separate populations. The account does not establish a skeletal difference or the locations of burials.

## Reproduction

Run `sh research/fields/ecology/replay_reserves.sh` with curl, sha256sum, uv and Lean 4.36.0. [Replay](replay_reserves.sh) verifies the report hash. [Simulation](reserves.py) and [output](reserves.txt) use thirty-sixths of an animal to keep both benchmarks exact. [Tests](test_reserves.py) check expiry at the boundary, conservation and agreement with the earlier storage calculation. [Lean](Reserves.lean) checks the conditional balance identities and the reversal in policy rankings.
