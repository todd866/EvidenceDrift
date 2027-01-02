# What comparisons survive pooling eight serum studies?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FEIGHT.md). Please use public evidence only.

We selected one cancer–control comparison in each of the eight GEO series listed by [Zhang et al. (2024)](https://doi.org/10.1038/s41598-024-73783-0). **Within every series, zero five-character filename prefixes included both classes.** After pooling, only 17 of 3,445 full codes contained both classes. All 17 compared ovarian carcinoma with benign ovarian disease, a distinction hidden by the gastric study's broader control label.

This is an exploratory audit of the deposited matrices. Our selection differs from the authors' multicancer design, which included additional cancers, removed redundant samples and matched controls. We cannot reconstruct their individual allocations. The prefix lengths come from the [earlier layout audit](LAYOUT.md) on the first four series.

## How much variation remains within groups?

We group by the first k characters of the seven-character SH code in supplementary filenames. For each group with a cases and b controls, sum a×b/(a+b) over groups and divide by the same quantity computed on the whole comparison. This is the fraction of squared variation left in a binary case indicator after subtracting group means. It measures information for a common case coefficient in a linear model with group intercepts and independent equal-variance errors. It is neither a measure of biological information nor the fraction of a clinical effect that is real.

| Matrix in replay order | Case / comparator | Counts | k=4 retained | k=5 retained |
|---|---|---:|---:|---:|
| [GSE106817](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE106817) | Ovarian / non-Cancer |320 / 2,759|20.83%|0%|
| [GSE113486](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE113486) | Bladder / noncancer controls |392 / 100|15.12%|0%|
| [GSE113740](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE113740) | HCC title / numbered controls |305 / 959|28.83%|0%|
| [GSE137140](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE137140) | Lung preoperative / controls |1,566 / 2,178|1.43%|0%|
| [GSE122497](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE122497) | Esophageal / numbered controls |566 / 4,965|11.11%|0%|
| [GSE164174](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE164174) | Gastric / controls A–C |1,417 / 1,417|1.49%|0%|
| [GSE112264](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE112264) | Prostate / negative biopsy |809 / 241|0%|0%|
| [GSE139031](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE139031) | Glioma / noncancer controls |170 / 157|0%|0%|
| Pooled by SH code and cell | Any selected case / selected comparator |5,545 / 5,526|38.89%|3.37%|

The prostate raw filenames carry 2016 dates for all 809 cases and 2017 dates for all 241 negative biopsies. Gastric cases span 27 filename dates and controls 104, with no shared day despite 282 controls carrying 2016 dates like the cases. These strings do not establish blood collection dates, physical batches or a technical effect. The [gastric authors](https://doi.org/10.1007/s10120-021-01161-0) discuss storage and institutional differences. A study could separate specimen groups operationally and still have a genuine diagnostic signal.

## Where the remaining comparison comes from

The 18,321 selected entries collapse to 11,071 distinct code–cell keys, none assigned both binary labels. Keys identify file patterns and do not count independent patients. At seven characters 0.43% of the pooled indicator variation remains. All 56 records in mixed codes appear in the ovarian matrix. The 23 control keys also appear as Non-cancer A in the gastric matrix. Each agrees across matrices within 0.000501 on at least 2,563 of 2,565 probes, consistent with [profile reuse](SERUMLINKS.md).

Applying [Yokoi model 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6192980/) to these ovarian-matrix rows, 33/33 cancer and 22/23 benign samples scored positive. Cancer scored higher in 375/759 pairs overall and 23/41 pairs sharing a full code. The [equal-weight four-marker sensitivity check](SURGERY.md) gave 312/759 and 14/41. No ties. Pairs reuse samples. These small, selected comparisons do not estimate performance in a screening population. Yokoi and colleagues already noted the difficulty of distinguishing benign disease.

Pooling creates some overlap. The scientific question supported by the overlap is extremely narrow. Estimating the other contrasts requires assumptions about the effects of assay groups or additional data with cases and controls interleaved. The [Lean identity](LayoutAlias.lean) describes the ambiguity for unrestricted additive group effects.

[Replay](eight.py) takes the eight compressed GEO series matrices above and the [GPL21263 annotation](FOURCODES.md). It verifies hashes, checks the design calculation by explicit residualization and prints aggregates only.
