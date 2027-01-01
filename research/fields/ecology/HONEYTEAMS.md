# When do younger collectors work beside adults?

> **Working analysis · open for review.** AI-assisted reading of published figures. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Honey%20teams). The plotted denominators remain unresolved. All crew allocations below are hypothetical.

A community can keep a dangerous job in experienced hands and give newcomers a route into it through easier work. That history requires some way for knowledge to cross between teams. Counting adults and children in the same kind of work tells us surprisingly little about when they meet.

[Hooper and colleagues (2015)](https://doi.org/10.1098/rstb.2015.0008) describe Jenu Kuruba honey collecting in South India. Figure 7 shows adult men alone on giant Asian bee trips. With western-sized bees the five-person crews look almost ideal for learning across ages. Half the places go to younger participants. **Even that split allows every crew to be separated by age.** The accompanying sales figure puts a limit on mixing in the other direction.

## First check what the bars can count

The [published PDF, methods and pp. 7–8](https://gurven.anth.ucsb.edu/sites/secure.lsit.ucsb.edu.anth.d7_gurven/files/sitefiles/papers/hooperetal2015philtrans.pdf) describes 109 recent trips, a mean party size of 3.0 and SD 1.8. A mean rounded to one decimal implies 322–332 participant appearances. Table 1 gives 436 observations for the role model. That is four times 109, with four possible roles. Expansion into alternatives is one possible explanation. The methods describe the reporting person's principal role. I could not verify the model input or the supplement.

I read the coloured rectangles directly from the PDF. Suppose each trip appears under one bee type, each participant appears once per trip and bars are unweighted shares. For each bar I looked for integer counts adding to group size times trips.

* Allowing every segment to differ by 0.1 percentage point still requires **at least 207 trips** across Figure 7. A literal reading fails. Weighting, overlapping records, different subsets or figure construction could matter.
* At half a percentage point the minimum drops to 95. Requiring 109 trips, the rounded mean and sample SD, and the reported 13 large stinging-bee trips leaves 32 possible pairs of total participants and sum of squared party sizes. The [output](honeyteams.txt) gives an example. This tolerance is a sensitivity choice, far larger than the precision of the PDF geometry.
* At one point even the number of five-person western-sized bee trips can change. One feasible example has eight. The following reconstruction uses the half-point assumption.

## Two ways of filling the same places

Five other large stinging-bee bars need at least one trip each. That leaves at most eight for this bar. Only six fit, with 14 men and one woman aged 16 or older, plus 15 boys under 16. Here are possible numbers of adults on each trip.

| Arrangement | Adult counts | Trips spanning both ages |
|---|---|---:|
| Separate | 5, 5, 5, 0, 0, 0 | 0 |
| Frequent contact | 5, 2, 2, 2, 2, 2 | 5 |
| Every trip mixed | 3, 3, 3, 2, 2, 2 | 6 |

Figure 8a shows zero mean sales value for western-sized bee groups of six through eight. Figure 8c shows positive value for parties containing five adult men. If the panels use the same trips, zeros are exact and sales are nonnegative, at least one five-person party consisted entirely of adult men. That excludes the last row. The other rows illustrate age margins only. Enumerating all placements with at least one all-men crew gives **0, 2, 3, 4 or 5** mixed trips. One mixed trip alone cannot supply a multiple of five younger places.

There is also a limit on how much sale value could have come from mixed-age work. The five-men mean is 26.967 PDF points high on the same scale as the five-person mean of 14.022. Even a single observation in the first bin accounts for at least 26.957 out of at most 6 × 14.032 units of total bar height, allowing 0.01 point error. **Less than 68%** remains for all other five-person crews combined. With two observations in that bin the ceiling falls below 36%. These are upper bounds. The calculation uses no assumptions about who kept the proceeds.

## What might travel between teams?

People could learn to judge a site on a low-risk trip, prepare equipment at home and join a dangerous expedition years later. A collector excluded from that expedition could still have taught its members. Conversely, someone present on many trips might never handle the most demanding task. Failed trips may be particularly instructive. Seven of the 13 large stinging-bee groups returned without sellable honey.

For a [coastal gathering place](CAPEHARVEST.md), I would carry forward the distinction between access to the catch, access to the work and access to instruction. A household that controls the last two could sustain a specialist tradition even while food circulates widely. This contemporary case supplies no ancient participation rate. An aggregate cross-tabulation of crew ages by trip, task and outcome, with the weighting rules, would resolve much more than the pooled chart.

## Reproduce

Run `sh replay_honeyteams.sh` here with curl, uv and Lean 4.36.0 via elan. The [script](honeyteams.py) pins the paper by SHA-256, reads vector shapes with PyMuPDF 1.26.5 and retains one allocation per attainable set of moments. [Tests](test_honeyteams.py) check the extraction, allocations and bounds. [Lean](HoneyTeams.lean) checks the mean-size implication and the conditional sales inequality. Neither verifies the underlying records.
