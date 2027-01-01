# What did the Shuidonggou blade makers select?

> **Working reanalysis · open for review.** AI-assisted study of published counts, measurement summaries and dates. [Corrections welcome](https://github.com/todd866/LeanScience/issues/new?title=Locality%201). A catalogue linking measurements, excavation positions and dated deposits could resolve several ambiguities.

[Could freshwater foods affect the Tianyuan date?](TYFISH.md)

**The clearest evidence at Shuidonggou Locality 1 concerns which stone pieces people worked further.** Retouched blades averaged 12.8 mm longer than unretouched blades. The corresponding gap for ordinary flakes was 1.7 mm. A particular preference for long blades could travel through teaching, persist locally or arrive with migrants. The excavated collection cannot identify which people brought it.

This matters because [Vallini and colleagues](https://pmc-oa-opendata.s3.amazonaws.com/PMC9021735.1/evac045_supplementary_data.pdf#page=3) used Localities 1 and 2 as evidence for a tool tradition associated with the Tianyuan genome [821 km away](HUBTOOLS.md). Locality 1 offers much stronger evidence for blade production than the two prominent cores at [Locality 2](SDG.md). [Li and colleagues](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0234576) describe the sequence of preparing and striking cores. Their Table 3 counts 406 blades and bladelets with whole or nearly whole blanks, including retouched pieces.

## Does the size difference depend on the kind of blank?

Retouch means removing small pieces from a previously struck blank to modify its edge or shape. We used the means, standard deviations and group sizes in [Table 6](https://doi.org/10.1371/journal.pone.0234576.t006). Each difference below subtracts the mean for unretouched pieces. The last column subtracts the flake difference from the blade difference, with approximate 95% intervals in mm.

| Dimension | Blades | Flakes | Difference between the two shifts |
|---|---:|---:|---:|
| Length | +12.8 | +1.7 | +11.1 (5.26 to 16.94) |
| Width | +3.0 | −1.6 | +4.6 (1.65 to 7.55) |
| Thickness | +1.1 | +0.7 | +0.4 (−0.82 to 1.62) |

The paper describes width and thickness differences as insignificant and both types of retouched pieces as tending to be wider. The printed flake width goes in the opposite direction. For blades the table reports p = .003 for width and .022 for thickness. Our unequal-variance comparisons give .0055 and .031. Width survives a .05/6 threshold across the six within-type comparisons. Thickness does not. The separate comparison of shifts above supports distinct length and width patterns, with little resolution on thickness.

These calculations use independent groups, approximate normal errors for means and Welch–Satterthwaite degrees of freedom. Fragments of one piece, repeated work on a core and mixing across occupations could reduce effective sample sizes or change the contrasts. The means describe surviving pieces after modification. They cannot separate initial selection from breakage, shortening, material properties or discard.

## Which pieces enter the denominator?

The prose compares complete blades (38/181 retouched, 21.0%) with flakes (160/1,117, 14.3%). In the Table 6 measurement groups the corresponding fractions are 57/406 (14.0%) and 179/1,116 (16.0%). The ordering reverses. Table 3 explicitly includes nearly whole pieces and Table 4 reports more blade fragmentation. The second sample cannot be a simple enlargement of the first because the flake denominator shrinks. We would avoid inferring overall retouch preferences from either contrast alone.

[Table 5](https://doi.org/10.1371/journal.pone.0234576.t005) lists 14 convergent scrapers but allocates 13 across blank types. The same one-piece gap appears in the totals. The [S1 workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC7295238.1/pone.0234576.s001.xlsx) has 3,696 rows of specimen IDs, excavation years and layer labels, with 3,687 distinct records. All say layer 8. Of these rows, 3,681 say 1963, 14 say 1960 and one says 1929. Table 1 covers 5,476 objects. The archive alone cannot explain the difference, distinguish shared labels from repeated records or reconstruct measurement groups. The authors describe lost field records and a layer at least two metres thick.

## How close in time to Tianyuan?

[The site review, Table 1 and pp. 122–123](https://d-nb.info/120008733X/34#page=6), warns that different parts of the deposit could have formed at different times. We separated all 16 sediment luminescence estimates by section of the 1980 trench. Among accepted estimates, median ages are 43,000 years in the north (4 samples) and 35,000 in the west (7). Restoring rejected estimates yields 42,000 and 34,800. These are sample summaries across depths, not occupation dates. The printed ranges for L2363 and L2364 are both 30–35 thousand years although the central estimates and errors imply 30–36 and 31–35 respectively. We used the central estimates.

Calibrating north-section charcoal UGAMS-9682 (36,200 ± 140 radiocarbon years) and the [Tianyuan femur](https://pmc.ncbi.nlm.nih.gov/articles/PMC1871827/) separately on IntCal20 gives medians of 41,230 and 39,559 calendar years BP. Independent pairings fall within 500 years 1.7% of the time, within 1,000 years 12.8% and within 2,000 years 70.7%. Technology could persist across that gap. The charcoal does not directly date the 1963 blades. Counting regional similarity as independent evidence of a particular genetic dispersal would require a much tighter association.

## Reproduce

Run `sh replay_sdgone.sh` with curl, uv and elan. [Code](sdgone.py) verifies the four source files, parses the archive and tables, and uses the [same calibration method](NEGEV.md) as the [Locality 2 analysis](SDG.md). [Results](sdgone.txt) include the six individual tests and three contrasts. [Tests](test_sdgone.py) compare calculations with SciPy and a known zero contrast. [Lean](SdgOne.lean) checks the count inequalities and bounds the length contrast below by 10.9 mm if all means are rounded to the nearest tenth. That bound covers rounding only.
