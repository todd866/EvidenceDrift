# Where did hundreds of rounds go before the breakthrough?

> **Working reanalysis · open for review.** AI-assisted comparison of two published simulation workbooks. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Crossover%20stages). These numbers describe simulated discoveries.

Imagine two groups working on different parts of a crossing. One has a reliable hull. Another has learned to make a durable joint. A long wait after the first advance could mean that the second technique still needs work, that the groups have yet to meet, or that combining two working parts is difficult.

In [Migliano and colleagues' model](https://pmc.ncbi.nlm.nih.gov/articles/PMC7048420/), two lines of discovery lead to a final combination. **Over 99% of the mean time saved in the coastal comparison comes after the simulation has reached level three on at least one line.** The forest result is even more striking. The fully connected group reaches that stage slightly sooner in the archived runs and then spends about 449 extra rounds there.

## Two parts of the wait

The fully connected treatment shares discoveries with everyone. The other treatment uses observed contact networks for choosing partners and restricts automatic copying to close kin neighbours. Both the choice of partners and the copying rule change. Each row summarises 1,000 runs.

| Setting and rule | Mean rounds below level 3 | Mean rounds at level 3 | Mean total |
|---|---:|---:|---:|
| Forest, fully connected | 7.417–7.610 | 501.905–502.098 | 509.515 |
| Forest, network with kin copying | 7.614–7.815 | 52.849–53.050 | 60.664 |
| Coast, fully connected | 11.185–11.512 | 687.222–687.549 | 698.734 |
| Coast, network with kin copying | 8.197–8.519 | 90.482–90.804 | 99.001 |

These ranges describe the ambiguity left by the archived summaries. They exclude uncertainty from running the simulation again. The forest early advantage could be as small as 0.004 rounds. I would give little weight to its direction. The large difference late in the process survives every compatible reconstruction here.

At the start of round 100 in the coastal simulations, **945** fully connected runs were at level three and **54** had finished. With kin copying the corresponding counts were **178** and **822**. Just one run across the two treatments was still below level three.

This supports taking the late delay seriously in the [earlier deadline comparison](CROSSWAIT.md). The article suggests that rapid sharing can channel effort into a single line of work. The results are consistent with that account. The same level-three score could also describe a population that already has both lines and struggles to combine them. To distinguish these histories I would want the time when each line separately reached level three, who could use each result and when people with complementary knowledge met.

For coastal history, this makes the organisation of complementary work especially interesting. Preserving alternative methods within families could help if [other connections](CAMPREACH.md) bring them together. A group that rapidly adopts one excellent method might still take a long time to solve a problem requiring two. The simulation does not establish that ancient boatbuilding followed these rules or that kin restrictions generally help. It ends at the first combination and leaves [continued practice](INLANDRELAY.md) open.

## Recovering the counts

I combined [Data S1, crossover times](https://pmc-oa-opendata.s3.amazonaws.com/PMC7048420.1/aax5913_Data_file_S1.xlsx) with [Data S2, means and standard deviations by round](https://pmc-oa-opendata.s3.amazonaws.com/PMC7048420.1/aax5913_Data_file_S2.xlsx). The group prefixes follow the [comparison with Table S3](CROSSWAIT.md). I interpret the score as the highest stage attained, an integer from zero through four that cannot decrease. A run stays at four after crossover. The workbooks contain no individual paths.

For row t the number at four is the number of crossover times strictly below t. This start-of-round convention and population standard deviations admit integer counts in all 11,644 rows across four series, with a nondecreasing score history for each series. Counting times up to and including t makes 1,788 rows impossible. The workbook stops at round 2,911. Although some coastal runs continue longer, all have reached at least three by that row. Their remaining waits therefore belong to level three.

For each unfinished run take the deficit from three. The two reported moments and the known number of completions determine the sum D of deficits and the sum B of the number of unordered pairs of missing steps. If z runs are at zero, a at one and b at two, then D = 3z + 2a + b and B = 3z + a. The number below three is D − B + z. Enumerate z subject to nonnegative counts at every level. After row 11 every row has only one solution.

Across consecutive rows keep only transitions where the number below each stage never increases. This permits matching scores in sorted order without any run moving backwards. It allows several discoveries in one round. The calculation tracks the smallest and largest cumulative z over these paths. Summing the resulting bounds on time below three and subtracting from total waiting time gives the table. The original interaction rules might restrict the paths further.

## Reproduce

Run `sh research/fields/ecology/replay_crossstage.sh` with curl, uv and Lean via elan. The [runner](replay_crossstage.sh) downloads both workbooks. [Python](crossstage.py) checks their digests, uses the [prior reader](crosswait.py) and writes the [report](crossstage.txt). [Tests](test_crossstage.py) compare with every histogram of seven scores and a small explicit path enumeration. [Lean](CrossStage.lean) checks the count identity and the coastal 99% inequality given the reconstructed bounds.
