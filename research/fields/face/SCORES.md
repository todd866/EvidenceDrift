# Would the same brow look different in another collection?

[Who entered the adult samples?](ADULTS.md) · [Who got hit at a public contest?](BOUTS.md)

> **Working reanalysis · open for review.** AI-assisted reading of published aggregate charts and tables. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20scores%20across%20views). The reconstruction below assumes a common scoring round across the three views in Figure 5.

Picture two related communities, one near a lagoon and one up the valley. The coastal collection can only be studied through scans. The inland collection can be handled directly. A researcher sees more prominent brows inland and wonders whether young men there were expected to fight. Before explaining the contrast, I would want to know what happens when the same skull goes through both collections' scoring routines.

**A study in Switzerland lets us hold the skull fixed.** My reconstruction suggests that about one third of the central brows in its three-view comparison could have received exactly the same grade throughout. Yet even that much disagreement can coexist with everyone staying on the same side of the dividing line used in our adult comparison. The location of the disagreements matters.

## What was measured

[The study](https://doi.org/10.1007/s00414-024-03244-w) used archaeological skulls, with dry bone and CT available for 223 and surface scans for a subset of 50. The glabella is the central brow between the eyes. The supraorbital margin is the upper rim of the eye socket. On the five-grade scale, higher scores indicate a more prominent glabella or a blunter rim. Neither measures how far the eye sits behind the bone, or how the skull responds to impact.

In [Table 4](https://link.springer.com/article/10.1007/s00414-024-03244-w/tables/4), weighted agreement for one observer repeating a CT assessment was 0.754 for the glabella and 0.745 for the rim. Between observers on CT it was 0.324 and 0.402. This statistic gives partial credit to nearby scores and adjusts for chance agreement. The observers may have differed in where they drew the boundaries. The results do not tell us who scored higher.

The table's dry bone versus CT values are 0.694 and 0.718, with 209 and 217 available observations respectively. **The bottom panel of [Figure 5](https://link.springer.com/article/10.1007/s00414-024-03244-w/figures/5) labels just 45 and 50.** I use only the figure for the following calculation. The methods describe the first observer's first scoring for comparisons between views. I assume all three panels use that scoring of the same 50-skull pool, with missing features allowed. The published counts fit this reading. Confirmation of which observations entered the bottom panel would settle it. If the panels used unrelated subsets or different rounds, the joint bounds need not hold.

## From three comparisons to one skull

I read the sample sizes from the labels and recovered counts from the heights of the coloured bars in the archived PDF. Each row gives the number of skulls at each absolute difference in grade. All nine vertical readings through each bar round to the same counts.

| Feature and comparison | Same | One apart | Two apart | Three apart |
|---|---:|---:|---:|---:|
| Central brow, surface and bone | 24 | 20 | 1 | 0 |
| Central brow, surface and CT | 30 | 16 | 0 | 0 |
| Central brow, bone and CT | 23 | 22 | 0 | 0 |
| Upper rim, surface and bone | 28 | 17 | 4 | 1 |
| Upper rim, surface and CT | 32 | 15 | 2 | 1 |
| Upper rim, bone and CT | 33 | 14 | 3 | 0 |

A skull with three identical grades contributes three agreeing pairs. Two identical grades contribute one. Three different grades contribute none. There is a second constraint. On a line of ordered grades the largest of the three absolute differences must equal the sum of the other two. For instance, three differences of one are impossible.

There are 136 central brow comparisons across the three pairs of views. A skull with fewer than three scores can contribute at most one pair. This puts at least 43 skulls in all three views. At most 45 can appear throughout because two panels have only 45. I enumerated all ways to remove pair-only observations and satisfy the difference counts. An independent integer program used all 125 possible ordered triples of grades.

| Feature | Scored in all three views | Same grade throughout | Could cross the boundary between grades 3 and 4 |
|---|---:|---:|---:|
| Central brow | 43 | 14–17 | 0–29 |
| Central brow | 44 | 15–17 | 0–29 |
| Central brow | 45 | 16 | 0–29 |
| Upper rim | 50 | 22–26 | 1–28 |

These are attainable limits from the figure alone, without imposing score frequencies or agreement statistics from other samples. Crossing means at least one score on each side for that skull. It gives no direction of change and no estimate of a difference in population frequencies.

Take the central brow with 45 complete observations. The one extra surface versus CT pair must agree because the three distances for a complete skull always sum to an even number. The single two-grade discrepancy then requires three different scores on one skull. That leaves 76 agreeing pairs in the common sample and forces 16 complete agreements. But a triple of 1, 2 and 3 never crosses into grades 4–5. Moving those same scores up one grade changes the classification while preserving every absolute difference.

## What to carry into a history of fighting

The [South African adult comparison](ADULTS.md) used grades 4–5 to ask how age and sex composition change the apparent frequency of heavy brows. The Swiss counts cannot correct those frequencies. They show exactly what additional record would help. Have the same observers score specimens from both collections in both formats without knowing the proposed ecological contrast. Keep the paired grades, including which direction each changed. Measure central projection, lateral projection and clearance around the eye separately on the same scans.

The historical possibilities include widespread sparring with few severe injuries, specialised fighters taking repeated blows, and faces changing with growth or diet while contest rules stay stable. An inherited difference in protective geometry could survive this measurement check. A difference confined to a scorer's decision between grades 3 and 4 would carry little weight in choosing among those histories. We still need to learn who was obliged to fight and what happened to them.

## Reproduce

Run `sh research/fields/face/replay_scores.sh` with curl, uv and Lean 4.36.0 through elan. [Runner](replay_scores.sh) · [source hashes, chart readings and enumeration](scores.py) · [results](scores.txt) · [integer program and tests](test_scores.py) · [Lean](Scores.lean). Lean checks the pair-count identity and lower bound on shared observations. The figure interpretation and scoring protocol are empirical assumptions.
