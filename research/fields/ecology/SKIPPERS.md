# Who gets remembered when a crew comes home?

> **Working reconstruction · open for review.** AI-assisted reading of a field study and exact checks of aggregate statistics. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Meriam%20hunt%20roles).

[Who would stand by an old work partner?](FRIENDS.md)

A young man jumps from a boat onto a swimming turtle. Someone else decided where to take the boat, organised the trip and will answer for its failure. At the feast, whose name travels with the meat?

[Smith, Bliege Bird and Bird, 2003, pp. 117 and 124](https://faculty.washington.edu/easmith/Benefits.pdf#page=9) report that people at feasts on Mer in Torres Strait generally knew who led the successful hunt and had much less idea who jumped. **Every leader had once been a jumper.** The same person could spend years taking the physical risk before becoming the one whose judgement the public remembered.

That makes me more willing to imagine a long career behind a scattering of coastal camps around 100,000 years ago. A crew remembers how a novice performed even when the people eating the catch never learn his name. Years later, a reputation built among a few witnesses could become a claim to authority in front of many. I would look for the social arrangements that kept those witnesses in each other's lives as shorelines moved. [Access to another landing](OARS.md) helps little with that problem if moving means starting again with strangers.

## What the island comparison can carry

The study distinguishes hunting at sea from collecting turtles on nesting beaches. Both could feed others. Interviewees could identify exceptional hunters and resisted ranking collectors. Of 54 men with demographic information in the collector comparison, 37 also hunted. The association of collecting with surviving offspring was weak after adjusting for age (p = .09) and weaker still after including hunting (p = .7). See [methods](https://faculty.washington.edu/easmith/Benefits.pdf#page=2) and [Table 4 and accompanying analysis](https://faculty.washington.edu/easmith/Benefits.pdf#page=7). This puts pressure on an account in which any delivery of the same food earns the same credit. An unmatched season of collecting leaves open differences in frequency, audience, reliability and who actually fed whom.

[Table 1](https://faculty.washington.edu/easmith/Benefits.pdf#page=3) gives 29 leaders averaging 41.6 years old and 24 nonleader jumpers averaging 27.6. Their respective means of 3.5 and 0.8 children alive in 1998 include years before promotion. Even the age-specific projections of 4.6 and 2.1 to age 50 group men by a role some acquired late. The paper acknowledges this timing problem. The leader versus other hunter comparison for time to first child gives p = .09 by log-rank test. Its 29 and 25 men differ from the table's 29 and 24. I leave the samples separate. Men steering under direction were excluded from the hunter category.

There are at least two credible histories. A promising young man earns trust, becomes a leader and gains opportunities to start or enlarge a family. Or early support, health and family connections help him both raise children and eventually organise hunts. Both could happen to one man. A date for first command relative to births, household formation and invitations to join a crew would be unusually valuable here.

## How widely did the difference extend across brothers?

The [comparison on page 122](https://faculty.washington.edu/easmith/Benefits.pdf#page=7) gets closer to this issue. It pairs 17 hunters with nonhunting brothers, including three half-brother comparisons, choosing close ages within larger sets. Mean ages were 38.5 and 38.9 years. The hunters averaged 3.12 surviving children against 1.18 for their brothers (sample SDs 2.85 and 1.88, paired t = 2.9, 16 degrees of freedom, p = .01). These are census counts. Survival, reported parentage and the time each man had to become a father all enter them.

**At least six and at most sixteen of the seventeen hunters had more surviving children than their paired brothers**, conditional on the usual rounding and sample SD conventions. The median difference can be zero or positive. At most seven pairs can favour the nonhunter, so a negative median is impossible. Here are three mathematical examples with identical means, SDs and even the same unrounded paired t of about 2.93551.

| Hunter has more | Equal | Brother has more |
|---:|---:|---:|
| 6 | 11 | 0 |
| 16 | 1 | 0 |
| 10 | 0 | 7 |

These synthetic examples match the reported paired count statistics only. They are neither estimates of the actual split nor reconstructions of the genealogy, ages or other tables. The paper tests an average difference, which holds in every example. Comparing brothers weakens an explanation based entirely on advantages shared equally within families. Brothers can differ in inherited traits, upbringing, skills and access to a mentor. No genetic measure enters this comparison.

## Why this matters for the history of fighting

An accomplished leader and a physically daring youngster can be successive stages of one career. That possibility cuts both ways for [public contests](../face/CONTESTS.md). A crew that recruits for bravery in a fight could preserve a strong incentive to fight even if its leaders later spend decades settling disputes. A crew that learns enough about courage and judgement at sea might give young people a way around the fight. An inland hunting party could do either. Fishing gear, feasts and older men with many descendants would be poor guides to the difference.

The Mer study documents a distribution of credit and a family association. It supplies no measurements of blows to the head, historical facial change or the recruitment of fighters. I would carry the question of **who witnessed the apprenticeship** back to the Cape. Transplanting the island's institutions or reproductive averages would go much further than the evidence allows.

## Check the limits

Let x and y be the hunter's and brother's counts and d = x − y. Rounding the means and sample SDs to the nearest hundredth leaves sums 53 and 20 and sums of squares 295 and 80. The paired statistic satisfies t² = 16 × 33² / (17 Σd² − 33²). Rounding t to the nearest tenth leaves 183, 185, 187 or 189 for Σd², using the fact that each integer square has its argument's parity. Thus Σyd = (295 − 80 − Σd²)/2 is at most 16.

* Each positive d satisfies 12d ≤ d² + 36. For other d, 12d ≤ d². Five positive gaps could supply at most 189 + 180 = 369 on the right, short of 12 × 33 = 396.
* If all gaps were positive, Σyd would be at least Σy = 20. That rules out seventeen.
* Each negative integer gap contributes at least 25 to (d − 4)². Their number is at most seven because the total over all pairs is at most 189 − 8 × 33 + 16 × 17 = 197.

Run `python3 skippers.py` and `lean +leanprover/lean4:v4.36.0 Skippers.lean` in this directory. [Python](skippers.py) checks the rounded inputs with fractions and verifies three synthetic frequency tables, all with Σd² = 183. [Lean](Skippers.lean) proves the bounds for any list satisfying the resulting moment conditions. The checks concern the printed summaries. Neither check needs individual records.
