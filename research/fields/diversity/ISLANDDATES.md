# Did different islands make contact at different times?

> **Working reanalysis · open for review.** AI-assisted audit of published aggregate dates and an illustrative simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Wallacea%20timing). No individual genomes were analysed.

A crew could establish a route, its descendants could move away, and another community could reopen the same crossing much later. Even where a route stayed open, marriages across it could become more common as ports or trading partners changed. Each history could leave a recent signal of shared ancestry on a much older maritime landscape.

**Recent mixing is the strongest finding here.** Using the same eight pairs of reference populations for all 14 Wallacean samples, every one of 112 published estimates falls within the last 3,500 years. Differences among the sampled populations account for 89% of the spread in these dates. Yet even that strong geographic pattern can arise in a model where all populations experienced mixing at the same two times.

## What survives a consistent comparison?

[Purnomo and colleagues](https://doi.org/10.1073/pnas.2412355121) used MALDER to date admixture from the decay of genetic associations with distance along chromosomes. They discuss both staggered arrivals and the possibility that repeated mixing obscures earlier events. Their separate two-pulse analysis also produced dates that raised concerns about how well some references describe the ancestry involved.

I used [Dataset S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11670103.1/pnas.2412355121.sd03.xlsx). Exclude Keerom and Sorong as targets while retaining them as references. The eight universally available pairs combine one of Baining, eastern Papuan highlands, Keerom and Sorong with one of Indigenous Taiwanese and Thai. This balances coverage at the cost of dropping all Onge comparisons. The full Wallacean table has 183 rows. **182 of 183** point dates are younger than 3,500 years. The exception is Lembata with Onge and Thai, 12,174 years with a reported standard error of 2,425 years. A lone proxy pairing cannot establish an early crossing.

There is a reproducibility issue. The [published methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC11670103/) specify P above 0.05 for MALDER. The workbook P column ranges from 2.8 × 10⁻⁴⁵ to 0.049 across all 209 rows. Applying the printed condition to that column leaves zero rows. I cannot infer the intended condition or whether it concerns another statistic. I used the published rows directly. Requiring date minus 2.576 standard errors to exceed zero as an approximate lower 99% screen retains 175 Wallacean rows, 174 of them younger than 3,500 years. I could not reproduce the stated approximate 98% exactly using these point-date counts.

The workbook uses 27 years per generation for both dates and standard errors. At 32 years all 112 shared-pair points remain younger than 3,500 years. At 27 years the upper end of a nominal 95% normal interval is younger than 3,500 in 110 of 112. These are row-level checks with no adjustment for selection, shared data or misspecified histories.

## Geography beyond an east–west split

For the balanced table subtract the grand mean, then separate variation in target means, reference-pair means and the remaining deviations. Their shares of the sum of squares are 88.98%, 0.93% and 10.09%. Deleting one target at a time leaves the first share between 86.93% and 90.99%. The residual includes interactions and noise. These percentages describe variation in estimated dates, not ancestry fractions.

The paper's western and central group averages 338 years older than its eastern group. The contrast is positive for every shared reference pair, ranging from 245 to 480 years. That broad grouping accounts for only 19.1% of the total variation. Much of the pattern lies within those two regions. The average date for Daa is about 1,496 years and for Bena about 2,560, both in the western and central group.

Among 91 target pairs, 60 have the same ordering across all eight columns. Only five keep that ordering with every gap exceeding 1.96 times the sum of the two reported standard errors. The sum bounds the standard deviation of a difference under any correlation if the marginal errors are valid. This is a stringent sensitivity check. Failing it does not establish simultaneous mixing. The eight columns share samples and are unsuitable as eight independent replications.

## A history with shared dates and different intensities

Assume two pulses 1,000 and 3,000 years ago everywhere. I chose these round dates to bracket the observed population means. They are illustrative. At distance d in Morgans, model the signal as

    Y(d) = f exp(−1000d/27) + (1−f) exp(−3000d/27).

The weight f is a fraction of signal at zero distance. It cannot be read as a fraction of migrants. Define a local date from the log decline between 1 and 2 centimorgans. Solving for one f per population between 0.084 and 0.686 reproduces every target mean. This construction matches one summary per target with one free parameter each. It does not fit the underlying genetic curves or rerun MALDER.

**A further measurement distinguishes these idealised histories.** With one exponential per population the local date stays constant. With the two shared pulses above, shifting the measurement to 2–3 centimorgans makes every estimate younger by 129–361 years. The older signal decays faster. Changing the starting interval and refitting changes the scale of that prediction. [Loh and colleagues](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2013_Loh_Genetics.pdf) discuss distance sensitivity under complex histories. Background associations, additional pulses and estimation noise could also affect the curve. The date table alone cannot resolve them.

For the [first crossings to Sahul](LANDFALL.md), the distinction is substantial. These recent dates are compatible with recurrent traffic over routes whose earlier users are weakly represented in the [surviving ancestry](WALLACEA.md). They supply little direct evidence about how early those routes began, who maintained them or how many people crossed together. [Obsidian movements](../ecology/OBSIDIAN.md) offer a separate record of connections that did not have to produce descendants.

## Replay

Run `sh replay_islanddates.sh` here with curl, uv and elan. The [runner](replay_islanddates.sh) downloads and checks the workbook digest. [Python](islanddates.py) generates the [report](islanddates.txt). [Tests](test_islanddates.py) cover the reference grid, variation, uncertainty check and two-pulse construction. [Lean](IslandDates.lean) checks the three-distance curvature identity and sign for positive integer-scaled signals and distinct positive decay factors. It does not establish which demographic history occurred.
