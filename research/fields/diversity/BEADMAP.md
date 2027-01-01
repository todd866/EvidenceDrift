# How far did a funeral custom travel?

> **Working reanalysis · open for review.** AI-assisted check of Gravettian ornament inventories. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Gravettian%20ornaments), especially on tooth coding and which graves belong together.

[How did Atlantic shells reach Cro-Magnon?](BEADSHORE.md)

Red deer canines appear at all eight sampled Italian burial sites and two of nine elsewhere. Four of those eight sites belong to [one cave complex at Balzi Rossi](https://museiliguria.cultura.gov.it/museo-preistorico-dei-balzi-rossi-e-zona-archeologica). Leave that entire complex out and the pattern still reaches from Arene Candide in Liguria to Ostuni, Paglicci and Veneri Parabita in Apulia.

A repeated choice of what to put on a body could travel through visiting, marriage, apprenticeships or gifts. Families could also have made similar choices independently where people hunted similar animals. The regional recurrence is clearer than the route. It gives us a reason to consider durable conventions across communities in later Ice Age Europe. It cannot locate a much earlier dispersal hub in southwest Asia, establish travel by sea or identify who exercised authority.

## One grave, two scales of wealth

At Krems-Wachtberg, [genetically identical twins](https://doi.org/10.1038/s42003-020-01372-8) shared a grave. One had 53 ivory beads at the pelvis. The other had three shells and a fox incisor beneath the jaw. Counting separate objects gives 53 versus four. Counting ornament types gives one versus two. Counting possible strings might give one each. Neither the work invested nor the social standing of their families follows from these rankings.

Across [Baker et al.](https://doi.org/10.1038/s41562-023-01803-6) Supplementary Tables 2, 4 and 5, 25 of 28 pairs of burial entries at the same site share at least one type. **All three exceptions come from Krems**, including the twins. Between sites 166 of 468 pairs share a type. Mean similarity, the fraction of types in the union that appear in both entries, is 0.526 within sites and 0.123 between. Keeping only pairs whose printed age ranges intersect gives 0.526 and 0.164 across 28 and 239 pairs respectively. Broad ranges can overlap across distinct generations. Pairs reuse the same entries.

## How much depends on one place or material?

| Treatment of sites | Italian pairs | Mean similarity within Italy | Italian to other pairs | Mean across boundary |
|---|---:|---:|---:|---:|
| Published site table | 28 | .367 | 72 | .041 |
| Pool four Balzi Rossi caves as one | 10 | .257 | 45 | .037 |
| Exclude all four caves | 6 | .234 | 36 | .041 |
| Also restrict to sites retaining other types below | 3 | .242 | 24 | .036 |
| Same sites after removing fox and red deer canine columns and T. ner/pel | 3 | .103 | 24 | .004 |

We use modern Italy as an exploratory geographic grouping. The four caves are Fanciulli, Barma Grande, Baousso da Torre and Grotta del Caviglione. For regrouping we take the union of burial entries. This adds Cysp at Barma Grande relative to the published combined table. We retain both versions in the report. Removing the three categories empties Veneri Parabita and Kostenki 15 after excluding the complex. Two of the three remaining Italian pairs still share something. The comparison has little power to separate shared practice from material availability, preservation or research effort.

## Did communities keep fox and deer teeth separate?

No burial entry combines the two canine columns. Four of 97 occupation inventories contain both PfVuCa and PfCEC. Occupation deposits may accumulate across many people and episodes. The comparison cannot show that one person wore both or that funerals prohibited the combination.

If we hold the fox assignments fixed and distribute D deer presences uniformly among N rows, the chance of avoiding all F fox rows is choose(N−F,D) / choose(N,D). At 32 burial entries (7 fox, 18 deer) this gives 0.0010. At 17 sites (3 fox, 10 deer) it gives 0.0515. The Krems narrative and the primary report specify an incisor where the matrix uses the fox canine column. Giving it a separate type changes six burial distances and leaves two fox canine sites, raising the site benchmark to 0.1544. Grouping by species may be deliberate. These are sensitivity calculations for a pair chosen after inspection. Uniform allocation ignores geography, chronology and inventory size.

## Reproduce

Run `sh replay_beadmap.sh` here with curl, uv and elan. The [script](replay_beadmap.sh) downloads three public supplements. [Python](beadmap.py) checks their hashes and reproduces all 496 burial, 136 pooled and 4,656 occupation distances as one minus similarity within 0.000001. See [output](beadmap.txt), [tests](test_beadmap.py) and [Lean](BeadMap.lean) for the arithmetic showing how repeated copies can reverse any positive type ranking. This checks the distance inputs to the published analysis. It does not rerun the nine-group classification. See also [mortuary practice and ancestry](MORTUARY.md) and [Ostuni chronology](OSTUNI.md).
