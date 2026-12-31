# Would the younger hunting party leave heavier brows?

[Would another view change the brow grade?](SCORES.md)

> **Working reconstruction · open for review.** AI-assisted reweighting of published skeletal scores. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Adult%20brow%20scores). Independent estimates of age and sex at actual burial sites would change this comparison most.

[An Iglulik account](../ecology/RESERVES.md) describes younger men travelling inland to hunt caribou while older men often stayed near the coast or a fishing lake. That suggests a way to get different samples from one community. But does age alone give us the direction we would need to explain more prominent brows inland?

**I would put little weight on age alone as an explanation for that direction.** In the skeletal series below, younger men less often have high central brow grades than middle-aged men. They look much like men in their sixties and seventies on that measure. Increasing the proportion of men in the younger sample changes the result, especially at the upper rim of the eye socket.

## Compare people of the same sex first

[Houston and colleagues](https://doi.org/10.1007/s00414-025-03568-1) visually graded skulls from two South African collections. The glabella is the central brow between the eyes. The supraorbital margin is the upper edge of the eye socket. A higher grade on the first describes greater prominence, and on the second a blunter margin. Grades do not measure bone thickness, projection in millimetres or impact resistance.

I combined adjacent decades from [supplementary Tables S3 and S4](https://pmc-oa-opendata.s3.amazonaws.com/PMC12532765.1/414_2025_3568_MOESM1_ESM.docx). The table shows how often the top two of five grades occurred among scorable specimens. I chose ages 20–79 to compare adult groups with roughly balanced numbers in each decade. The full study spans 453 people aged 14–108.

| Age | Central brow, men | Central brow, women | Upper rim, men | Upper rim, women |
|---|---:|---:|---:|---:|
| 20–39 | 15/60 | 3/60 | 26/60 | 4/59 |
| 40–59 | 23/60 | 2/60 | 28/60 | 2/60 |
| 60–79 | 14/58 | 3/60 | 20/58 | 8/59 |

The study found no significant age pattern for male brow grades. These are different people at different ages, and the composition of the collections changes across decades. A [separate CT comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC5556850/) reports longer lower forehead slopes in older groups. That length can change without a skull crossing a visual grade boundary. Neither series follows individuals through adult life.

## Change who appears in the sample

Suppose a younger sample is 75% male and the comparison sample is 50% male. These proportions illustrate a possibility. They come from neither the Iglulik account nor a burial census. Hold the score distribution within each age and sex group fixed.

| Measure | Younger sample | Middle-aged comparison | Older comparison |
|---|---:|---:|---:|
| High central grade | 20.0% | 20.8% | 14.6% |
| High upper rim grade | 34.2% | 25.0% | 24.0% |

For the younger sample to exceed the middle-aged one on high central grades, its male share must exceed **19/24, about 79%**. At the upper rim the crossing is about 50%. Even assigning every missing score in the least favourable direction leaves the younger sample slightly lower centrally and higher at the rim in the 75% example. The exact thresholds describe these frequencies alone.

The grading rule matters. Compare two independent draws, crediting a tie as half a win. With equal numbers of men and women in both samples the younger side scores 47.8% centrally and 45.2% at the rim against the middle-aged side. Raising only the younger male share to 75% gives **53.6% centrally and 51.7% at the rim**. Thus a small shift across the whole scale can coexist with fewer examples at the very prominent end. The published counts do not tell us how often the same skull has both features.

## How easily could a small sample mislead us?

Take ten independent draws per side from the 75% and 50% mixtures. Even though the younger side has a slightly lower chance of a high central grade, it finishes with more high grades in **37%** of sample pairs and ties in **22%**. At the rim it finishes ahead in 58%. These are exact binomial comparisons conditional on the observed frequencies, with sex composition varying around the specified shares. They omit uncertainty in the frequencies and any clustering of relatives. The original observer check on ten skulls found better agreement for central grades than for the rim (weighted kappa .84 versus .46).

I would keep three histories in play. Different families could have lived mainly in different habitats. The same families could have divided the work by age and season. They could also have recruited particular people into demanding roles [before adult strength was apparent](GRIP.md). Each could change the composition of a camp. None guarantees that people were buried where they worked.

For the facial protection hypothesis, the practical implication is to record central projection and rim geometry separately and establish age and sex independently of those features wherever possible. Using the brow to assign sex and then explaining the brow by the assigned sex would build the association into the comparison. The South African series provides no measure of fighting, occupation or coastal residence. It supplies a sensitivity check on how the record is assembled.

## Reproduction

Run `sh research/fields/face/replay_adults.sh` with Python 3.10+, curl, sha256sum and Lean 4.36.0. [Replay](replay_adults.sh) verifies both source hashes. [Code](adults.py) checks score totals against the published denominators and reweights the reported frequencies. [Output](adults.txt) includes all four grading cutoffs, with thresholds outside zero to one indicating unreachable parity. [Tests](test_adults.py) check pairwise ranking, the threshold and small samples by enumeration. [Lean](Adults.lean) checks the conditional central grade crossing and missing-score inequalities.
