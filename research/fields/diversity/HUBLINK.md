# A genetic ranking can survive while the map loses most of its comparisons

> **Working simulation · open for review.** AI-assisted analysis of published summaries and synthetic linked DNA. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Linked%20hub%20simulation). An archived scoring pipeline with the original simulation outputs would let us compare implementations directly.

**The simulated ancestral sources ranked in the expected order in all 16 comparisons under both growth rates. Yet just six comparisons under the archived rate and four under the alternative retained both groups after ancestry estimation.** Every input mixture qualified. A method can therefore distinguish sources among the groups it retains while leaving little geographic evidence where the routes diverge.

This is relevant to [our comparison of an Iranian upland point with access to Hormuz](HUBCONTRAST.md). Only four of 54 ancient groups changed route. The published genetic summaries place two of those four particularly close to the inclusion threshold. Neither the simulations nor the threshold calculation tell us which route people used.

![Four groups need 0.244 to 1.188 percentage points more basal ancestry to reach the cutoff. The two simulated panels retain 16 and 12 comparisons with the basal share given, six and four with it estimated.](hublink.png)

## Sensitivity in the published data

In [Vallini et al.](https://doi.org/10.1038/s41467-024-46161-7), a group needs at least 75% estimated western ancestry to enter the map. We reconstructed the four shares from [Tables 3, 10 and 11](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx) using the [previously checked references](HUBPROXY.md). Hold Tianyuan sharing and the reference choices fixed. How much more estimated Basal Eurasian ancestry would bring each group to exactly 75%? Any further increase would exclude it.

| Group | Western estimate | Basal estimate | Increase to boundary, percentage points |
|---|---:|---:|---:|
| DashtiKozy | 79.77% | 1.39% | 1.032 |
| Dzharkutan | 76.13% | 3.79% | 0.244 |
| Kashkarchi | 77.09% | 2.60% | 0.453 |
| SappaliTepe | 81.40% | 3.22% | 1.188 |

In the linear part of the correction, increasing the basal estimate also increases the inferred eastern contribution to keep Tianyuan sharing unchanged. If E, W and B are the eastern, western and basal reference scores for Tianyuan, the western share falls by (E − B)/(E − W) times the basal increase. The multiplier is 4.62 for the first three groups and 5.39 for SappaliTepe. These are local sensitivities. The workbook does not establish the size of the actual estimation errors.

## A separate experiment with known ancestry

We took each group's published three fractions as hypothetical mixture probabilities, once on each of two western branches. This makes eight targets and 16 cross-branch pairs. The branches differ by about 1,000 years of shared history with Kostenki14. We followed [the second archived demographic model](HUBSIM.md) and varied the basal growth rate. Each run has its own random genealogy and mutations. Neither represents the actual genomes of these people.

| Full 3.072 Gb per run | Archived .00260 | Alternative .00160 |
|---|---:|---:|
| Correct order before filtering, estimated shares | 16/16 | 16/16 |
| Pairs passing when both western shares are given | 16 | 16 |
| Pairs passing with basal share given and eastern share estimated | 16 | 12 |
| Pairs passing with both shares estimated | 6 | 4 |
| Mean corrected Kostenki14 sharing difference | .01135 | .01122 |

Under the archived rate, three targets on one branch and two on the other passed. Under the alternative, two on each passed. Changing the African proxy to a sampled basal population left the same counts. Giving the true basal mixture probabilities helped more. The synthetic multiplier was about 2.68 in both runs, considerably smaller than in the workbook. We cannot transfer these simulated exclusion rates to ancient populations.

To check ranking on less sequence, we split each run into eight disjoint sets of 384 Mb. The estimated scores ordered 126/128 and 124/128 comparisons correctly before filtering. The comparisons share references and targets. We also resampled whole segments jointly across all groups 2,000 times per run. The central 95% of the differences between runs in mean corrected score gap stretched from −.00385 to +.00431. For the fraction of pairs retained it stretched from −.8125 to +.625. These broad ranges give little reason to attribute the difference between six and four to the growth rate. They capture segment variability conditional on the simulated panels.

## Model choices and limits

Each run uses 1,024 independent 3 Mb segments, with recombination inside each segment. We simulated 81 diploid individuals including 3, 8, 2 and 9 per target branch in group order, one each for Kostenki14, Tianyuan and Ust’-Ishim, four Sunghir and ten each for eastern, African and basal references. The modern target sampling times follow the simulation design. They differ from Bronze Age burial dates. The panel omits close kinship, missing sites and ancient DNA damage. Neutral binary mutations occur at unique positions. We pool expected shared derived counts across sites using allele frequencies, averaging over random allele calls. Only comparisons between distinct groups enter the scoring.

Our primary score divides shared counts by the reference's derived count. This keeps the denominator fixed across targets for a given reference. We infer basal ancestry from Ust’-Ishim sharing against the mean for Kostenki14 and Tianyuan, then use Sunghir and the eastern reference for the Tianyuan correction. The [report](hublink.txt) also shows the result of dividing by each target's count instead. No pair passed under that convention with the same proxy correction. This sensitivity matters because the simulation includes samples of very different ages. It is an alternative diagnostic and we do not claim to have reproduced the original group's full scoring pipeline. The simulations test ranking and selection, with no geographic coordinates assigned to a synthetic lineage.

Run `sh replay_hublink.sh` here with curl, uv and elan. The [replay](replay_hublink.sh) fetches public inputs and reruns the [generator](hublink.py), [analysis](linkscore.py), [figure](linkplot.py), [tests](test_hublink.py) and [Lean proof](HubLink.lean). Lean checks a conditional amplification bound for scaled nonnegative inputs. The report uses nan when no eligible pairs exist.
