# When the catch is also a message

> **Working analysis · open for review.** AI-assisted analysis of aggregate survey percentages and published experiments. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Fish%20and%20attention). No household records are distributed.

A crew lands salmon. One family learns the run has started. Another learns that an obligation has been honoured. A third, passed over for the first time, has to decide whether to lend its boat again. All three can learn from the same distribution, even if nobody intended to announce anything.

The economic question starts with the receiver. **Which decisions become better if you pay attention to who moved a resource, when and under what constraints?** A transfer changes what you have immediately. Its value as information depends on what you can do differently next. Even an attempted seizure that fails can reveal an unsafe partner.

## How many households obtained fish they never tried to catch that year?

In [Selawik in 2014, Table 5-8](https://www.adfg.alaska.gov/download/Technical%20Papers/TP433.pdf#page=234), 41.0% of households received salmon and 9.3% tried to catch salmon. Even if every household that tried also received some, at least 31.6% received salmon without trying, allowing for rounding. A household could have fished for other species, worked on processing or contributed equipment.

Across 22 community-years in northwest Alaska, I separated salmon and nonsalmon fish. Each entry below gives the possible mean percentage of all surveyed households, weighting community-years equally. Obtaining a category means harvesting or receiving it. Receiving can include exchange. A household can receive both categories without harvesting either.

| Household experience during the survey period | Allow other reported use | All use requires harvest or receipt |
|---|---:|---:|
| Harvested both categories | 47.19–47.46 | 47.19–47.46 |
| Obtained both | 55.90–78.68 | 78.41–78.68 |
| Obtained both while harvesting fewer than two | 8.57–31.49 | 30.94–31.49 |
| Obtained both without trying for both | 6.56–30.05 | 27.87–30.05 |
| Received at least one category they never tried for | 13.00–40.79 | 29.03–40.79 |
| Did that and also gave fish away | 0.14–40.13 | 2.19–40.13 |

The first column forces some receipt without trying for that category in 18 of 22 community-years. The last row shows how little we learn about the household's return obligations. Even a household that gave fish could have given to someone else. These annual totals leave open whether people could have switched fisheries if transfers stopped, how much they received, whether they depended on it and which exchanges they anticipated. No causal effect of removing sharing follows by subtraction.

I reused the [survey reconstruction](FISHROLES.md) with its 15 percentages per table, common denominators, rounding tolerance of 0.05 percentage points and binary household actions. The [report's definition](https://www.adfg.alaska.gov/download/Technical%20Papers/TP433.pdf#page=44) includes giving away in use and excludes purchases. The second column requires all such use to be traceable to that year's catch or receipt. Each row is optimised directly over feasible joint tables. The integer sensitivity check counts 245–680 of 1,626 compatible household-year entries receiving an unattempted category under the first convention. These are possible reconstructions. The final output line for each convention counts categories per 100 households and can count a household twice.

## Does anyone act on the information?

Three experiments separate parts of the story that the fish survey cannot observe.

* In [Barclay and Willer's monetary game](https://pmc.ncbi.nlm.nih.gov/articles/PMC2197220/), participants gave more when competing to be chosen, and more generous players were chosen more often. Competition also gives a person a reason to look unusually generous. Early and later donations correlated at 0.40 with informed random matching and 0.18 with informed choice. Those estimates alone do not establish a difference between the correlations. A receiver can respond to a display whose reliability changes as others respond to the same incentives.
* In [Schmelz and colleagues' second experiment](https://sites.duke.edu/tomasellolabduke/files/2018/07/Schmelz-et-al.-2017.pdf#page=2), six chimpanzees chose three food items each over four for themselves and none for the partner on 43.8% of trials after risky help versus 17.4% without help. The recipient's immediate menu was the same. Extensive training and six subjects limit generalisation.
* In [Jensen and colleagues' second study](https://courses.washington.edu/anmind/Jensen%20etal%20chimps%20are%20vengeful%20but%20not%20spiteful%20PNAS%202006.pdf#page=2), eleven chimpanzees were more likely to collapse a food table when a partner took their food than when an experimenter transferred it to that partner. Who acted mattered even when the food went to the same place. Anger could mediate the response. The study does not demonstrate a thief's intent to communicate.

These studies show why tracing agency can matter. They leave the first origins of communication unresolved. A catch can provide an incidental cue. Evidence that someone adjusts a display when observed gets closer to communication. Establishing that a behaviour evolved because of its effect on receivers requires further evidence.

## When is attention worth its cost?

Imagine two equally likely circumstances. After a poor run, staying with a crew pays 6 and leaving pays 4. After deliberate exclusion, staying pays 1 and leaving pays 4. These are invented net returns. Without information, leaving pays 4 on average. Perfectly distinguishing the two situations pays 5 before observation costs. If both alternatives to staying pay zero, the same knowledge adds nothing to this immediate decision. A dependent household might still adjust stores, work effort or future alliances.

More generally, weight each payoff by the probability of its circumstance. When the best action switches, the gross gain from perfect information is the smaller of the two weighted losses from choosing wrongly. With the same best action in both circumstances the gain is zero. The [Lean proof](FishBreadth.lean) uses scaled nonnegative integers. It also checks the receipt bound. These results assume fixed payoffs and two choices. They omit learning across seasons and any influence the observer has on the crew.

On an ancient shore, a reliable landing could make specialisation affordable. As more families rely on a crew, observers may track its decisions more closely, crew members may distribute conspicuously, and families may invest in other landing sites to preserve bargaining power. The crucial historical evidence would join shortfalls, who had fish available, who saw the distribution and who subsequently changed partners. A missing gift during a widespread shortage means something different from exclusion in a season of abundance.

## Replay

Run `sh replay_fishbreadth.sh` here with curl, uv and elan. An optional first argument gives the absolute path to the original PDF. The [program](fishbreadth.py) imports the [pinned report reader and solver](fishroles.py). Compare [all bounds](fishbreadth.txt), [tests](test_fishbreadth.py) and [replay script](replay_fishbreadth.sh). The tests check role definitions and enumerate compatible two-household tables. The experimental comparisons are literature readings.
