# What disappeared when shell deposits thinned at Blombos?

[How long did people stay at Blombos in the older layers?](STAYS.md)

> **Working note · open for review.** AI-assisted reanalysis of published aggregates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Blombos%20shore%20and%20cave). One cave, two phases, uncertain shoreline.

[Human and carnivore access to the same prey bones](MIDSHAFTS.md)

At Blombos Cave in South Africa, shell density fell by **47%** from Upper M2 to M1. In the same comparison, the density of individually mapped finds **rose in 11 of 14 excavation quadrates**. People could have used the cave repeatedly while doing more shell processing elsewhere. A shift toward hunting on an expanding plain could also produce this pattern. The cave alone cannot tell us whether the population along the retreating shore grew or shrank.

This comparison covers roughly 77,000 to 72,000 years ago in the [occupation study](https://doi.org/10.1017/qua.2020.75). It helps interpret how a coastal economy might disappear from one site. For an earlier window around 100,000 years ago see [the Cape harvest seasons](SEASONS.md). The site's older M3 Upper and CI counts are combined in Figure 6B, so I excluded them from this phase comparison.

## What was counted?

| Measure | Upper M2 | M1 | Later / earlier |
|---|---:|---:|---:|
| Shellfish remains, kg per cubic metre | 38.9 | 20.5 | 0.527 |
| Mean plotted finds per litre, equal quadrate weights | 1.344 | 2.269 | 1.688 |
| Shell density divided by plotted density | 28.94 | 9.03 | 0.312 |

One kg per cubic metre equals one gram per litre. The last row is a **comparison of two densities**. It cannot be read as food per person, shell per tool or dietary share. The mapped series covers objects over 20 mm including bone, stone and ochre, and excludes shellfish fragments. The shell densities come from the phase discussions, which cite earlier work. I could not match the shell weights to those same quadrates and sediment volumes.

I paired the first two columns of [Figure 6B](https://static.cambridge.org/binary/version/id/urn:cambridge.org:id:binary:20210322012955584-0650:S0033589420000757:S0033589420000757_fig6.png?pub-status=live) by location. The plotted means above use the rounded cells. The figure's means of 1.35 and 2.27 are compatible with rounding. The five central quadrates used for finer stratigraphy in Figure 7 answer a different question.

Three adjacent locations, H5d, H5b and H6b, account for 68% of the net rise. Removing all three still leaves an increase. Every equal-weight subset of six or more quadrates shows an increase even allowing half a last digit of rounding per cell. For six the smallest summed rise is 0.49 and the maximum rounding loss is 0.06. Spatial neighbours share a history, so counting subsets supplies no sampling probability.

## Could different excavation weights erase the contrast?

Keep the shell summaries fixed. Give the same weight to each location across the two phases, allowing some locations to count much more than others. Even the least favourable weighting leaves the later shell-to-find index below 75% of the earlier one. This follows by checking each location separately and adding with common nonnegative weights.

Now allow those weights to change between phases. The smallest fraction of weight that must move to erase the decline is **24.2%** using the printed numbers, or about **23.0%** with favourable rounding. These are best cases for erasing the difference. They do not measure how much the actual weights changed.

For each quadrate take M1 plotted density minus 20.5/38.9 times Upper M2 plotted density. A zero or negative weighted difference allows the index to reach or exceed its earlier level. Split the weights into the amount shared at each location and the remainder. The latter sums in each phase to the total variation distance between the two spatial distributions. The most favourable shared location is H7a. Assign all remaining M1 weight to G7b and all remaining Upper M2 weight to H6d. Solving for zero gives the stated minimum. Unequal shell sampling, fragmentation or changing rates of sediment deposition could affect the comparison independently.

## Was the coast too far away?

The [occupation study](https://doi.org/10.1017/qua.2020.75) discusses 7.7–43.8 km for M1 and uses a distance above 15 km in its explanation of shorter stays. The [local shelf reconstruction, sections 5.4–5.5](https://doi.org/10.1016/j.quascirev.2019.07.032) places the coast within about 10.5 km during M1. It places a 16–30 km coast around 71,000 years ago as dunes began closing the cave. The ranges overlap in part. A distance above 15 km during occupation depends on which reconstruction and timing one adopts.

Both allow a retreating shore and changing terrestrial resources. The evidence from sediment layers for repeated visits and breaks deserves weight independently of the distance argument. A later dune barrier also changes what can accumulate at this particular site. None of these distances establishes how far a particular shell travelled, who carried it, or whether people moved their homes.

## Reproduce

Figure values transcribed and rescaled from [Haaland et al. (2021), Quaternary Research 100, 170–223](https://doi.org/10.1017/qua.2020.75), © University of Washington, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Figure 6 PNG SHA-256 is `57cfaba7f7d46a85bf18574db9256e20cf91c19391dde56ceef841d834800f36`. [Code](blombos.py) enumerates all nonempty subsets and uses exact fractions for the weight bound. [Output](blombos.txt) includes each subset size. [Linear programming](test_blombos.py) checks the optimum independently using the same inputs. [Lean](Blombos.lean) checks cell bounds and the necessary weight inequality given the shared-mass bound. Neither check validates the transcription or the archaeological interpretation.

```sh
python3 blombos.py | diff -u blombos.txt -
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -m unittest test_blombos
lean +leanprover/lean4:v4.36.0 Blombos.lean
```
