# Did people pass up stone close to home?

> **Working reconstruction · open for review.** AI-assisted follow-up to [How far did inland connections reach?](ROUTES.md). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Kalahari%20source%20coverage). The earlier study's variable list restores much of the agreement. Exact distances remain unresolved.

A family at the Tsodilo Hills might have visited a quarry far away because the nearer ground was inaccessible, claimed by another group or submerged. They could also have used both sources, leaving waste that is much easier to recognise from one of them.

**I would keep long-distance movement in the reconstruction and give deliberate avoidance of nearby stone less weight.** When I set aside known geological samples one location at a time, this model recognised only one of eleven Okavango rocks and none of eight Xaudum rocks at the stated cutoff. A map made from the accepted matches can leave a region almost blank even when we know its stone is present.

## What changed since the first analysis?

My first independent fit started with all 60 chemical measurements described in the [2016 study](https://doi.org/10.1016/j.jhevol.2016.05.004). I missed a useful detail in the [2013 methods and Table 5](https://doi.org/10.1016/j.jhevol.2013.01.010). The earlier analysis applied a tolerance threshold of 0.001 and lists 41 variables that passed. This screening can remove measurements whose information other measurements already capture.

I used those 41 names to refit a linear discriminant model to the 86 reference rocks. The [code](centroids.py) estimates new coefficients. Below-limit readings are zero in the main calculation. I kept the [other preprocessing assumptions](ROUTES.md) and the squared distance cutoff of 11.34. This is a retrospective check using the same reference collection. I cannot verify that the later analysis retained exactly this list.

| Comparison with the 2016 supplement | Result among 68 flakes |
|---|---:|
| Same nearest region before applying a cutoff | 64 |
| Accepted as Boteti or Ngami in both | 17 |
| Accepted in the supplement alone | 1 |
| Accepted in the refit alone | 2 |
| Unassigned in both | 48 |

Three of the 17 shared matches change from Ngami to Boteti. So the two analyses agree on the named region or shared rejection in 62 of 68 cases. **Only 14 of the 20 flakes accepted by either have the same accepted regional label.** The median absolute difference in nearest squared distance is 3.107. The earlier nearby candidate CC-24 still misses the cutoff, at 68.76 in the refit and 98.691 in the supplement. No new assignment follows from that discrepancy.

## How much of the map comes from where geologists sampled?

I took out each of 25 location codes in turn, refit on the rest, then classified the withheld rocks. All four regions remained represented. The columns count individual rocks. The 41 names stay fixed throughout, so the omitted locations may have influenced the earlier variable selection. Multiple rocks from one location can behave alike.

| Known region | Correct and accepted | Wrong and accepted | Unassigned |
|---|---:|---:|---:|
| Boteti | 14 | 1 | 5 |
| Ngami | 18 | 6 | 23 |
| Okavango | 1 | 0 | 10 |
| Xaudum | 0 | 2 | 6 |

The two accepted Xaudum rocks went to Okavango. **None of the 19 rocks from the two nearer regions was assigned to Boteti or Ngami** in this check. That matters for the rival interpretation too. Poor recognition of nearby stone could conceal its use. This experiment supplies little direct evidence that nearby stone created spurious distant matches. An unsampled source could still behave differently.

I also reclassified all the archaeological flakes after each omission. Corner Cave retained between one and fourteen southern matches per run. Removing four rocks from BOT11/40 left just one. No particular Corner Cave flake kept a southern match in every run. Rhino Cave ranged from zero to ten and ≠Gi from zero to four. These are perturbations of a small reference collection. They do not give probabilities of ancient travel. Changing below-limit readings to half the limit instead also reduced agreement to 12 of the 18 published southern matches.

## What could the stone have connected?

For Tsodilo, the [accepted manuscript](https://research.brighton.ac.uk/p/en/research-outputs/going-the-distance-mapping-mobility-in-the-kalahari-desert-during) places possible Xaudum and Shakawe sources around 50–60 km away, and southern sources around 220–295 km away. Finding southern material would give inland households a way of maintaining distant connections. Seasonal movement, exchange through several hosts and transport of a few valuable blanks remain plausible. Inferring a boundary that kept people away from nearer stone requires another step, and it is this step that looks weakest here.

The same problem applies to a drowned coast. A missing quarry, a poorly sampled river and a lost landing can each make the route that survives look unusually important. For [coastal cobbles](COBBLES.md) as for inland rock, I would ask how well each alternative could be recognised before using its absence to infer control of territory. Neither record settles who could obtain food or refuge along the route.

## Reproduce

Run `sh replay_centroids.sh` here with curl, sha256sum, uv and Lean 4.36.0 via elan. The [replay](replay_centroids.sh) fetches three publisher supplements with pinned hashes. The [shared reader and distance calculation](routes.py) and [41-variable refit](centroids.py) generate the [output](centroids.txt). [Tests](test_centroids.py) compare two linear algebra implementations for both preprocessing choices and every omission. [Lean](Centroids.lean) checks only the overlap arithmetic. A direct rerun of the original software with its variable list, input file and settings would help resolve the remaining differences.
