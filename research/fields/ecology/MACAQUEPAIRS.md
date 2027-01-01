# Can the same partner groom you and threaten you?

> **Working reanalysis · open for review.** AI-assisted comparison of nine published behavioural matrices. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Macaque%20pair%20overlap). Pair-specific contact time and the order and severity of encounters would be especially useful.

A macaque that spends time near a valuable partner can gain grooming and face more disputes with that same animal. If the relationship makes each encounter safer but brings the pair together much more often, observers could still see more conflict over a season.

**In three captive rhesus macaque groups, 56% to 64% of pairs recorded grooming also had recorded aggression over six weeks.** In each group, the fraction was higher among grooming pairs than among pairs with no grooming record. Even among pairs recorded both grooming and huddling, aggression appeared in 167 of 255, 130 of 209 and 189 of 321 pairs.

## The same pairs appear in both records

I used only the behavioural supplements to [Balasubramaniam and colleagues (2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5775753/). Observers sampled each group over six weeks, recording aggression as events and grooming and huddling in scans. Aggression included mild and severe encounters. The symmetric matrices pool directions. They cannot tell us whether an animal that groomed another later threatened it, received a threat or did neither in that order.

| Group | Animals | Aggression among pairs with grooming | Aggression among pairs without recorded grooming | Difference in percentage points |
|---|---:|---:|---:|---:|
| I | 79 | 326 / 514 | 1,387 / 2,567 | +9.39 |
| II | 78 | 390 / 612 | 1,451 / 2,391 | +3.04 |
| III | 86 | 399 / 709 | 1,296 / 2,946 | +12.28 |

The [supplement 21 caption](https://doi.org/10.7717/peerj.4271/supp-21) repeats Group II for grooming. I assigned it to Group III because it contains 86 animals, matching the reported Group III size and both adjacent Group III matrices. Supplement 17 contains the 78 animals expected for Group II. The first two groups give the same direction of overlap if the third is set aside.

The program checks aligned row and column labels, symmetry and file hashes. It assumes that each animal number refers to the same individual across a group's three matrices. Every unordered off-diagonal pair enters once. A zero could reflect limited observation. The groups were sampled in different periods and animals recur in many pairs.

## Do a few active animals explain the overlap?

I fitted a separate linear probability model per group. The outcome is any recorded aggression. Each animal gets an additive effect shared across all its pairs. I then included an indicator for recorded huddling. That adjustment compares pairs with similar measured social contact in a limited sense. Huddling can itself depend on conflict and does not measure total time together.

| Group | Any grooming, adjusting for both animals | Also adjust for huddling | Omit any one animal and refit both adjustments | Ten or more grooming records, both adjustments |
|---|---:|---:|---:|---:|
| I | +7.67 | +5.79 | +4.75 to +7.89 | −6.38 |
| II | +2.97 | +2.30 | +1.30 to +3.28 | +6.35 |
| III | +10.48 | +9.74 | +8.96 to +10.88 | +18.54 |

All entries are percentage points. The last column compares pairs reaching ten records with all pairs below ten. Only 37, 33 and 29 pairs reach that threshold. The [full results](macaquepairs.txt) also include five records. These descriptive thresholds explore sensitivity. They do not define social bonds. The omission ranges measure influence, with no claim of independent pair samples.

For a complete group of n animals, let T be the sum of an indicator over pairs and Dᵢ its sum over pairs containing animal i. The least-squares animal effect is (Dᵢ − T/(n−1))/(n−2). Subtract both endpoint effects from each indicator. Remove the remaining linear association of grooming with huddling before computing its coefficient against the aggression residuals.

## How much extra contact would change the conclusion?

Using aggression counts instead of presence, grooming pairs averaged 1.50, 1.30 and 1.55 times as many recorded events per pair as other pairs. Those are also the ratios of mean exposure time that would equalise events per hour between categories. If grooming pairs spent twice as long within reach, their aggregate recorded event rates per hour would be about 0.75, 0.65 and 0.78 times the comparison rates. The multiplier is hypothetical. This calculation divides total counts by total exposure within each category. It assumes comparable event detection.

## Implications for exchange and facial protection

The [Taï food-sharing comparison](CROSSRETURN.md) asks how much access extends beyond preferred grooming partners. These macaque data add a different question. What does an animal risk by staying near a partner worth approaching? Resource access, threats and reassurance could all give the receiver reasons to watch the same individual closely. The matrices contain no evidence that grooming bought protection or settled a particular dispute.

For humans sharing a landing, cooperative work could increase contact while rules of conduct lowered the chance of injury per encounter. A history of selection on facial protection would require another series of observations about how often disputes became blows, where they landed, the damage they caused and how those costs affected survival or reproduction. A threat and a damaging impact count very differently in that history. These macaques provide no direct evidence of selection on human brow ridges.

## Replay

Run `sh replay_macaquepairs.sh` here with Python 3 and Lean 4.36.0 via elan. The [replay](replay_macaquepairs.sh) fetches only supplements 13–15, 17–19 and 21–23. The [analysis](macaquepairs.py) pins each SHA-256. [Tests](test_macaquepairs.py) check residual sums and known slopes. [Lean](MacaquePairs.lean) checks an endpoint identity and the double-exposure inequality. Neither establishes the actual hours of contact.
