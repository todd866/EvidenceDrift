# Which statistic do the four extreme Satsurblia scores describe?

> **Working source audit · open for review.** Independent reading of the plotted points and standard errors in Figure S4B, followed by a comparison with Table S3. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Satsurblia%20S4B%20and%20S3).

**Four unusually large Z scores in an f4 table appear to belong to a different statistic, outgroup f3.** Multiplying each score by its listed SD recovers the corresponding f3 point in the figure. The SD itself reproduces the plotted error bar. All eight coordinates agree within half a pixel of the embedded image. The original software output would establish how this happened.

This changes the interpretation of our [earlier arithmetic check](SATBASAL.md). The ratios of 1.01 to 1.58 show an internal inconsistency. The denominators themselves now look like f3 uncertainties, so those ratios cannot serve as replacement f4 scores.

## Following the numbers

[Gelabert et al. (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8409484/) report human DNA from roughly 25,000-year-old sediment at Satsurblia Cave in Georgia. [Figure S4B](https://pmc-oa-opendata.s3.amazonaws.com/PMC8409484.1/mmc1.pdf#page=7) shows the genetic drift shared between the sediment sample SAT29 and each comparator relative to Mbuti. [Table S3](https://ars.els-cdn.com/content/image/1-s2.0-S0960982221008186-mmc4.xlsx) asks how much more SAT29 shares with Dzudzuana2 than with each comparator. A high score for sharing with one population need not imply a precise difference between two populations.

| Table label | Z × SD | Plotted f3 | Table SD | Plotted SE |
|---|---:|---:|---:|---:|
| ZKU002 | 0.22394 | 0.22407 | 0.01108 | 0.01104 |
| F6-260 | 0.22060 | 0.22058 | 0.01122 | 0.01120 |
| BB7-240 | 0.22242 | 0.22241 | 0.01222 | 0.01212 |
| CC7-335 | 0.24826 | 0.24830 | 0.01330 | 0.01328 |

![Reconstructed shared drift estimates and their near coincidence with the table products](satdrift.png)

I transcribed the label order and read 31 coloured point centres and the black end caps of each one-standard-error bar from the original raster. The outer labelled ticks span 241 pixels for 0.08 units. One pixel is about 0.000332. The reconstruction uses the table's full stored precision before rounding for display.

* Comparing all 29 table products and SDs with all 31 plotted points and half-widths gives exactly four joint matches within one pixel. Each matches its own label. Villabruna's separate table discrepancy remains unresolved.
* Of all 24 assignments among those four labels, the printed pairing has a maximum error of 0.391 pixel across centres and half-widths. The next closest has a maximum error of 4.970 pixels. This is a consistency check. It supplies no probability for a specific editing mistake.
* The figure also uses F6-260. The [sample list](https://ars.els-cdn.com/content/image/1-s2.0-S0960982221008186-mmc3.xlsx) uses F6-620. I retained the figure label.

## What does the ranking support?

Villabruna (about 0.296) and Dzudzuana2 (0.289) lead the plotted estimates, followed by Samara (0.282). The authors' descriptive ranking holds. Their error bars do not give the covariance needed to rank the underlying populations with confidence. The figure is additional evidence from the same study and shares the same sediment sample.

For two estimates with standard errors a and b, the standard error of their difference is at most a + b for any correlation. I divided the absolute gap by that conservative upper bound. To allow for digitisation I also moved each centre one pixel closer and expanded each half-width by one pixel.

Five Dzudzuana2 contrasts still exceed 1.96 on that scale. They are **ZKU002, BB7-240, F6-260, Ust’-Ishim and Morocco-HG**. The same list survives a two-pixel allowance. CC7-335 reaches only 1.29 with one pixel of tolerance. For Villabruna versus Dzudzuana2 the conservative value is 0.21. A small lower bound leaves the true standardized difference open. The screen is descriptive, with no adjustment for multiple comparisons, population selection or systematic bias.

## Why subtracting the dots cannot repair the table

With identical sites and weights, subtracting two outgroup f3 values gives the corresponding f4 by expansion of the allele-frequency products. The figure restricts each point to more than 2,000 sites. Several table contrasts have fewer, including Villabruna at 1,954 and Levant-N at 507. None of the 29 displayed differences reproduces its table f4 within one pixel per dot. Three even differ in sign. Changing the available sites can change the result, so these discrepancies alone do not imply an error in the f4 estimates.

The figure supports a broad affinity between the Caucasus sediment and Dzudzuana2. It leaves the ordering of close alternatives uncertain. The sample postdates the [proposed West Asian staging interval](HUBHOLDOUT.md) by roughly twenty millennia. Shared ancestry here cannot identify a centre of trade, the direction of migration or the origin of a particular technology. For a stronger comparison we need matched-site estimates with the blockwise uncertainty for each difference.

Run `sh replay_satdrift.sh` here with curl, uv and elan. [Code](satdrift.py) reads the hash-checked figure and workbook. [Full report](satdrift.txt) includes every comparator and sensitivity case. [Tests](test_satdrift.py) vary image thresholds, check all pairings and compare the bound against a grid of correlations. [Lean](SatDrift.lean) checks eight half-pixel inequalities and the matched-site identity on integer-scaled values. It cannot verify the original analysis or determine which cells were copied.
