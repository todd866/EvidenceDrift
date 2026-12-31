# What changed when people brought more shellfish home?

[What did a nine-square excavation sample reveal about hunting?](QUADRATES.md)

> **Working reconstruction · open for review.** AI-assisted comparison of published tables. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Klasies%20stone%20and%20shell). A volume matched to the Blombos stone sample would improve the comparison.

At Klasies River on the southern African coast, imagine two uses of a shelter. A party makes stone tools, takes the useful pieces away and leaves thousands of chips. Later, people carry in shellfish and work with tools near the place where they eat. In the first history the cave could have more pieces of stone per litre even if the second drew more people together.

**At this shelter, the change in what people left behind is clearer than any change in how many people lived there.** In one excavated square, the upper pair of samples has 4.7 times the shell mass per litre of the lower pair. Large stone pieces per litre differ by only 3%. Small chips account for 99.4% of the difference in total stone density. The distinction matters for reconstructing where people could watch each other work, share food and settle disputes.

## First keep the material together

I joined [Brenner and colleagues, Tables 2, 5 and 6](https://doi.org/10.1080/15564894.2020.1774444) by layer in square C1, 50 by 50 cm. Here is the sequence from lower to upper. Large follows the reported greater-than-2-cm category. The last column needs no estimate of excavated volume.

| Sample | Litres | Shell g/L | All stone pieces/L | Large/L | Shell g per large piece |
|---|---:|---:|---:|---:|---:|
| SBLS | 8.5 | 43.0 | 291.2 | 23.4 | 1.84 |
| BOS Three | 27.3 | 13.3 | 73.3 | 11.6 | 1.14 |
| BOS One and Two | 9.5 | 105.3 | 49.2 | 16.4 | 6.41 |
| Shell Midden One | 22.0 | 90.3 | 49.4 | 12.9 | 7.00 |

The [article text and tables](https://www.researchgate.net/publication/342770376_Coastal_adaptation_at_Klasies_River_main_site_during_MIS_5c-d_93000-110000_years_ago_from_a_southern_Cape_perspective) give 1,684 pieces for BOS Three in Table 5. Table 6 lists that number as small debris alone plus 317 large pieces. I use the sum of 2,001 and retain both counts in the output. I use Table 5 litres and Table 2 shell masses. Even allowing either Table 2 or Table 7 shell mass independently in each row, each upper sample has over three times as much shell per large piece as either lower one.

### Does the result survive changing the units of excavation?

The [dating and site formation study](https://doi.org/10.3389/feart.2022.1001370) explains that BOS was excavated in arbitrary cuts by field season. **Combining those cuts places the shell density peak in Shell Midden One.** BOS falls to 37.0 g/L, below SBLS. This is the same material regrouped. It would be easy to invent an abrupt social transition at the boundary between two seasons of digging.

With BOS combined, the sequence in grams of shell per large piece runs **1.84 → 2.88 → 7.00**. Large pieces per litre fall from 23.4 to 12.85 and then stay near 12.91. I give this comparison more historical weight than the precise percentage of chips in the two-pair calculation. The distribution of shell relative to larger tools and debris changes even if the middle deposit records a mixture of activities. Rates of shell loss, stone removal, breakage and cleaning remain unknown.

## How exceptional was this cave?

Table 7 compares Klasies with Blombos M3. Its 3,404 Blombos artefacts match the [2010–11 count over 2 cm](https://doi.org/10.1371/journal.pone.0142151). The [supplement](https://doi.org/10.1371/journal.pone.0142151.s001) adds 14,484 small pieces. The two upper Klasies counts include both sizes. Holding the comparison table's 1,140 litres for Blombos fixed gives three different ratios of stone pieces per litre.

| Upper two Klasies samples pooled relative to Blombos | Ratio |
|---|---:|
| All Klasies pieces against large Blombos pieces | 16.52 |
| Large pieces at both | 4.68 |
| Both sizes at both | 3.14 |

There is a second problem. Table 7 takes the Blombos volume from a shell study. I could not verify that it represents precisely the five quadrates and layer selections in the stone study. So even the matched ratios are conditional. With 3,404 large pieces, **243.7 litres** would tie the upper Klasies density. That is an average depth of 19.5 cm over five complete half-metre squares. A smaller volume would reverse the ranking. This is a threshold, with no claim that the actual depth was 19.5 cm. Recovery of tiny chips also depends on sieving.

## What kind of coast does that leave?

The dates span part of the interval around 100,000 years ago. The dating study places SBLS at least about 110,000 years back and constrains a gap after BOS. There is no single dated meeting of all these people. At [Blombos](STAYS.md) some of the strongest evidence of prolonged use belongs later still.

I would reconstruct repeated changes in how a shore camp fitted into a wider territory. The [tools and edge damage](https://doi.org/10.1080/15564894.2020.1774444) support making and using tools at the shell-rich camp. [Large prey and seals](GIANTPREY.md) widen the menu of possible activities. [Carnivore marks](KRMPREY.md) show that even a rich midden could be accessible to other predators. The bone studies cover different excavation volumes. Their layer names link the histories only loosely.

People may have brought more of their daily work together at the shelter. A mobile group bringing whole shells home instead of removing meat on the beach could also change the ratio without staying longer. Neither account requires an offshore voyage. We still lack the link from these particular visits to inland households, political control over access, or who inherited maritime skills. A useful comparison would follow refitting stone fragments between work areas and dated food deposits, including sites away from the cave.

## Replay

Run `sh replay_estuary.sh` with Python 3.11+ and Lean 4.36.0 via elan. The [calculation](estuary.py) uses hand-transcribed aggregates and the [earlier Blombos counts](stays.py). The [runner](replay_estuary.sh) checks [output](estuary.txt), [five tests](test_estuary.py) and [Lean inequalities](Estuary.lean) for the alternative shell masses, whole-litre threshold and chip contribution. The checks cannot establish whether the excavation volumes match.
