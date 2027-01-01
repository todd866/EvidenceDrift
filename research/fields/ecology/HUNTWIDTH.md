# Who makes a community a generalist?

> **Working reanalysis · open for review.** AI-assisted reconstruction of published aggregate results and an extension to recorded zero returns. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Hunt%20width). No individual records are distributed here.

A hunter bringing home a large animal occasionally and another returning with small catches reliably could contribute similar average amounts. On days with a catch their returns would look very different. A community that shares food can draw on both schedules. Even knowing the distribution of successful catches leaves a central political question open. Who carries the costs between successes?

Across **ten study sites with recorded zero returns**, the correlation between the spread of returns at a site and the fraction of that spread associated with hunter identity is **0.72 on successful trips and 0.33 including recorded zeros**. The hunters are held fixed. This is a descriptive comparison of two questions. Neither correlation measures the diversity of prey, skills, diets or recipients.

## Reconstruct the narrower question first

[Costa-Pereira (2026)](https://doi.org/10.1002/oik.11986) explicitly studies successful harvest mass and acknowledges the limits of this dimension. I independently implemented the stated filters using [Koster and colleagues' cchunts](https://github.com/rmcelreath/cchunts/tree/32f45a5f14cd65aed76dbd89381f7604a236ce0d). Treat each of 40 data tables as a sampling unit, retain group type Independent, require at least six positive harvests per local forager ID and at least seven qualifying IDs per table. Call the retained tables sites. Take log(1 + kilograms) for each row.

The reconstruction matches 8,058 positive rows and 12 sites. Those rows have 8,056 distinct site and trip keys. There are **197 site and forager keys**. Counting distinct forager numbers across tables without their site labels produces exactly the published 147. The [package merger](https://github.com/rmcelreath/cchunts/blob/32f45a5f14cd65aed76dbd89381f7604a236ce0d/R/utilities.R) distinguishes local IDs by dataset. This is a plausible explanation for the count discrepancy. It does not establish how the original count was produced, identify unique persons across studies or show an error in the site estimates.

At each site let X be the variance across rows and B the variance across those same rows after replacing each return with the corresponding hunter's mean. The average B/X is 0.238, range 0.034–0.542, consistent with the paper. Regress B/X on X with an intercept. The largest site supplies 83.8% of positive rows.

| Same 12 sites and qualifying hunters | Successes | Add recorded zeros |
|---|---:|---:|
| Rows | 8,058 | 15,565 |
| Mean B/X | 0.238 | 0.193 |
| Pearson r across sites | 0.635 | 0.322 |
| Equal-site slope | 0.168 | 0.041 |
| Range after dropping any one site | 0.084–0.206 | 0.0006–0.199 |
| Slope weighted by row count | 0.263 | 0.104 |
| Equal-site slope after subtracting expected random fraction | 0.190 | 0.048 |

For random reassignment of a site's fixed returns to N slots in K nonempty hunter groups, the expected B/X is (K−1)/(N−1). A random group mean of size n has variance X(N−n)/(n(N−1)) about the site mean. Weight by n/N and sum. This accounts for chance variation of sample means under exchangeability. It leaves timing, effort and the shared use of X in both axes unresolved. The positive slope survives each omission and this adjustment in the success sample. Ten or twelve sites give little precision about the change in slope. These checks do not reproduce the paper's mixed models or estimate a causal effect.

## Where the variation comes from

Reintroduce recorded zeros for the same people. Within a site, a hunter's mean transformed return equals success frequency times mean transformed return on successes. Write these factors as p + u and m + v, where p and m are site averages weighted by each hunter's number of retained rows. The difference from p × m is m × u + p × v + u × v.

Averaging across sites, the variance of the frequency term accounts for **4.83 percentage points** of total variation, the conditional size term **11.01**, twice their covariance **2.43**, and the net change upon adding their product of deviations **1.07**. The last term includes covariances. Rounding aside, the four sum to the 19.35% between-hunter share. Only two sites have negative covariance below −10⁻¹². A universal tradeoff between frequent small returns and rare large ones would be a poor default here. Different access, reporting, experience or trip length could also move both factors together.

Two sites contribute no observed zeros for these hunters. The ten-site comparison above omits both from both calculations. Recording practices could still differ, and selecting on six successes can exclude infrequent participants. These data describe independent hunting returns before any reconstruction of sharing. They cannot establish household provisioning, task specialisation or the organisation of a Pleistocene community.

## Back to the shore

At [Abdur](REEFCLOCK.md), even the temporal overlap of different tool deposits is uncertain. Suppose perfect dating could place all the tasks in one community. A wide range of remains would still be compatible with generalists switching tasks, specialists pooling food, or both over different seasons. A shoreline with dependable gathering and intermittent large catches might support long apprenticeships if food crosses households during lean spells. The strongest next observation would link attempts, including empty ones, to effort, task changes and transfers over time. That would tell us who could afford to specialise.

## Replay

Run `sh replay_huntwidth.sh` here with curl, uv and elan. The [runner](replay_huntwidth.sh) fetches a temporary archive pinned by commit and SHA-256. The R reader warns about unused dates. [Python](huntwidth.py) reads only four analysis columns into each frame and emits the [aggregate report](huntwidth.txt). [Tests](test_huntwidth.py) check local keys, inclusion, an enumerated permutation null, the variance decomposition and slopes. [Lean](HuntWidth.lean) checks only the product identity in integer ticks and a simple equal-return example.
