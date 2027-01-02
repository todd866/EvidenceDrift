# Can blank spots rank cancer samples?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBLANKS.md). Please use public evidence only.

Using only the six summaries below, a classifier correctly ordered **89.7% of gastric cancer versus control file pairs** and **68.7% of prostate cancer versus negative biopsy file pairs**. It saw no named human microRNA intensities, dates or identifiers as predictors.

This follows up the [separation by filename date](EIGHT.md). From each distinct date in each binary comparison we selected one file by smallest SHA-256 of its HTTPS URL. That gave 27 gastric cancer and 104 control files from [GSE164174](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE164174), plus 21 prostate cancer and seven negative biopsy files from [GSE112264](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE112264).

We took median spot and background intensities separately across 320 BLANK, 85 No Probe and 16 Negative Control 1 positions. For each case–control pair, exclude both files, standardize the six features using the remaining dates and rank by the difference in squared distances to the training class centroids. Give ties half credit. There were 2,808 gastric and 147 prostate comparisons. The pairs share observations and the small prostate series has only seven comparison dates.

## Can it distinguish years without cancer?

Among the 48 selected gastric-series files labelled Non-cancer B, the same procedure separated 25 dated 2016 from 23 dated 2017 with pair accuracy **82.3%**. This is a within-control check. Year groups may still differ in patient characteristics and sample handling.

The raw measurements show a difference beyond file naming. Background and control spots may respond to specimen composition, nonspecific binding and technical conditions. The analysis cannot identify their cause, establish bias in a particular diagnostic index or show what survives normalization. The two series share some specimens, and this date-weighted selection does not estimate patient-level accuracy. A useful follow-up would assay randomized aliquots across days.

[Aggregate check](blanks.py) takes compressed GSE112264 and GSE164174 matrices followed by a cache directory. It retrieves 159 public raw files, checks matrix hashes and verifies a combined hash over the decompressed files before scoring. No raw files are redistributed.
