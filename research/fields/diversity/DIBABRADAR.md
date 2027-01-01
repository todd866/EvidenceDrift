# Can satellite radar independently locate a former Omani shoreline?

> **Working source audit · open for review.** AI-assisted reanalysis of archived displacement maps. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Oman%20radar). A processing log connecting the three grids and the reference point would help.

**Radar supports a difference in modern motion along the coast. Its absolute reference already incorporates geological dating.** Counting that agreement as a second independent date for a former shore would give the geology too much weight.

This distinction matters for reconstructing human dispersal through Arabia. The [terrain comparison](ARABSHORE.md) suggests that very different fractions of two coastal landscapes from 55,000 years ago remain above water. To predict which deposits could still be found on land, we need cumulative vertical displacement at each location. A relative difference over three years cannot supply that history.

## What survives a change of reference?

[Pavlopoulos et al.](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2023GC011054) report higher rates around Daghmar and Dibab than farther southeast. Their Figure 7 uses Sentinel-1 observations from August 2016 to September 2019, with a geological reference of 2.3 mm/year. A single viewing direction measures motion along the satellite line of sight. Horizontal motion can contribute.

We compared circles around four published locations in Table 1, giving each location equal weight within its pair. The northwest pair is Dag 8g and DCalc, the southeast pair FE13 and FE7. All values below are northwest minus southeast in mm/year. A common shift of the rate scale cancels.

| Radius | Initial rate | Archived residual | Initial minus archived trend |
|---|---:|---:|---:|
| 500 m | 6.40 | 3.09 | 2.92 |
| 1 km | 6.47 | 3.16 | 3.00 |
| 2 km | 6.69 | 3.40 | 3.23 |
| 3 km | 6.36 | 3.11 | 2.94 |

Removing the regional trend roughly halves the contrast. Its direction survives every comparison. These selected windows check the reported direction locally. They do not reconstruct the authors’ terrace outlines or their average within 5 km of the coast. The radii overlap and nearby pixels share information.

![Both calculations give higher rates in the northwest. Across the map their difference varies substantially.](dibabradar.png)

## Why the two residuals differ

The archive describes the residual as the initial rate minus a quadratic trend. We checked grid positions, scales, projection and zero masks before comparing 2,260,845 common 30 m cells. The histogram shows a limited horizontal range with percentages relative to all shared cells.

* The archived residual exceeds direct subtraction by a median 1.81 mm/year. The fifth and 95th percentiles are 0.50 and 2.63.
* Adding the best constant, 1.706 mm/year, leaves a root mean square difference of 0.690 mm/year. In 1,126,302 cells the absolute difference still exceeds 0.5. The plotted 2.30 is a scale comparison. A reference point set to 2.30 need not involve adding 2.30.
* On the common interior, shifting the residual one cell in any of eight directions makes the fit worse. A quadratic surface in projected coordinates fits the supplied trend to 0.019 mm/year root mean square error. The trend implied by initial minus archived residual leaves 0.460 under the same fit.
* Allowing a different offset in every 1.2 km UTM square reduces the mismatch to 0.226 mm/year. This descriptive fit uses the same cells for fitting and evaluation. It shows spatial variation and provides no independent correction.

The files may represent different processing stages. These checks cannot identify the cause or establish which field best estimates ground motion.

## Which shells shared a location?

The [survey analysis](DIBAB.md) used the coordinates in Table 1. Section 4.4 groups the samples differently. Treating each proposed pair as markers of the same local sea level history gives two conditional calculations.

| Pairing | Younger and older ages (thousand years) | Excess rise implied by younger shell |
|---|---|---:|
| Identical coordinates in Table 1 | 19.73 and 40.64 | 121.73 − 83.93 = 37.80 m |
| Same location according to §4.4, retaining table heights | 30.70 and 40.64 | 108.44 − 83.93 = 24.51 m |

Equalising the latter pair’s heights would leave 23.70 m. Both central comparisons conflict with uninterrupted uplift if the shells mark sea level in place and the printed sea levels apply. Reworking, depth of deposition and sea level uncertainty weaken that inference. The contradiction in grouping leaves the actual pairing unresolved. The radar provides no way to assign the shells.

For the dispersal question, retain the spatial variation when choosing survey areas. Leave the absolute ancient shoreline uncertain. None of these measurements identifies occupants or the geographic source of their ancestry.

## Reproduction

Run `sh replay_dibabradar.sh` here with curl, uv and Lean via elan, or pass a directory containing the version 1 download as `dibab.zip`. [Analysis](dibabradar.py) checks file hashes, reruns the [numerical report](dibabradar.txt) and draws the plot. The script compares both outputs and runs [synthetic tests](test_dibabradar.py) and [Lean checks](DibabRadar.lean). Lean verifies cancellation of a shared offset and an error bound conditional on the percentile separation. It does not validate field measurements.

Adapted from [Pavlopoulos and colleagues, Mendeley Data v1](https://doi.org/10.17632/8w93mxns6x.1), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The plot and statistics use masked, differenced and spatially averaged rates. Source rasters remain at the archive.
