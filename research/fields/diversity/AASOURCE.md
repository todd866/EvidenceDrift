# How much hunting can coexist with freshwater food at Buran-Kaya?

> **Working reanalysis · open for review.** AI-assisted reconstruction of a published diet model. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Buran-Kaya%20diet). Independent estimates of the minimum contribution of hunted animals to total dietary protein would particularly help.

**Under the published amino acid model, all three human samples can accommodate 20% of protein from land herbivores alongside 12–16% from aquatic herbivores.** Each also admits a diet with no aquatic foods. Hunting evidence alone cannot distinguish those histories.

**Follow-up.** [Adding bulk carbon and nitrogen](AASPLIT.md) exposes a mismatch for both types of diet under shared protein weights and local herbivore baselines.

[Buran-Kaya III in Crimea](https://pmc.ncbi.nlm.nih.gov/articles/PMC5533724/) preserves a riverbank occupation about 38,000–33,000 years ago. Human collagen nitrogen values of 15.4–16.8‰ exceed even the 11.1‰ at [Tianyuan in northern China](TYFISH.md). Local food webs differ. At Buran-Kaya, a piece of worked mammoth ivory yielded 12.6‰, close to the wolf at 13.0‰. A land herbivore could supply unusually high nitrogen. A piece of ivory cannot measure how much meat people ate.

## Reconstructing the argument

Drucker and colleagues measured nitrogen in glutamic acid and phenylalanine separately. The difference between the two helps distinguish a high starting value in a food web from an increase up the food chain. The authors argue that aquatic contributions above 10% would require avoiding herbivore meat, which would be hard to reconcile with evidence of hunting.

We recovered all 12 numeric entries of Table 3 within 0.4 percentage points from the rounded Table 2 measurements. The six remaining cases give negative shares, consistent with the authors marking them infeasible. Table 3 tries three land diets. Herbivore meat provides none, half or all of the terrestrial contribution. The intermediate diets matter.

![Aquatic share declines as land herbivore protein increases. In the left panel, all three dots at a 20% meat share lie above the dashed line marking 10% aquatic protein.](aasource.png)

Every point along a coloured line reproduces the same measured amino acid difference under [Supplementary Data 4, pp. 8–9](https://pmc-oa-opendata.s3.amazonaws.com/PMC5533724.1/41598_2017_7065_MOESM1_ESM.pdf#page=8). Dots mark an illustrative 20% land meat share. Land plants supply the remainder. All shares below use **total protein** as denominator. The two aquatic columns are alternative scenarios.

| Human sample | Difference (‰) | Aquatic herbivores at 20% land meat | Aquatic carnivores at 20% land meat | Land meat with no aquatic protein |
|---|---:|---:|---:|---:|
| BK3-07-01 | 3.8 | 15.9% | 11.4% | 60.5% |
| BK3-12-01 | 3.3 | 13.3% | 9.6% | 53.9% |
| BK3-11-01 | 3.1 | 12.3% | 8.8% | 51.3% |

The first aquatic scenario requires roughly 64–68% of protein from land plants. Its ecological feasibility depends on plant availability, preparation, storage and seasonal movement. Finding butchered animals at a seasonal camp tells us people hunted there. Moving from that observation to an annual dietary share requires information about meals elsewhere and the number of people sharing each kill. The paper's separate prey model estimates contributions within animal prey categories and supplies no independent lower bound on meat as a fraction of all protein.

## What would exclude an aquatic share above 10%?

The model predicts a difference of −0.8‰ after eating land plants, 6.8‰ for land herbivore meat, 18.6‰ for aquatic herbivores and 26.2‰ for aquatic carnivores. If m, a and b are the respective fractions of the last three foods, the predicted difference is

    D = −0.8 + 7.6 m + 19.4 a + 27 b

For the three printed differences, a land meat share of at least 35%, 28.42% and 25.79% respectively limits the aquatic share to about 10% or less. **A 37% floor suffices for all three even allowing for rounding of each amino acid to the nearest tenth.** This conditional bound covers neither analytical uncertainty nor uncertainty in food web parameters. The authors themselves describe their estimates as indicative and give an error of ±10%. No claim of a statistically detectable dietary contribution follows from crossing 10%.

## Which baseline fits the land animals?

The study starts land plants at −8.4‰ and adds 7.6‰ per step. A [later compilation of vascular plants](https://doi.org/10.1111/2041-210X.13678) gives a mean of −6.6‰. Substituting that value alone lowers the aquatic herbivore results at 20% meat to 3.3–7.3%. But it also worsens the mean absolute deviation of the ten measured herbivores from their expected trophic position of 2, from 0.10 to 0.33 levels. Their mean difference of −1.54‰ as a local plant-eater endpoint instead gives 15.5–19.0%. This last calculation fits the baseline to the same animals and assumes the same step to the next level. They may have eaten different plants from humans.

The original terrestrial interpretation remains plausible. The disagreement concerns how much the amino acid equation excludes. A full diet reconstruction would also need to match absolute isotope values, local aquatic prey and the archaeological record. Applying the Crimean thresholds to Tianyuan would require measurements and baselines from that food web.

## Reproduce

Run `sh replay_aasource.sh` here with curl, uv and elan. [Code](aasource.py) verifies the paper file, parses the two tables and regenerates the [results](aasource.txt) and chart. [Tests](test_aasource.py) check the two parameterisations and boundary cases. [Lean](AaSource.lean) checks exact examples with 970 protein units and the conditional 37% bound. The units are a convenient denominator, with no claim about grams consumed.
