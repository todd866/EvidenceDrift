# When does a network of camps speed up discovery?

> **Working reanalysis · open for review.** AI-assisted audit of published simulation results. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Crossover%20waiting%20times). These are computer runs on networks, not observations of invention by people.

A crew may need a repair before the next tide. A much longer project might depend on preserving several approaches until someone can combine them. **The same network can be less likely to finish first and still save time on average by avoiding very long delays.** That distinction changes how I read a prominent model of innovation among hunter-gatherers.

[Migliano and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC7048420/) simulated two lines of discovery on networks based on observed Agta contacts. A crossover combines advances from the two lines and ends the run. In the kin condition, partners can discover together and automatic copying is restricted to their close kin neighbours. This still allows collaboration outside the family. The [contact files](CAMPREACH.md) alone cannot tell us how instruction worked.

## A reversal in the forest comparison

I read the [published workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC7048420.1/aax5913_Data_file_S1.xlsx), with 1,000 runs per condition. For the forest multicamp network and the single camp used as its comparison, both with kin copying, the averages reproduce the paper.

| Time to first crossover | Forest multicamp, 53 agents | Single camp, 48 agents |
|---|---:|---:|
| Mean rounds | 60.7 | 128.7 |
| Median rounds | 40 | 32 |
| Completed by round 25 | 24.4% | 38.9% |
| Completed by round 100 | 89.4% | 77.2% |
| Still waiting after round 500 | 0.5% | 7.0% |

Draw one run from each column independently. The multicamp run wins **45.4%** of comparisons with half credit for ties. Its mean wait is 68.1 rounds shorter. A long tail of delays in the single camp explains how both can be true. The paper's reported rank statistic near 545,960 matches 545,962.5 comparisons in which the multicamp run finishes **later**, including half the ties. Its small two-sided P value does not establish a lower mean.

The [supplement, Table S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC7048420.1/aax5913_SM.pdf#page=4) provides a separate check on what the statistics measure. The caption describes confidence intervals for differences of means. **Eight of 16 intervals exclude the observed difference of means.** Inverting an approximate two-sample rank test for a location shift reproduces both printed endpoints in 15 of 16 comparisons.

For example, the forest neighbour-copying mean exceeds the kin-copying mean by 116.7 rounds. A normal approximation for the difference of independent simulation means gives 99.9 to 133.5. The median of all cross-sample differences is 33 rounds, with a reconstructed shift interval of 27 to 40, identical to the printed interval. The coastal neighbour versus kin interval remains unresolved. I get 260 to 321 for the shift, compared with 367 to 424 printed. The reconstruction cannot establish the exact software or procedure used. With differently shaped distributions a common shift is itself a poor summary.

## Which advantages survive a different question?

| First network compared with second | Mean saving in rounds | First wins, ties split |
|---|---:|---:|
| Forest multicamp vs single 48, kin copying | 68.1 | 45.4% |
| Coastal multicamp vs single 36, kin copying | 70.0 | 55.5% |
| Forest multicamp vs single 48, neighbour copying | 325.9 | 79.5% |
| Coastal multicamp vs single 36, neighbour copying | 210.9 | 62.6% |
| Forest multicamp, neighbour copying vs fully connected | 332.2 | 82.5% |
| Coastal multicamp, neighbour copying vs fully connected | 182.1 | 62.1% |

The broader result survives several comparisons. Within the two multicamp networks, kin copying also beats neighbour copying in 67.8% of forest comparisons and 87.4% of coastal comparisons. But the fully connected treatment changes partner choice as well as who copies. The single camps differ in size and composition. Neither comparison isolates the effect of granting a family exclusive rights to teach.

## What if work has to stop?

Charge one unit per round until discovery or a deadline, whichever comes first. This counts time spent even when a run fails. At a 50-round limit the forest multicamp group spends 37.17 rounds on average and the single camp spends 32.68. At a 200-round limit the figures are 52.94 and 64.86. In the saved runs the ordering flips between limits of 102 and 103. The gap there is smaller than simulation uncertainty, so the exact crossing deserves little weight. A deadline success rate answers a different question again.

For an account of coastal complexity I would distinguish keeping alternative techniques alive, solving an urgent problem and [passing on the result](INLANDRELAY.md). A connected network that protects against long stalls may be valuable across generations while a familiar local team often solves a short task sooner. This simulation supplies a reason to consider both histories. Its rounds have no measured conversion to tides, years or generations, and it stops before anyone needs to maintain the final innovation.

## Reproduce

Run `sh research/fields/ecology/replay_crosswait.sh` with curl, uv and Lean via elan. The [runner](replay_crosswait.sh) retrieves the workbook and supplement. The workbook notes label both multicamp prefixes as forest. I assigned did to forest and dja to coast by matching all three means per group to the paper. [Python](crosswait.py) verifies both digests. It compares all cross-column pairs without treating a million comparisons as independent observations. Standard errors assume independent simulation draws and use sample variances or the variability of each run's rank against the other sample. They exclude uncertainty about the original networks and behavioural rules.

The [report](crosswait.txt) includes all 24 columns, sensitivity to charging one unit per agent per round, and the interval audit. The shift calculation uses pooled tie correction after translation, a half-unit continuity correction, normal critical value 1.96 and a half-round search grid with rounded endpoints. [Tests](test_crosswait.py) check pair counting, capped waits and shift symmetry. [Lean](CrossWait.lean) checks the observed reversal and proves the increment rule for the capped wait. This is a reanalysis of archived outcomes. It does not rerun the original model.
