# Live birth after which attempt?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fhorizon.md). Please use public evidence only.

The [Canadian guideline](https://cfas.ca/_Library/Clinical_Practice_Guidance_Documents_/FET_RBMO.pdf#page=8) says ovulatory cycles do not increase live birth. Figure 4a can be reproduced. A different answer emerges when one trial is counted by the strategy women initially drew, through their first completed transfer.

## One numerator, unchanged allocation

In the [Vietnam trial](https://pubmed.ncbi.nlm.nih.gov/38944045/), 476 women were assigned to each of natural, modified natural and artificial preparation. The first two arms had 99 cancellations apiece. Subsequent cycles after cancellation used artificial preparation. The trial counted 174 and 159 live births after one transfer in the first two groups and 162 in the third.

| Analysis | Ovulatory starts | Artificial starts | Question |
|---|---:|---:|---|
| Guideline Figure 4a | 244/952 | 162/476 | Consistent with counting cancellations as failures on the first attempt |
| [Supplementary Figure 6a](https://ars.els-cdn.com/content/image/1-s2.0-S1472648325005802-mmc3.docx) | 244/754 | 162/476 | Restrict to those remaining after cancellations |
| Trial primary outcome | 333/952 | 162/476 | Start with assigned strategy and allow later transfer |

952 − 198 = 754. The 89-birth gap fits inside the cancellations. That does not prove where the 89 births occurred. The [guideline appendix](https://ars.els-cdn.com/content/image/1-s2.0-S1472648325005802-mmc1.pdf) identifies the trial outcome as live birth after one transfer. The main methods specify intention to treat. Both first-attempt success and success after a completed transfer can use all randomised participants. The denominator alone cannot identify the question.

[Lean](Horizon.lean) proves that, conditional on nested outcomes, more than 80 additional births reverse the within-trial ordering. It also exhibits two possible orderings if follow-up after cancellation is unknown. These statements concern event fractions only.

## How much does that matter?

[Replay](horizon.py) retains the other seven Figure 4a rows and the guideline's random-effects method. The second row is a one-study sensitivity analysis. A harmonised strategy analysis would require checking every trial's handling of cancellations, rescue and time limits.

| Eight-trial analysis | Live-birth OR (95% CI) | I² | Modified Knapp–Hartung interval |
|---|---:|---:|---:|
| As printed | 1.152 (0.900–1.475) | 74.7% | 0.856–1.552 |
| Replace 244 with 333 | 1.231 (1.085–1.397) | 9.3% | 1.057–1.434 |

The conventional lower limit first exceeds one at 294 births in the integer sweep from 244 through 333. With 333 it remains above one in all eight leave-one-out fits. The pooled interval narrows because estimated between-study variance falls from 0.0914 to 0.0032. Thresholds describe sensitivity and have no role in choosing the endpoint.

## All eleven Table 1A rows

These are manual assessments of what each claim requires. They are not eleven independent tests. Estimates are odds ratios for the first strategy relative to its comparator.

| Row | Guideline subject | Assessment |
|---|---|---|
| 1 | Freeze-all for OHSS risk | Direction supported by 0.36 (0.22–0.57). Individual risk thresholds require further evidence. |
| 2 | Avoid routine freeze-all to improve live birth | 0.97 (0.78–1.20). A decision against routine use can incorporate cost, delay and harms. |
| 3 | Avoid routine freeze-all to reduce loss | 1.04 (0.82–1.32). Same decision distinction. |
| 4 | Avoid freeze-all for obstetric improvement | Mixed outcomes. Hypertensive disorders 1.55 (1.04–2.32), small for gestational age 0.51 (0.30–0.88). A net judgement needs priorities. |
| 5 | Avoid routine down-regulation for live birth | 0.95 (0.74–1.21). No demonstrated average gain. |
| 6 | Avoid routine down-regulation for loss | 0.92 (0.70–1.21). No demonstrated average reduction. |
| 7 | Adenomyosis | Explicitly retains uncertainty. |
| 8 | Ovulatory cycles and live birth | Sensitive to the outcome horizon above. |
| 9 | Ovulatory cycles and pregnancy loss | Replayed Figure 4b gives 0.862 (0.729–1.018), compatible with a reduction. Its axis favours more cases of an adverse outcome. |
| 10 | Ovulatory cycles and obstetric complications | Broad statement. The pre-eclampsia component alone has only 23 events in two trials, 1.84 (0.77–4.37). |
| 11 | Progesterone route | [Separate analysis](cfas.md) found substantial heterogeneity for live birth. Loss comparisons also have wide intervals. |

## Later evidence, kept separate

The [guideline](https://pubmed.ncbi.nlm.nih.gov/41950579/) appeared online in November 2025. A [January 2026 trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC12821156/) reported 38/2185 versus 61/2191 pre-eclampsia events among all assigned women. Its published risk ratio was 0.62 (0.42–0.93). Adding this row to supplementary Figure 7c yields a random-effects OR of 1.08 (0.46–2.53). The trial and combined estimate answer different population questions. A single new trial cannot settle the whole class of complications.

Using **total** live births, 1117/2185 versus 1097/2191, alongside the strategy sensitivity gives 1.175 (1.045–1.321). The narrower healthy-live-birth endpoint was excluded. These are targeted updates, not a systematic search for every new trial.

The forest rows were transcribed visually. The supplement DOCX SHA-256 is ca554f52f36e72a67a7ee3088b708afdc91be10e0c4fd5a85d1b3783c498c7d5, images 13 and 17. The main hash is in the route audit. The online replay checks the Vietnam abstract and later trial table. The tests check totals and pooled results. To resolve the gap, obtain the outcome by assigned arm, initial cancellation, actual preparation and transfer attempt, together with the guideline extraction rule.

[Participant-level check of the per-protocol comparison](members.md) follows the remaining trials and verifies the COMPETE counts.
