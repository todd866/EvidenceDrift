# Does a higher win rate mean a face can take a blow?

[What does a successful takedown tell us about the face?](ATTEMPTS.md)

> **Working reanalysis · open for review.** AI-assisted calculations from a public sports dataset. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Fighting%20outcomes%20and%20loss%20counts). A crosswalk between the dates and competition coverage of the loss counts would help.

A fighter could win more often by avoiding a blow, by keeping an opponent on the ground or by continuing after a hard impact. Those histories have very different implications for the evolution of facial bones. **In these records a facial proportion predicts some variation in career wins. The evidence that the advantage comes mainly from withstanding blows is weak.**

I used [Caton, Hannan and Dixson (2022)](https://doi.org/10.1002/ab.22027), Studies 1 and 2, which analyse the same 520 male professional fighters. Their width-to-height ratios use photographs with an eyebrow or eyelid landmark. Neither measure tells us how far the bony brow projects, its strength, or how often someone was struck there. The authors use losses by knockout or technical knockout as a proxy for resistance to blunt trauma and report evidence for grappling performance. I asked how these outcomes contribute to the association with winning.

## Where the difference in wins appears

For the 413 fighters with all seven controls recorded, I fitted win percentage against each ratio separately, adjusting for age, reach, leg reach, debut date, total fights, weight and height. The units are percentage points per one standard deviation of the ratio in this sample. Each component uses the same fighters and regression weights. A positive contribution means fewer losses or draws per fight at a higher ratio.

| Facial measurement | Win share | KO or TKO | Submission and decision | Draw | Unreconciled | KO or TKO range under reconciliations |
|---|---:|---:|---:|---:|---:|---:|
| Manual eyebrow | 1.520 | 0.429 | 0.953 | 0.131 | 0.007 | 0.094 to 0.715 |
| Manual eyelid | 1.156 | 0.566 | 0.632 | 0.084 | −0.126 | 0.251 to 0.751 |
| Automatic eyebrow | 0.999 | 0.212 | 0.848 | 0.081 | −0.141 | −0.236 to 0.581 |
| Automatic eyelid | 1.003 | 0.508 | 0.595 | 0.049 | −0.148 | 0.127 to 0.805 |

These are accounting identities up to rounding. The manual eyebrow win slope has a 95% bootstrap interval of 0.58 to 2.40 points. For the recorded knockout component it is −0.28 to 1.05. Restricting to the 347 complete records whose loss counts add up gives 1.31 and 0.39 points respectively. Dropping records can itself select a different group.

## Why the totals matter

In the [archived file excluding retired fighters](https://osf.io/download/7r2mg/), wins, losses and draws sum to total fights in every row. The three ESPN-labelled loss counts sum to the reported losses in 439 rows, exceed them in 60 and fall short in 21. In two, knockout losses alone exceed total losses. The paper describes data from UFC and ESPN. Different coverage, timing or classifications could matter. These observations do not establish which source is correct.

I held total losses fixed and made the fewest count changes needed to allocate every loss to the three categories. When the sum is too high, subtract only. When too low, add only. For each fighter, vary the knockout count across every compatible value. The sign of that fighter's regression weight determines which endpoint maximises the knockout contribution. The last column gives the resulting extremes. This stress test excludes cancelling errors, changes to career totals and a genuine fourth category. None of the archived counts was edited.

For the manual eyebrow ratio even the highest compatible contribution is below half the sample win slope. That conclusion changes with the landmark. It is also sensitive to resampling. Twice the upper contribution minus the win slope is −0.09 points with a 95% bootstrap interval of −1.15 to 0.91. There is little basis for a population threshold here.

## Does the grappling signal stand apart?

Using each available pair of variables to construct the correlation matrix reproduces the manual eyebrow partial correlations in [Table 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC9544882/#ab22027-tbl-0007) for total takedowns (0.139), takedowns per 15 minutes (0.107) and knockout losses (−0.059). These are correlations with the published variables, distinct from the per-fight accounting above.

The 332 fighters with all five selected performance measures and all controls allow a paired comparison. Their manual eyebrow partial correlation is 0.100 with takedown rate and 0.071 with significant strikes landed per minute. The difference is 0.029, with a paired 95% bootstrap interval from −0.154 to 0.196. Switching to automatic eyebrow measurement gives −0.008 for that difference. This subset does not clearly distinguish a stronger association with takedown rate. Study 3 examines bouts and grappling accuracy, a separate question.

I resampled fighter rows 5,000 times for each analysis, refitting the controls and keeping outcomes together. Intervals are exploratory percentile ranges. Shared opponents, career selection, missing records and comparisons across several measures limit interpretation.

## Back to the historical question

A community could reward success in public contests without routinely rewarding the ability to absorb a blow to the brow. Grappling, avoidance, training and matchmaking could change who wins. A protective brow could also spare an eye without changing the result of a bout. The [impact simulations](PITCH.md) and [historical accounts of public contests](BOUTS.md) address different parts of that history. To connect them we would need measures of bone projection, exposure and injuries within a known set of contest rules. This sample gives no basis for reading individual behaviour or the politics of a population from facial appearance.

## Reproduce

Run `sh replay_grappling.sh` here with curl, uv and Lean via elan. The [script](replay_grappling.sh) retrieves the public file temporarily. [Python](grappling.py) checks its hash and reads selected numeric fields. [Results](grappling.txt) · [tests](test_grappling.py) · [Lean](Grappling.lean). Lean verifies the feasible knockout interval under the stated editing rule. The tests compare the interval with exhaustive small cases and the regression weights with direct least squares.

Source credit to Caton, Hannan and Dixson, [OSF project](https://osf.io/scde7/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). New aggregate analysis. No photographs, names or individual records reproduced.
