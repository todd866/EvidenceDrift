# Mouse and human cell measurements share seven runs of scaled values

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLUNGSCALE.md). Please use public evidence only.

On 27 December 2026 [Strange Models](https://strangemodels.com/five-cancer-papers/#ucla-update) reported a shape and area overlap and credited [Lior Pachter](https://x.com/lpachter/status/2137303763757289648) with spotting scaled sequences in two other measurements. We reproduced both findings in the source files for [Spatial mapping of mitochondrial networks and bioenergetics in lung cancer](https://doi.org/10.1038/s41586-023-05793-3), published in Nature in 2023.

## The same column pair accounts for all 124 matches

In [Extended Data 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC10033418.1/41586_2023_5793_MOESM22_ESM.xlsx) compare 7b with 7e. In [Extended Data 8](https://pmc-oa-opendata.s3.amazonaws.com/PMC10033418.1/41586_2023_5793_MOESM23_ESM.xlsx) compare 8e with 8f. Multiply column D (Tu686) by the factor to recover column B (Mouse 5) within rounding tolerance.

| Measurement | Mouse 5 rows | Tu686 rows in matching order | Factor | Pairs |
|---|---|---|---:|---:|
| Circularity | 89–106 | 84–101 | 0.96352 | 18 |
| Circularity | 107–125 | 103–121 | 0.952144 | 19 |
| Circularity | 126–140 | 123–137 | 1.0027149 | 15 |
| Circularity | 141–152 | 140–151 | 0.959883 | 12 |
| Distance | 87–103, 105, 106 | 56–72, 74, 73 | 1.092765 | 19 |
| Distance | 107–126 | 76–95 | 1.103552 | 20 |
| Distance | 127–147 | 97–117 | 1.029985 | 21 |

We fitted factors after inspecting ratios, then compared every numeric row from row 5 onwards in each mouse column A–B against each cell line A–D within the same measure. Absolute tolerances were 1.1 × 10⁻⁸ for circularity and 1.1 × 10⁻⁷ for distance. No row was reused within a measure. **The other seven column combinations per measure produced zero matches at those factors.** This checks localisation. It does not test every possible multiplier or give a chance probability.

## Shape and area

Of 928 mitochondrial areas in 7g, 851 equal the aspect ratio at the same address in 7f. Matching within each column without replacement raises that count to 925. The first 154 values in A5–A158 coincide in order. Aspect ratio is dimensionless and area is in square micrometres. The workbooks cannot substantiate these as independent measurements of both properties.

A unit conversion cannot explain the circularity runs either. A spreadsheet assembly error could affect several sheets. Determining whether the plots or analysis used the same values requires the original image measurements, sample mapping and plot inputs. These checks do not establish intent or resolve the paper's wider biological conclusions.

[Checker with source hashes and comparison rules](lungscale.py)
