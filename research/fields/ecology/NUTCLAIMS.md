# When the food and the tool belong to different bonobos

> **Working analysis · open for review.** AI-assisted reconstruction from published summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Bonobo%20nut%20transfers). Pair counts and the original signed-rank settings would directly check the reconstruction.

A bonobo with palm nuts could pass them through a window to another with a stone for cracking them. Across 99 trials with divided resources, the animals directly passed 40 nuts in 18 trials. In 100 control trials with both animals equipped to eat, only one trial included a direct nut transfer in the designated direction. **Two pairs could account for 11 to 13 of the 18 positive trials**, conditional on a standard reconstruction of the published rank test. The behaviour was both distributed across partners and concentrated in a few relationships.

## What could a hand at the window mean?

[Krupenye, Tan and Hare, experiment 2](https://www.bonobosworld.org/images/zotero/Krupenye_et_al.-2018-Bonobos_voluntarily_hand_food_to_others.pdf) separately recorded 41 nuts obtained from the other side without resistance. A trial could include both kinds of transfer. The researchers observed no aggression and reported no clear relationship between gesturing and either route of transfer in their mixed models.

Their potential request required an empty hand reaching through the opening **and coming back empty**. A reach immediately rewarded with a nut in that hand could never count as a gesture under this definition. A previous unsuccessful reach could still count. Reaching for an item and asking someone to give it can look alike. The rule helps separate those actions but makes an immediate successful request hard to see. Trial-level co-occurrence also leaves the sequence uncertain. We cannot estimate how often this mattered.

Compare [Silk and colleagues' chimpanzee study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4174343/). An extended hand towards a possessor counted as begging. Active and passive transfers together averaged 0.067 per minute with begging versus 0.010 without. Possessors resisted in 69% of 215 begging cases. A high transfer rate alongside resistance makes sense if persistent attention can both impose costs and secure access. Valuable food or a tolerant partner could also attract more requests. Neither study randomly assigned begging. Scoring rules, food and social arrangements differ too much to attribute this contrast to species.

In the bonobo study, dividing resources changed both the value of keeping nuts and the partner's need for them. The control also doubled the total nuts provided. One roughly two-kilogram stone could be moved through the window on its tether. A second was tethered too close to the wall. Five nuts and one movable stone present very different opportunities to transfer. Six animals failed the initial consumption criterion. The twelve tested animals already had experience processing nuts. Results need not extend to an unselected group.

## How many relationships carried the pattern?

I used the [paper](https://doi.org/10.1098/rspb.2018.1536) on pages 3–5. The [trial archive](https://doi.org/10.6084/m9.figshare.7068164.v1) returned HTTP 403 here. This is a conditional calculation from the summaries, with no claim to recover named pairs or the order of events.

1. The ten pairs had three tied counts between conditions. With one positive control trial, at most one pair could favour control. Seven changes all in one direction would give an absolute signed-rank z of at least 28/√140 ≈ 2.366 using midranks, dropping zeros and applying no continuity correction. Tied magnitudes only reduce the denominator. The paper reports 1.980. Under these assumptions six pairs favoured divided resources and one favoured control by one trial.
2. Split the 18 positive experimental trials across six pairs with at most ten trials each. One pair had only nine trials and can always be assigned a smaller count. There are 54 unordered possibilities. Append the control difference of −1 and retain the seven profiles matching the reported absolute z to three decimals.
3. All seven have three positive counts of one and three distinct larger counts. The two largest sum to 11–13. Removing both leaves 5–7 experimental trials with direct transfers versus one control trial. That comparison is descriptive and selected after looking at the outcomes.
4. The four absolute differences of one share rank 2.5. The others have ranks 5, 6 and 7. Of 128 equally weighted sign patterns, five have a negative rank sum at most 2.5 and five have the opposite extreme. This gives **0.078125** against the paper's approximate **0.048**. Ten pairs shared twelve animals, so independent sign flips are a reference calculation. They cannot establish sampling uncertainty for the population. The authors also report a condition effect in a separate trial model with a pair intercept. We have not refitted it.

One further check concerns the reported standard errors. For ten raw pair counts with a single one and nine zeros the usual sample standard deviation divided by √10 gives 0.100. The paper gives 0.105. Dividing by √9 instead gives 0.105 rounded. That alternative also fits two of the seven experimental profiles at the printed 0.858, while the usual calculation fits none. The [output](nutclaims.txt) includes analogous checks with assumed numbers of positive pairs for other outcomes. This numerical fit cannot identify the original calculation. No standard error was used to select the seven profiles.

## From a window to a landing

The [playback experiment](GRUNTCHOICE.md) separated inspection from eating. Here we can separate an offer, tolerated taking and the return of a processed share. The paper records only two trials in which the nut holder got pieces back after passing nuts, both in one pair. Transferring an input need not earn an immediate return.

At a landing where one person has the catch and another controls processing, a transfer could reveal who can use the catch, who can ask and who can refuse. A few recurring partnerships might organise much of the flow while [many occasional partners](CROSSRETURN.md) learn by watching. The most useful record would begin before a hand moves, code the initial movement independently of its outcome and follow the processed food and later claims. The bonobo experiment leaves open whether observers learn those relationships or whether such exchanges shaped early coastal societies.

## Replay

Run `sh replay_nutclaims.sh` here with Python 3.10+ and Lean 4.36.0. The linked PDF has SHA-256 `121b5b8a03cececfc35f65261491203c66e6b7d9b0634024d707d4bfef7d93c7`. [Enumeration](nutclaims.py), [independent partition and tie checks](test_nutclaims.py), [Lean bounds and subset count](NutClaims.lean) and [replay](replay_nutclaims.sh) use only summary inputs. Lean assumes the rank pattern obtained by enumeration.
