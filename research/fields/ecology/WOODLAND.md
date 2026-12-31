# What would the hunters leave if the wood disappeared?

[Where could children keep learning through a drought?](REFUGE.md)

> **Working reconstruction · open for review.** AI-assisted reanalysis of an inland lakeshore and a hypothetical recovery experiment. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Schoningen%20wood)

A hunter brings a broken shaft back to the lake. Someone splits off a usable strip and works one end smooth. By evening the same piece of wood has served two purposes. A later excavation could recover a hunting implement, a small tool, both stages of the repair, or nothing. The people who knew how to do the second job might disappear from the story first.

**At Schöningen in Germany, the evidence for repeated hunting would remain strong even if the wood vanished. The evidence for what people did with broken equipment would suffer much more.** There is also a warning here for the history of submerged coasts. An inland shore could sustain elaborate work involving several materials and repeated coordination long before the period around 100,000 years ago.

## Read the site twice

First consider only the durable finds at Schöningen 13 II-4. [The large mammals](https://www.sciencedirect.com/science/article/pii/S0047248424000988) point to repeated hunting of horses in different seasons. The authors infer cooperation from the prey groups and pattern of kills. [The bone-tool study](https://www.sciencedirect.com/science/article/abs/pii/S0047248415002377) also documents flint maintenance. Stone and bone already support skilled, organised activity. Seasonal coverage can accumulate across visits.

Now add the [wood study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11009636/). Selected timber came from beyond the immediate lakeshore. Working traces and debris suggest that broken equipment supplied material for smaller tools. The authors identify a shaft fragment worked into a rounded implement and a reworked spear point. Proposed tasks include hide or plant processing. Other uses remain possible. A definite working trace establishes human modification more readily than it identifies the task or the worker.

At a **different horizon**, 13 II-3, [tiny flint flakes](https://doi.org/10.1038/s41598-022-24769-3) retain evidence of woodworking. That gives a reason to look for indirect traces even when organic objects vanish. It cannot put those flakes into the spear assemblage.

The wood study used an age around 300,000 years. A [revised chronology](https://pmc.ncbi.nlm.nih.gov/articles/PMC12063642/) argues for about 200,000 years using evidence including snail remains from the deposit. Either places this inland comparison well before the Klasies occupations. It supplies no direct lineage of transmission to southern Africa.

## Can we keep every tool type and still misread the camp?

I extracted 49 records from [supplementary Tables S6, S7, S17 and S18](https://pmc-oa-opendata.s3.amazonaws.com/PMC11009636.1/pnas.2320484121.sapp.pdf#page=57). These are four named forms in the sample through 2008. I omitted the separately reported 2016 stick, detached point and shaft rows, and debris. Counting records here avoids adding estimated minimum numbers reconstructed from fragments. These counts cannot measure hours of work, individual workers or independent pieces of original timber.

| Records retained | Spears | Double-pointed sticks | Pointed split tools | Rounded split tools |
|---|---:|---:|---:|---:|
| All four forms | 8 | 6 | 24 | 11 |
| Definite working traces only | 8 | 6 | 11 | 8 |
| Recorded length at least 40 cm | 8 | 6 | 0 | 3 |
| Maximum width or diameter at least 2 cm | 8 | 4 | 2 | 9 |

The last two rows illustrate what size filters do. Neither is an archaeological recovery rule. The first two forms are called hunting forms below, following the study. A stick’s shape alone cannot settle its use. Even the strict working-trace subset contains more split tools than hunting forms, 19 against 14.

Suppose twelve records remain recognisable. Give each possible set of twelve a weight equal to the product of its members' weights, then normalise across sets. This corresponds to independent recognition with the specified relative odds, conditional on exactly twelve recognitions. I sum those weights exactly. The inputs are surviving dimensions, which already reflect breakage and recovery.

| Recognition odds proportional to | Expected hunting forms in 12 | Chance of a hunting majority | Chance of all four forms **and** a hunting majority |
|---|---:|---:|---:|
| Constant | 3.43 | 1.39% | 1.19% |
| Maximum width or diameter | 4.36 | 6.41% | 5.95% |
| Length | 7.03 | 65.84% | 57.59% |
| Inverse length | 0.93 | Below 0.001% | Below 0.001% |

Long pieces might catch an excavator's attention. They might also break more readily, leaving fragments that are difficult to identify. These alternatives show how much depends on the direction of selection. The data supply no probability for any of the four rules. Shared burial conditions, reuse and clustered losses could invalidate independent recognition. Even starting with only definite traces, the joint outcome moves from 14.1% with equal odds to 73.4% with length weighting. The [full results](woodland.txt) include samples of six and eighteen.

## Which history does that favour?

I would give considerable weight to inland lakes and [spring systems](SPRINGS.md) as places where people repeatedly met, maintained equipment and passed on skill. Schöningen shows why assigning inland groups a narrow role as big-game hunters can be misleading. At [Klasies](QUADRATES.md) and [Contrebandiers](HIDES.md) we have different partial views of how people combined subsistence and other work.

A strong coastal hypothesis still has a distinctive question to answer. Could the distribution of productive landing places and the ability to travel between them have kept skills and alliances alive through local failures more reliably than inland networks did? Simply finding sophisticated work on a coast cannot distinguish those histories. Missing boats and missing inland equipment both matter. Neither absence supplies a headcount, a political system or a reason to infer less fighting.

## Replay

Run `sh replay_woodland.sh` here with curl, uv and Lean 4.36.0 via elan. The [runner](replay_woodland.sh) fetches the published PDF. The [analysis](woodland.py) checks its SHA-256, extracts dimensions and mark grades, and sums over sample size, forms and hunting count. The [tests](test_woodland.py) include brute-force subsets and independent combinations. [Lean](Woodland.lean) checks the equal-odds combinatorial count and a conditional lower bound from the two marginal weights. It does not validate any model of decay.
