# How much southern evidence moves the hub map?

> **Working sensitivity analysis · open for review.** AI-assisted analysis of published population summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Southern%20coverage). Independent ancient samples from Arabia would be especially informative.

[What can later island genomes from Bahrain resolve?](TYLOS.md)

**One modern group from Yemen moves the peak of our geographic fit by 1,016 km.** The improvement over the original peak is only .00121 in correlation. This is a warning about how precisely we can locate an ancient population from later samples. It gives little reason to choose Oman over Iran.

[Vallini and colleagues](https://doi.org/10.1038/s41467-024-46161-7) explicitly allow northeastern Arabia as a possible southern extension of their proposed Persian Plateau hub. They discuss both environmental and genetic evidence. Here we change one sampling decision in [our reconstruction of the genetic map](OOAHUB.md). The authors had a reason to exclude the group. Their method can confuse recent African ancestry with a much older population contribution.

## Where the gap begins

All fourteen centres in the main [region-withholding comparison](HUBBLIND.md) lay south of 30.415278° N, the southernmost ancient group in the strict panel. The fits share many training groups. They are dependent. Tracing that boundary through the [workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx) gives these counts of groups south of the line.

| Panel | Ancient | Modern |
|---|---:|---:|
| Supplementary Data 2 | 1 of 78 | 62 of 136 |
| Supplementary Data 11 | 0 of 66 | 7 of 45 |
| Western component above 75% | 0 of 54 | 0 of 27 |

The one ancient group is Mota in Ethiopia. The seven modern groups in Data 11 are all at 64°–83.32° E. Lowering the western component threshold to 50% adds no ancient Arabian observation. It adds modern observations well to the east. Those move the full-panel peak to 25.25° N, 62.25° E, compared with 25.75° N, 57.75° E if we omit the seven. The unsampled side of a gradient matters even when the signal is genuine.

## A separate filter

The authors report excluding modern groups above 5% on a component of a seven-component clustering model. We use group means of column C6 in Supplementary Data 4, which peaks in Mbuti. The highest mean among modern groups retained in Data 11 is 3.39%. We revisit just the five additional groups named in Methods under “Removing individuals with African admixture”. Their means range from 7.52% to 11.92%. A cluster share cannot by itself date a migration or measure ancestry from a particular historical source.

At an illustrative 8% ceiling, three of the five qualify and also clear the 75% western threshold. We estimate their corrected allele sharing with Kostenki14 (KB) using the [same calibration](HUBBASAL.md) that reproduces the 111 published rows. These three estimates are extrapolations outside the original screen. We hold the existing panel fixed.

![The brightest area spans the Gulf. The highest correlation shifts from southern Iran toward Oman when three modern groups enter.](hubsouth.png)

The stars mark the highest correlations. Yellow shows near ties, grey cells fall outside the sampling radius and white cells are below the model sea threshold or outside the candidate grid. Each column below compares both locations on the same panel.

| Groups included | Iranian uplands (28.75° N, 52.75° E) | Oman (21.75° N, 59.25° E) |
|---|---:|---:|
| Original 81 | .341112 | .338299 |
| Add BedouinB alone | .342777 | .339871 |
| Add Jordanian alone | .343961 | .340962 |
| Add Yemen group alone | .344215 | .345427 |
| Add all three | .348483 | .349318 |

The Yemen group represents two modern individuals in Data 2. Its assigned location cannot stand in for tens of millennia of residential history. The Oman cell already lay within 1,670 km of a strict-panel group. Freezing the original 4,781 candidate cells gives the same shift as expanding to 4,810. With all three additions, 29 cells lie within .001 of the best correlation.

## How fragile is the shift?

With all three additions, raising the Yemen group's estimated KB from .534592 to .535390 ties the two marked cells. This change is about 0.12 standard deviations across the original 81 groups. It is a sensitivity scale, with no estimate of the group's sampling error. Holding other outcomes fixed, the correlation difference has the sign of a linear function of that final score because both correlations have the same outcome denominator. At +.001 the global peak is back in Iran, slightly away from the original point.

We also tried subtracting a fraction equal to each added group's C6 mean using three alternative reference vectors in the published allele-sharing space. All three scenarios leave the 84-group peak at the Oman cell. These are hypothetical mixtures. None establishes a source of recent ancestry. In particular, subtracting the Gumuz reference and then using it again for the basal correction leaves KB unchanged for all five groups. The first subtraction uses part of the share the second step would have removed anyway. The estimated western fraction increases and can cross the selection threshold.

A network spanning uplands and lowlands could leave a broad gradient. So could later populations spreading from a restricted part of that network. The large movement of the maximum tells us why a single location is a weak basis for deciding which communities maintained maritime knowledge. The model contains no measure of that knowledge.

## Reproduce

Run `sh replay_hubsouth.sh` here with curl, uv and Lean via elan. The [script](replay_hubsouth.sh) retrieves the workbook and terrain grid. [The reader](oahub.py) verifies both hashes. We retain the −80 m threshold, fivefold water cost, half-degree grid and 2,000 km inclusion rule. [Analysis](hubsouth.py) · [all thresholds and perturbations](hubsouth.txt) · [tests](test_hubsouth.py) · [Lean](HubSouth.lean). Lean verifies the direction of a linear crossing for scaled integers. It cannot validate the historical assumptions.
