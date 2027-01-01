# Could the same harvest leave both shell deposits at Klasies River?

> **Working reanalysis · open for review.** AI-assisted comparison of square C1 in [Brenner and colleagues](https://doi.org/10.1080/15564894.2020.1774444), roughly 93,000–110,000 years ago. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Klasies%20representation). The calculations use aggregates transcribed from the [accessible Table 3](https://www.researchgate.net/publication/342770376_Coastal_adaptation_at_Klasies_River_main_site_during_MIS_5c-d_93000-110000_years_ago_from_a_southern_Cape_perspective).

[The moving shore](CAPEWALK.md) could have changed the cost of carrying shells. The modern terrain check limits how precisely we can reconstruct that trip.

**Brown mussels gained ground relative to whelks by a factor of 3.20 in minimum counts and 6.51 in shell mass.** The clearest clue to why the measures differ lies in the whelks. Their shell mass per minimum individual fell by 58% between the two deposits. The corresponding drop for mussels was 15%.

## Follow the same two foods

I compared the two dense deposits from the [earlier analysis](CAPEHARVEST.md). Three named taxa have at least ten minimum individuals in each. I chose the two that avoid the conflicting published totals for *Turbo*. This is an exploratory choice. The [full calculations](capetransport.txt) include all four units and other cutoffs.

| Deposit | Taxon | Minimum individuals | Shell mass | Grams per minimum individual |
|---|---|---:|---:|---:|
| BOS One and Two | *Perna perna* | 64 | 419.00 g | 6.55 |
| Shell Midden One | *Perna perna* | 82 | 453.80 g | 5.53 |
| BOS One and Two | *Burnupena limbosa* | 25 | 66.80 g | 2.67 |
| Shell Midden One | *Burnupena limbosa* | 10 | 11.11 g | 1.11 |

The minimum number of individuals (MNI) depends on identifiable parts. Whelks were counted using parts of the central column. Shell fragments can contribute weight without adding another diagnostic part. These averages cannot tell us the body size or edible weight of a living animal. Nor does an increase in the mussel-to-whelk ratio mean that more mussels arrived per unit of sediment. In the 9.5 and 22 litres reported for these cuts, mussel shell density actually fell from 44.1 to 20.6 g/L.

## Histories compatible with the same numbers

Imagine two parties collecting the same mix. One opens more whelks by the water. Another carries them whole, and the remains later fragment differently. Alternatively the parties visit different reef habitats and collect different mixes. These histories can overlap. The [Torres Strait observations](SHELLCARRY.md) show that transport can strongly distort a residential sample. They supply no conversion factor for Klasies.

Let H be the change in harvested mussels per harvested whelk from BOS One and Two to Shell Midden One. Each measured ratio change is H multiplied by the change in relative yield of that measurement per harvested animal. Yield includes what reached this square, survived and was recognised. For mass it also includes original shell size. For an exact match to the printed values, divide each observed change by H.

| Assumed change H | Required relative MNI yield change | Required relative mass yield change |
|---:|---:|---:|
| 1.00 | 3.20 | 6.51 |
| 2.00 | 1.60 | 3.26 |
| 3.20 | 1.00 | 2.03 |
| 4.57 | 0.70 | 1.43 |
| 6.51 | 0.49 | 1.00 |

Changing only the proportion of intact animals carried home, with fixed shell sizes and fixed recovery per arriving animal, would multiply both measures equally in expectation. No choice of H makes the two columns agree exactly. Their ratio stays 2.033. Even if H is chosen to minimise the larger multiplicative departure from one, at least one column must move by a factor of 1.426 in one direction or the other. The geometric mean of 3.203 and 6.512 achieves that minimum. This is arithmetic on the observed totals, with no sampling noise.

## How seriously should we take the mismatch?

For scale, treat counts as independent Poisson observations and condition on both layer and taxon totals. With the expected count odds ratio fixed at 6.512, as if the observed mass ratio were the true signal, the expected midden mussel count is 85.77. We observe 82. Summing probabilities of all tables no more likely than the observed table gives 0.096. Under an unchanged expected count ratio of one the corresponding tail is 0.0044. An unchanged harvest could still produce a changed count ratio through selective transport.

Those reference values are illustrative. Mass was estimated from the same material, MNI is a minimum, and many animals can arrive in one basket. Neither calculation models correlated collection, fragment survival or the choice of this comparison after inspecting the table. The mismatch alone gives little basis for rejecting a common transport effect.

Pooling all BOS cuts changes the count factor to 3.05 and the mass factor to 6.63. This check depends on adding reported minima across excavation units. Refitting fragments across cuts could change the counts. The transcribed layer rows reproduce all four MNI totals and come within 0.02 g of the layer weights.

The strongest historical inference is that the composition of material reaching the excavators changed. To separate a shift in reef use from a shift in what came back, compare the sizes and condition of diagnostic parts with the mass of other fragments around individual hearths. A missing processing site at the water's edge would make those comparisons especially valuable. These layers alone do not measure transport distance, the degree of specialisation or the number of people sharing the catch.

## Reproduce

Run `sh replay_capetransport.sh` here with Python 3.10+ and Lean 4.36.0. [Code](capetransport.py), [tests](test_capetransport.py) and [replay](replay_capetransport.sh) check the layer sums and recompute the conditional distribution by assigning the margins in the other direction. The output also lists the largest divided by the smallest change across shared named taxa for counts, mass and grams per MNI, then the square root of the last span. Rare taxa produce extreme ratios. [Lean](CapeTransport.lean) checks the greater-than-two discrepancy by cross multiplication. The source transcription and model assumptions remain empirical questions.
