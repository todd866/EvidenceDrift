# When the outcome helps create the fighting style we record

> **Working analysis · open for review.** AI-assisted reanalysis of [Study 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9544882/) using the [archived contest file](https://osf.io/scde7/). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Contest%20timing). Time-stamped attempts would help most.

Imagine a fighter who normally closes the distance and wrestles. A blow stops the fight before the first attempt. On a tally sheet it looks like a striking contest. In a second encounter the same fighter weathers the blow, makes a takedown and wins. Protection, skill and choice of approach could all have mattered in both encounters. An analyst grouping bouts by recorded tactics would place the two encounters in different groups partly because of the outcome.

The same issue reaches further back. If a fishing community rewards both courage and continued service on a crew, an injury can affect who gets invited back, what the next opponent expects and whether younger relatives learn the same role. A group that can support an injured navigator may distribute the consequences of a blow differently from one where an injured person loses access to work. A history of [public contests](BOUTS.md) and a history of [specialist labour](ROLES.md) can be parts of the same process. The archive lets us examine a short stretch of that process within a contest.

## How much can the clock explain?

Of the [1,249 bouts with a recorded method of victory](RING.md), 833 have the action counts used here. Both contestants contribute to the attempt count. KO includes technical knockouts.

| Recorded takedown attempts | Bouts | Median seconds | KO finishes | KO share |
|---|---:|---:|---:|---:|
| None | 95 | 172 | 77 | 81.1% |
| At least one | 738 | 900 | 198 | 26.8% |

First give everyone the same chance per second of attempting a takedown. Keep observed durations and finishes fixed. Choose the rate so the sum of exp(−rate × seconds) equals 95. This gives 0.347 attempts per minute. Summing those probabilities over KO finishes gives **66.08 expected KO finishes** in the no-attempt group. The resulting shares are 69.6% and 28.3%. A large difference can arise even when nobody differs in their propensity to try.

The model does poorly elsewhere. In 514 bouts longer than ten minutes it expects 3.12 without an attempt and we observe 19. Extending the same rate to repeated attempts predicts 3,317 attempts against 5,031 recorded. A second calculation allows a different no-attempt fraction in every minute of duration. If we randomly reassign the observed no-attempt labels within those bands, the expected KO count is 57.30. Three- and five-minute bands give 54.86 and 53.04. Duration alone leaves considerable structure unexplained. Since tactics also affect duration, none of these differences estimates a causal fraction.

## Where the face enters

Compare the two contestants using facial width divided by facial height measured to the eyebrow. Exclude ties separately for each method. These are exploratory counts, with repeat competitors and no adjustment for age or size.

| Higher ratio wins | No attempt | Any attempt |
|---|---:|---:|
| Manual | 57/92 (62.0%) | 366/723 (50.6%) |
| Automated | 54/93 (58.1%) | 357/725 (49.2%) |

Reassigning labels within one-minute duration bands as above, this time among untied bouts, gives expected manual win shares of 51.35% and 51.97%. The observed gap invites closer study of early exchanges. Conditioning on what happened during the bout cannot establish that a given build works better under a particular strategy. A useful next observation would be each competitor's intended opening and the time and location of first contact, including bouts that end before a planned move.

## What could we predict without seeing either fighter compete?

Manual and automated eyebrow ratios correlate at 0.620 across 498 participant keys. In 257 of 1,249 bouts the two methods reverse which fighter has the higher ratio. At least one method gives a tie in 47 more. This disagreement precedes any outcome model. Without fresh landmark measurements I cannot attribute it to a particular measurement error.

I fitted logistic regressions for a red-corner win. For each of 1,215 distinct matchups, I removed **all bouts involving either participant**, fitted on the remaining 1,215–1,248 bouts and predicted every meeting of the held-out pair. Each bout receives one prediction per model. The same people appear in other test folds. No tactics, duration, participant identifiers or career outcomes enter as predictors.

| Predictors | Mean squared probability error | Mean log loss | Correct at 50% |
|---|---:|---:|---:|
| Corner intercept and differences in age, weight, height and reach | 0.240561 | 0.673944 | 58.69% |
| Add manual eyebrow ratio difference | 0.239359 | 0.671585 | 58.45% |
| Add automated eyebrow ratio difference instead | 0.240953 | 0.674745 | 58.37% |
| Add both eyebrow differences to baseline | 0.239193 | 0.671240 | 57.41% |
| Both plus reach interactions | 0.239603 | 0.672342 | 57.25% |

Smaller errors are better. The two-ratio model lowered squared probability error by about 0.57% relative to baseline while getting fewer winners right. Giving each fighter equal total weight by averaging their own mean errors gives 0.240277 for baseline and 0.239276 for both ratios. The interaction model adds signed reach difference times the sum of the two manual ratios and absolute reach difference times their signed ratio difference. These particular terms add little here. Many other interactions remain unmeasured.

This is internal validation after exploring the same archive. The folds overlap heavily, models have not been tested on another competition and the photographs need not predate each bout. A small score difference gives little basis for predicting a person from a photograph. Bone projection, eye injury, the prestige of fighting and long-term reproductive consequences are all outside these measurements.

## Reproduce

Run `sh replay_rematch.sh` with curl, sha256sum, uv and elan in this directory. The [replay](replay_rematch.sh) uses the same pinned source and column definitions as [the earlier analysis](ring.py). [Code](rematch.py) · [aggregate results](rematch.txt) · [tests](test_rematch.py) · [Lean](Rematch.lean). Tests check rematches, exclusion of both people, a known logistic prediction and clock calibration. Lean checks the observed ordering by duration, the manual share gap and the within-band allocation identity. It makes no claim about causation.
