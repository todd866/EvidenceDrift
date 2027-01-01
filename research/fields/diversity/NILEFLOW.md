# Can later movement reverse the genetic signal of an exit route?

> **Working simulation · open for review.** AI-assisted comparison of synthetic demographic histories. The population labels specify assumptions. All genomes are simulated. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Nile%20flow).

[Did the geographic contrast already exist at the exit?](NILESPLIT.md)

**A southern exit followed by movement back into the north can give the northern sample more matches outside Africa. The same model misses which matches become common.** A northern exit alone also misses that second feature. Counting both kinds of match makes this a harder history to explain.

[Pagani and colleagues](https://doi.org/10.1016/j.ajhg.2015.04.019) proposed a predominantly northern exit. They considered early return migration and argued that their ancestry masking would likely remove much of that signal. Our [audit of their figures](NILEMASK.md) found an informative contrast. In the pooled Tuscan and Han Chinese comparison, approximately 36.4% of Egyptian-only types appeared at least once versus 22.8% of Ethiopian-only types. Only 2.6% of Egyptian-only types exceeded 10% frequency versus 4.5% of Ethiopian-only types. Here “only” means present in just one of the three African comparison panels at a block.

![Comparison of Egyptian minus Ethiopian matches under four scenarios and two genetic marker filters. Only the published bars point in opposite directions.](nileflow.png)

## Two ways to get a northern lead

Each number below is the Egyptian percentage minus the Ethiopian percentage, in points. Positive values favour the northern panel. We run two filters because nearby variants can track one another closely by one measure of genetic association and weakly by another.

| History | Seen, D′ | Above 10%, D′ | Seen, r² | Above 10%, r² |
|---|---:|---:|---:|---:|
| Southern exit | −9.38 | −6.00 | −7.37 | −5.02 |
| Southern exit, then return to north | +5.80 | +6.92 | +1.35 | +2.97 |
| Northern exit | +9.38 | +6.00 | +7.37 | +5.02 |
| Northern exit, then return to north | +22.71 | +16.77 | +11.51 | +6.49 |
| Published contrast, same target for both filters | +13.63 | −1.94 | +13.63 | −1.94 |

The southern exit with a return gives a clear reversal for presence under D′. Under r² its +1.35 point difference has a Monte Carlo standard error of 1.44 points. The two runs give +4.49 and −2.01. Sending the return into the southern panel instead can likewise erode a northern lead. Swapping labels in the absence of a return reverses the signs exactly by construction.

The mismatch goes deeper than signs. Under D′ the southern exit with a return gives 74.5% and 68.7% presence, both far too high. Under r² it gives 23.3% and 21.9%. Even before the return, the stricter filter yields 3.05 African types per block and 64% shared across all three panels, compared with 2.27 and 73% in Figure 2A. We cannot rank routes by how often a single bar points the right way.

## What kind of return?

* **Early ancestry retained in the sample.** The table sets a 20% pulse from a common population outside Africa into the northern branch before the external populations separate. It allows that ancestry to survive subsequent sampling. Removing it perfectly would instead favour the no-return comparison. We chose the pulse size to test sensitivity. It is not an estimate of migration.
* **Later ancestry left after imperfect masking.** In a separate exercise we replace up to 12 of 40 retained northern chromosomes per block with distinct draws from one present-day external branch. With a southern exit and eight replacements, r² gives a +15.39 point presence gap, close to the observed +13.63. But it gives +9.88 points for frequent matches, opposite to the observed −1.94. Also replacing four southern chromosomes reduces the gaps to +4.09 and +2.16. These swaps bypass the actual local ancestry classifier and cannot establish how often it errs.

A [Southwest Asian hub](OOAHUB.md) could send people in multiple directions. This experiment makes a specific demand of that account. It must explain why the northern panel has many more rare matches without also leading in the high-frequency bin. Local population structure, which groups were sampled, later losses of diversity and the handling of rare variants deserve scrutiny before reading a crossing location from that contrast. The observed tail itself has uncertain sampling variation.

## How we generated the comparison

We simulate 40,000 independent 1,500-base windows for each of three histories in msprime, split across two seeds. The founder branch is either the northern or southern proxy. The other northeast branch joins it 2,600 generations ago and a western comparator joins 3,700 generations ago. The external founder leaves 2,100 generations ago, receives a smaller effective size of 2,000 and splits into three branches 1,400 generations ago. Other effective sizes are 15,000. The optional return occurs 1,650 generations ago. At an illustrative 29 years per generation, the founding and return events are about 61 and 48 thousand years ago. Rates of recombination and binary mutation are 1 and 1.25 per hundred million bases per generation.

We draw 40 chromosomes per African panel and compare against 100 from each of two external branches. An additional 200 from a third branch join marker discovery. We take the first greedy set of three to six variants with every pair meeting either absolute D′ ≥ 0.8 or r² ≥ 0.8, running each rule separately. We classify types by their presence in the African panels, then count matches in the pooled 200. This approximates the [supplement's S5 design](https://pmc-oa-opendata.s3.amazonaws.com/PMC4457944.1/mmc1.pdf) with fewer discovery populations and different sample sizes. The filters are sensitivity choices. Neither reproduces Haploview, the exact block boundaries, or the real sampling and masking process. We also try 30 versus 50 and 50 versus 30 chromosomes in the two northeast panels.

[Simulation error](nileprecision.txt) uses the per-window contributions to the difference of two ratios, keeping both panels together. It measures finite simulation noise conditional on these assumptions. It excludes historical and empirical uncertainty. These histories encode ancestry relationships, with no explicit river, coast, bottleneck location or travel behaviour.

## Reproduce

Run `sh replay_nileflow.sh` here with uv and elan. The [script](replay_nileflow.sh) regenerates synthetic windows in a temporary directory, compares the [report](nileflow.txt), [precision estimates](nileprecision.py) and chart and runs [tests](test_nileflow.py). In the [simulation](nileflow.py), N and S label the founder proxy. “Return” defaults to the northern recipient. The two late replacement counts refer to the northern and southern panels respectively. [Lean](NileFlow.lean) checks only the arithmetic implication that a lead in overall presence alongside a deficit in the frequent tail requires a larger lead among lower-frequency matches. It does not validate the demographic assumptions.
