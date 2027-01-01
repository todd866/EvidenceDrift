# What changes when the Basal Eurasian growth rate changes?

> **Working model audit · open for review.** AI-assisted comparison of two public simulation scripts and the accompanying workbook. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Hub%20growth%20rate). The precise settings used to generate the published figure would help resolve which trajectory was intended.

[What happens with linked DNA and estimated ancestry?](HUBLINK.md)

**A large change inside one ancestral branch can have a small effect on the particular comparison we care about.** In the second demographic model, switching one growth rate takes the probability of two basal lineages finding a common ancestor within that branch from 99.73% to 43.77%. For two independent ancestry paths drawn from the [four Bronze Age mixtures](HUBOASIS.md), the effect on that event is under 0.1 percentage point. Estimating the effect on a geographic map would require more than this calculation.

## Checking the archive

We compared the [journal scripts](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM5_ESM.zip) to the [tagged release](https://github.com/leovallini/ValliniHub2024/tree/98e25c0065328907dbbd1ed0d4bcaeca3ac3e597) described on [Zenodo](https://zenodo.org/records/10571649). Both pairs have identical executable Python syntax after parsing. The scripts require a choice of N, the split date in years. We used 41,000 in the simulations and checked the mixture arithmetic at 42,000 and 43,000 as well.

Two labels trade places between [Supplementary Data 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx) and both scripts, on both western branches. For the three-source mixture ending in **b**, the code takes 80% of a 90% western, 10% basal population and adds 20% eastern ancestry. That gives 72% western, 8% basal and 20% eastern. The workbook puts that mixture under **c**. The reciprocal recipe gives 72%, 18% and 10%. The other eight recipes agree. Both affected entries fall below the 75% cutoff so this discrepancy leaves [our earlier figure comparison](HUBERROR.md) intact. We cannot tell which labels were used downstream.

## Where the rates diverge

In [script 2](https://github.com/leovallini/ValliniHub2024/blob/98e25c0065328907dbbd1ed0d4bcaeca3ac3e597/SupplementaryCode2.py#L71-L90), the starting effective size of the basal population is calculated with rate .00160 per generation. The population declaration then uses the western rate .00260. The two rates coincide in script 1. We kept the starting size fixed and tried .00160 in the declaration as a sensitivity check. We cannot infer the authors' intention from these lines.

| Model | Effective size at basal sample | Size just before ancestral split | Analytic probability | Simulated successes / 8,192 |
|---|---:|---:|---:|---:|
| First archive model | 6,706 | 500 | 32.89% | 2,754 |
| Second archive model | 1,983 | 31.93 | 99.73% | 8,170 |
| Second with .00160 | 6,345 | 500 | 43.77% | 3,589 |

These are coalescent effective sizes. They cannot be read as headcounts. Going backwards, size at generation t is the starting size times exp(−rt). Integrating 1/(2 × size) between the basal sample and the split gives a cumulative rate H. The chance of coalescence in that interval is 1 − exp(−H). The archived basal sample is one generation older than the admixture event. The first model also changes dates and other parameters, so only the last two rows isolate the rate.

## What reaches the four groups?

We used the four estimated compositions in Table 11 as hypothetical inputs for both western sources. We added eastern ancestry at 10,000 years and basal ancestry further back at each script's original time, with separate intermediate populations. This preserves the fractions while leaving their historical accuracy open. Basal shares are 1.39–3.79%. For independent paths through separate intermediates, both lineages must enter the basal branch for this particular change to matter. Multiplying their shares by each other and then by the conditional probability difference at admixture gives **0.011–0.080 percentage point** across the possible pairings. Shared recent ancestry can invalidate independence.

We also tracked how often a target lineage coalesces with the Kostenki14 lineage before the western and eastern branches join. Only the western part of each mixture can do so. In model 2 the exact probabilities conditional on western ancestry are 11.03% and 8.34% for the two sources under either basal rate. The basal branch has no path to Kostenki14 in that interval. The [simulation counts](hubsim.txt) fluctuate around those expectations.

The 24,576 independent single-locus genealogies check mechanisms in the published demographic models. We used one haploid sample per target and source combination, one Kostenki14 lineage and two basal lineages per genealogy. We did not reproduce the whole-genome simulations or infer the authors' allele-sharing rankings. Linkage, the use of reference populations and shared errors across comparisons could still change ranking accuracy. These calculations cannot locate an ancestral population on the coast or inland.

Run `sh replay_hubsim.sh` here with curl, uv and elan. [Replay](replay_hubsim.sh) fetches public inputs into temporary storage. [Python](hubsim.py) reads demographic declarations without running downloaded scripts. [Tests](test_hubsim.py) cover mixture labels, size, coalescence and marginal probabilities. [Lean](HubSim.lean) checks the arithmetic and a conditional bound for independent draws.
