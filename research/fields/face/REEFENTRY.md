# How long would a newcomer have to wait to dive?

> **Working analysis · open for review.** AI-assisted comparison of modern Seogwipo records and hypothetical settlement histories. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Reef%20entry). A record linking arrival, first work in the water and formal membership would help most.

The [settlement simulation](DIVERFLOW.md) produced a striking result. A late influx could make an allele less common on an island yet more common in a survey that overrepresented divers. **A short wait for membership alone is a poor explanation for that reversal if people arrive throughout a generation.** The timing of settlement relative to entry matters, and so does who leaves the occupation.

## Two views of the same school

In December 2024, [Headline Jeju reporting Seogwipo city figures](https://www.headlinejeju.co.kr/news/articleViewAmp.html?idxno=559016) counted 25 Beophwan school graduates among 27 new women divers joining local fishing associations. The cumulative count since 2015 was 94 among 115, leaving 69 among 88 in the earlier years. The school supplied 78.4% of earlier entrants and 92.6% of the 2024 entrants. [UNESCO](https://ich.unesco.org/en/experiences/safeguarding-jeju-haenyeo-culture-schools-museum-korea) also describes the 2024 intake.

Look from the school instead. A [2023 report on five years of municipal figures](https://www.khan.co.kr/article/202310192136015) counted 47 of 156 Beophwan graduates becoming divers, or 30.1%. The windows and denominators differ. An important route into the occupation can still lead elsewhere for most graduates. The reports cannot separate waiting, rejection, low earnings, physical demands and personal preference. Neither denominator identifies recent migrants.

The city describes two to three months of practice followed by one to two years as an intern before formal admission. That gives a nominal 14–27 months if consecutive. Work in the water can precede membership. Migration can precede training. These durations do not measure time from arrival to physiological exposure.

## Who gives up a place?

I kept the previous example's 45 generations, 10% female participation, 7% source frequency and large illustrative 59.8% reproductive advantage for two-copy divers. The two histories replace 1% of adults each generation or 36.38% just before the last mating. Daughters of divers have priority. Compare the final offspring across the island and in an equal mix of divers and other women. No coefficient was refitted.

The earlier model let each arriving diver replace a diver. When no newcomer could dive, no established diver left during replacement. A second rule lets divers leave at the same rate as other adults. Resident women drawn randomly from other occupations fill any remaining diving vacancies. In both cases the workforce fraction stays fixed.

| No newcomers dive at arrival | Late minus gradual, island | Late minus gradual, equal survey | Incoming women diving at survey crossover |
|---|---:|---:|---:|
| Only incoming divers displace divers | −1.99 points | +0.53 points | 2.13% |
| Equal departure rates | −1.96 points | +0.21 points | 0.96% |

The last column counts all incoming women in the denominator. The code uses access relative to the ordinary 10% participation rate, giving 0.213 and 0.096 respectively. Above those crossings the reversal disappears on the tested grid. The small survey differences would be difficult to detect in real samples.

## A timing check

Suppose arrivals are uniform over a window ending at a single reproduction date. Everyone eligible enters at the ordinary participation rate. If the wait is W months and the window spans T months, relative access is max(0, 1 − W/T). This deliberately compresses reproduction into one event. It tests a timing assumption without assigning the city's admission process to ancestral populations.

* Across 324 months, the [Jeju study's](https://pmc.ncbi.nlm.nih.gov/articles/PMC12129667/) generation length, a 27-month wait leaves 91.7% eligible. Under equal departures the late survey is **1.92 points lower**.
* Across 36 months, that wait leaves 25% eligible. The late survey is still 0.34 points lower.
* Across 24 months, nobody completes that wait. The late survey is **0.21 points higher**. A 14-month wait instead leaves it 0.73 points lower.

A more plausible historical account of sustained restricted entry would need evidence for something beyond a brief administrative delay, such as durable household rights, exclusion from instruction or a low probability of taking up the work. For a sudden relocation, even short delays might matter. The city figures establish neither history. They show why it matters whether a source records a move, a first dive, a right to harvest or a formal vote.

## Reproduce

Run `sh replay_reefentry.sh` here with curl, uv and Lean 4.36.0 via elan. The [replay](replay_reefentry.sh) checks Korean source phrases and [simulation output](reefentry.txt). [Code](reefentry.py) · [tests](test_reefentry.py) · [Lean](ReefEntry.lean). Lean checks the uniform-window bound and slot accounting. The crossover calculations are numerical. The [earlier replay](replay_diverflow.sh) checks the source of the genetic benchmarks.
