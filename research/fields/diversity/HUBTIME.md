# When does the genetic map favour the Gulf?

> **Working reanalysis · open for review.** AI-assisted study of age, geography and later movements. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Hub%20timing).

[Does the gradient reach the earliest groups?](HUBHOLDOUT.md)

[Which hub predicts a missing region?](HUBBLIND.md)

[What did Gulf communities make locally during this interval?](BAHRA.md)

**The clearest Gulf advantage comes from groups dating to 5,000–10,000 years ago.** Among the eleven older groups the Levant reference leads, weakly. Neither observation dates the origin of the gradient. Even the oldest group mean falls nearly ten millennia short of the proposed 70,000–45,000-year hub.

[Vallini and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC10963722/) recognise that later expansions could carry a genetic component far from its source. We ask how the dates of the available samples affect our earlier [Hormuz and Levant comparison](HUBBASAL.md). We use their corrected allele sharing with Kostenki14 (KB). Under their model a higher positive correlation of KB with route distance fits a proposed source better.

![Hormuz and Levant distance against allele sharing in two age ranges. The upper panels highlight two Iron Gates groups.](hubtime.png)

| Group mean ages | Groups | Hormuz | Levant | Iranian uplands |
|---|---:|---:|---:|---:|
| All including present day | 81 | .339 | .225 | .341 |
| Ancient only | 54 | .798 | .421 | .810 |
| Ancient through 5 ka | 26 | .364 | .364 | .490 |
| Over 5 through 10 ka | 17 | .905 | .068 | .913 |
| Over 10 ka | 11 | .693 | .766 | .704 |

Removing one group at a time from the oldest eleven gives a Hormuz minus Levant gap from −.143 to +.063. In the 17 intermediate groups it stays between +.739 and +1.031. The six oldest groups are all European, followed by a gap between 29,800 and 15,411 years ago. We cannot watch a centre move by comparing successive rows.

## A strong gradient and an uncertain location

The Romanian and Serbian Iron Gates groups sit at the high end of KB. The region has its own [history of contacts between hunter-gatherers and farmers](https://www.pure.ed.ac.uk/ws/portalfiles/portal/56097223/MathiesonEtalN2018TheGenomicHistoryOfSouthEasternEurope.pdf). Excluding both groups leaves a Hormuz correlation of .796 and a **negative** Levant correlation of −.681. That strengthens the directional contrast. It also makes the case for a distinctive radial pattern much weaker.

To see why, leave out one occupied 10° geographic block at a time, fit a regression on the remaining groups and predict the held-out scores. Among the 17 groups, pooled prediction error is .495 outcome standard deviations for Hormuz distance and .861 for longitude alone. Without the western pair the errors are .879 and .937. A simple east–west trend becomes nearly as useful. Scores are normalised separately for each subset. Slopes are unrestricted here, so even a reversed slope can predict well. Site selection used the full data.

## How much does age alone reproduce?

Across the 54 dated groups the difference in correlations is .377. Standardise each distance and KB across those groups. Multiply the difference in standardised distances by KB and average. Replacing KB with its age-band mean contributes **.292** to the gap. Deviations within bands contribute .084. The bands end at 5, 10 and 20 ka. The between-band contribution ranges from .243 to .343 under five other partitions. It captures geography, sampling and ancestry differences associated with time together.

I randomly reassigned the observed KB values among locations within each age band 20,000 times. That preserves which regions were sampled at each period. In a separate control I allowed all dates to mix.

- Within bands, 12.3% of shuffles equalled or exceeded the observed gap. Across all dates, only 0.46% did.
- In an independent batch within bands, 11.6% reached the gap, 0.07% reached the Hormuz correlation itself and 0.045% reached both. Age composition reproduces much of the **relative lead** more readily than the full association.
- Within the 17 intermediate groups, only 11 of 20,000 shuffles reached their gap. None reached the Hormuz correlation.

These are descriptive randomisations. Related histories, uneven dating and selection of the sites limit exchangeability. The rates have no interpretation as probabilities of ancient settlement.

## Could a later expansion leave this pattern?

For each of 20,000 simulated histories per scenario, assign the 54 dated groups a score of .6 times standardised distance plus .8 times independent standard normal noise. Use the first location for groups older than 10 ka and the second for younger groups. Standardise the combined distance vector once. These scenarios impose changes in geographical association without simulating genomes or estimating actual migration rates.

| Earlier → later distance source | Hormuz leads Levant | Gap reaches observed size |
|---|---:|---:|
| Levant → Levant | 0.045% | 0% |
| Levant → Ganj Dareh vicinity | 79.9% | 1.87% |
| Levant → Hormuz | 98.5% | 24.1% |
| Hormuz → Levant | 9.6% | 0.005% |
| Hormuz → Hormuz | 99.9% | 67.2% |

A persistent Hormuz gradient reaches the observed gap more often than the switching scenarios under these assumptions. The result depends on the age structure. If each band instead inherits its observed mean and standard deviation in expectation, even a persistent Levant gradient yields a Hormuz lead in 92.7% of draws, though none reaches the observed gap. That version deliberately borrows the age pattern we are trying to understand.

I would keep a Gulf–upland network in the reconstruction. A later population expansion could preserve, amplify or redistribute an older signal. The genetic map provides limited guidance on when a coastal economy became important or where its knowledge originated.

## Reproduce

Run `sh replay_hubtime.sh` here with uv, curl and Lean via elan. The [input reader](oahub.py) checks both hashes. [Route settings](OOAHUB.md) use the −80 m threshold, fivefold water cost and western fraction above 75%. [Analysis](hubtime.py) · [all results and age sensitivities](hubtime.txt) · [tests](test_hubtime.py) · [Lean](HubTime.lean). Lean verifies the decomposition of a sum of products for a band in scaled integer units. It makes no historical inference.
