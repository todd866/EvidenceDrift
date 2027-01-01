# How many maternal lines would a late crossing to Sahul have to carry?

> **Working reconstruction · open for review.** AI-assisted comparison of aggregate genetic dates and a model of lineage survival. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Sahul%20maternal%20paths). A revised mitochondrial tree with dated internal nodes would be particularly useful.

Suppose much of the shared Neanderthal ancestry reached the ancestors of the founding population before they sailed to Sahul, the Ice Age landmass joining Australia and New Guinea. Some maternal branches in Australia may already have been thousands of years old. A late crossing can carry old lineages, but it must bring enough distinct families for the surviving branches to make sense.

**I count at least 14 maternal paths in one late-entry scenario. Relaxing the proposed branching pattern lowers that to 11. Leaving out one dating method lowers it to five.** These are requirements on selected lines of descent under explicit assumptions. None estimates a boat capacity, total founding population or number of voyages.

## Count the lines alive at entry

Take 49,422 years before present, the oldest endpoint in the [Ranis single-pulse calculation](RANISCLOCK.md). This deliberately allows zero time for onward movement. The date describes a proposed shared contact episode. It can constrain entry only if that contact preceded isolation and its timing applies to the founders. A [competing chronology](https://pmc.ncbi.nlm.nih.gov/articles/PMC12184710/) spreads contact across generations. Repeating the count at 50,500, 47,000 and 45,000 gives the same 14 under the three-method rule.

We read the [Gandini et al. study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12662211/) alongside its aggregate Table S3. Use the overlap of maximum likelihood, rho and Bayesian skyline intervals as in the [earlier audit](LANDFALL.md). Treat the proposed basal branches as arising directly at their parent split. Assume a single isolated founding cohort and ordinary maternal inheritance. If a branch with descendants in Sahul on both sides split before entry, at least two separate maternal paths must pass through entry. Each may represent many people.

| Selected branches | Why they count at 49,422 years | Minimum |
|---|---|---:|
| P8 and P11 | Lower age endpoints 52,990 and 56,090 years. Each already split. | 4 |
| P5, P6, P7 and P12 | Four other branches if basal at the P root, whose lower endpoint is 59,510. | 4 |
| S and O | Both basal to N in this reconstruction. S already split by 50,680. | 3 |
| M14 | Only one Australian path required. The other sampled sequence is from Saudi Arabia. | 1 |
| M15 and M16 | The proposed common split has lower endpoint 59,910. | 2 |

The study describes the P branches as basal or probably basal. If the four other P branches could still share one stem, they contribute only one required path. The proposed M15–M16 link rests on a single rapidly changing position. If they instead arose separately at the older M root, both still count. Allowing an unresolved younger common stem would remove one requirement. We left other branches out, including M42a and M42c. The previous note now excludes M14 from its local split requirement. All of its reported age windows reproduce unchanged.

The five-path alternative uses only rho and skyline at 49,422 years. The P root and S split can then be younger than entry, and M15 and M16 can still share a stem under the joint topology. Using the constant-size intervals alone gives ten with basal P. For some calendar and clock combinations even the assumed earlier N or M root is unresolved. The [report](mothersahul.txt) flags those cases. The interval overlaps have no calibrated joint coverage. The counts are conditional arithmetic, with no ranking of the clocks.

## What repeated arrivals change

Imagine 65 potential mothers per generation for ten generations, about 290 years at 29 years per generation. This scale echoes one [published arrival schedule](LANDINGS.md), but holding the pool fixed is our assumption. Each new member independently draws a mother uniformly from the preceding generation. We trace every final member back. Losses during subsequent millennia would further limit surviving paths in an isolated population.

At the midpoint, allow new arrivals to occupy some randomly chosen places in the pool of 65. Give each newcomer a distinct maternal path unrelated to any initial path. This favours diversity from further arrivals. The size stays fixed throughout.

| Newcomers at generation five | Chance at least 14 initial paths survive | Chance at least 14 paths survive from both sources combined |
|---:|---:|---:|
| 0 | 4.94% | 4.94% |
| 5 | 2.65% | 13.91% |
| 10 | 1.25% | 27.07% |
| 20 | 0.17% | 56.87% |

**Later travellers can preserve more lines across the settlement while fewer survive from its first inhabitants.** Even without arrivals, increasing the pool to 130 raises the ten-generation chance of retaining 14 to 99.91%. Keeping 65 and requiring only five gives 99.99%. Population growth, kin groups, unequal family sizes and movement between settlements could change the result. Retaining enough distinct paths is necessary but does not guarantee retention of the particular branches in the table.

A coastal network could support delayed reunions, successive arrivals or several independent routes. Another history has a larger founding population followed by rapid growth. The dates alone cannot distinguish them. Old maternal branches surviving today need not have crossed together, and later arrivals need not have displaced everyone. The [distribution of archaic segments](VOYAGES.md) places separate constraints on specific proposed sources.

## Replay

Run `sh replay_mothersahul.sh` here with curl, uv and elan. It also checks the corrected earlier report. The [code](mothersahul.py) uses the [hash-checked aggregate reader](landfall.py). For j lineages already assigned to distinct mothers, the next draw finds a new mother with probability (N−j)/N. Iterating this occupancy rule gives the backward transition matrix. At the arrival step the number of newcomers among surviving paths is hypergeometric. The calculation sums those possibilities directly. [Tests](test_mothersahul.py) exhaustively enumerate small populations and compare a forward pedigree to the backward calculation. [Lean](MotherSahul.lean) checks only the conditional ordering and sum.
