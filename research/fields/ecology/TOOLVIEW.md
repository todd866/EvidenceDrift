# What does a request tell the chimpanzee holding the tools?

> **Working reanalysis · open for review.** AI-assisted reconstruction from published percentages and a graph. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Chimpanzee%20tool%20choice). Checking these estimates against supplementary Table S1 would be especially useful.

**The same three helpers offered a stick or straw first about 130 times behind an opaque screen and 130 times with the view restored. The number that matched the partner's task rose from about 70 to 92.** A count of tools offered would miss the change entirely.

In [Yamamoto, Humle and Tanaka (2012)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3295314/), a chimpanzee could reach through a hole to request help. The partner had seven objects. Only a stick could pull in a distant juice container. Only a straw could draw juice from the other apparatus. The researchers recorded what the helper held out first, even if the recipient never took it.

## Follow the same helpers

[Figure 2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4ff3/3295314/c0b2aab630a2/pnas.1108517109fig02.jpg) follows Ai, Cleo and Pal. Each faced 24 trials of each task per block. The numbers below are reconstructions for 144 trials per row.

| View | Any object offered | Stick or straw first | Matched task | Wrong tool | Matched if each graph boundary shifts by up to two trials |
|---|---:|---:|---:|---:|---:|
| Clear initially | 133 | 123 | 84 | 39 | 78–90 |
| Opaque | 140 | 130 | 70 | 60 | 64–76 |
| Clear again | 141 | 130 | 92 | 38 | 86–98 |

With equally frequent tasks, choosing tools independently of the task would average one match per two tool offers. Against that benchmark the opaque block has about five extra matches, the return block 27. The benchmark assumes the decision to offer a tool is also independent of task. It gives no estimate of what the arm gesture alone communicated. The graph includes offers without a request.

Two other helpers matter. Ayumu stood up to look through the hole and continued to distinguish the tasks. Pan often offered a brush. Only the three helpers whose performance changed were retested. The order was fixed and the families were selected for previous helping. Repetition, selection for a change and regression toward earlier performance all complicate a causal interpretation. Treating 432 trials as independent animals would disguise this selection.

## How much information lives in the surroundings?

Imagine a boat crew passing equipment across a narrow deck. When everyone can see a tangled line, a hand held out might be enough. Between boats, a similarly urgent request might elicit plenty of help and still leave the supplier guessing which tool to send. Shared visibility can do some of the work that a more specific signal would otherwise have to do.

In reconstructing a coastal settlement, it matters whether suppliers routinely witnessed the work, learned a regular sequence or had to respond to distant demands. An inventory might count the same number of tools under all three arrangements. These chimpanzee results illustrate why the distinction matters. They cannot establish where human language began or how much early intelligence developed through exchange. Compare [who controlled access](TOOLRANK.md) and [giving without an immediate return](TOOLFIXED.md).

## Checking the reconstruction

I enumerated integer counts that round to the reported offer frequencies and individual percentages of first offers. Each helper had 48 trials. For Pan the reported brush percentage constrains the number of offers. The first two blocks use the five-helper averages before retaining the three returning helpers. The last block admits two assignments with identical pooled totals.

The code reads the blue and yellow sections of each bar against 72 opportunities per task. It adds stick offers in the stick task to straw offers in the straw task. For the opaque block this gives 36 + (65 − 31) = 70. All three graph estimates for total tool offers agree with the percentage reconstruction. The final column allows each cumulative colour boundary to move independently by two counts while retaining the reconstructed totals. These are sensitivity ranges, not confidence intervals.

**One unresolved discrepancy.** Under these assumptions Pal offered a tool on all 48 opaque trials. I checked all 625 possible pairs of stick counts across the two tasks. No standard two-sided Fisher exact probability rounds to the .084 in Table 1. The nearest is .08198022. A different denominator, coding rule or calculation could matter. I could not retrieve supplementary Table S1 to check. The graph comparison does not use this p-value.

## Reproduce

Run `sh replay_toolview.sh` here with curl, uv and Lean 4.36.0. [Replay](replay_toolview.sh) retrieves the figure and checks its SHA-256. [Code](toolview.py) uses hand-entered percentages, panel coordinates and colour thresholds. [Output](toolview.txt) includes the compatible totals. [Tests](test_toolview.py) check rounding, ranges and a second exact probability calculation. [Lean](ToolView.lean) checks only the minimum differences given the graph tolerances.
