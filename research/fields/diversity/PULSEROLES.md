# Which travellers came back?

> **Working reanalysis · open for review.** AI-assisted comparison of published aggregate estimates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Wallacea%20pulses). The estimates describe genetic mixing under assumed source histories. No individual genomes were analysed.

Suppose two communities share a crossing. People related to one group arrive twice, with a long interval between arrivals. Which group returned? In **13 of 24 comparisons** in Wallacea, changing the source assigned the repeated contribution moves the oldest estimated mixing date across 3,500 years ago. A model that allows repeated movement can still leave the direction and timing deeply entangled.

[Purnomo and colleagues](https://doi.org/10.1073/pnas.2412355121) already caution that some estimates look implausible. Their [supplement, page 18](https://pmc-oa-opendata.s3.amazonaws.com/PMC11670103.1/pnas.2412355121.sapp.pdf#page=18) points to small samples. The following counts describe sensitivity across the workbook, including unstable fits. They do not reconstruct the subset plotted in the paper.

## Hold the population and reference pair fixed

[Dataset S4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11670103.1/pnas.2412355121.sd04.xlsx) reports LaNeta results. Of 68 rows, four concern Sorong as a target and 16 use a single named reference. The remaining 48 give six reference pairs in both orders for each of four selected Wallacean targets. The method assigns one source two contributions. To avoid ambiguity about column conventions, I compare both orders without assigning a travelling population to a particular column.

The workbook dates the more recent pulse at 27 × t2 years ago and the older pulse at 27 × (t1 + t2). Both conversions match every row. Count an older pulse as early if its date exceeds 3,500 years, the study's benchmark for the arrival of Austronesian seafarers.

| Target | Neither order early | One early | Both early |
|---|---:|---:|---:|
| Aru | 0 | 2 | 4 |
| Daa | 1 | 5 | 0 |
| Lembata | 2 | 3 | 1 |
| Tanimbar | 0 | 3 | 3 |

The overall counts stay 3, 13 and 8 with 25 or 30 years per generation. Excluding Taiwan comparisons leaves five switches in twelve. Row 54 lacks a maximum genetic distance. Excluding its pair leaves twelve switches in 23. In Daa, rows 29 and 31 have identical values for all four fitted parameters and all four uncertainty widths despite different references. So do rows 30 and 32. Dropping both affected pairs leaves eleven switches in 22. These are separate checks. The workbook alone cannot explain the duplicates.

## What happens to the earlier two-pulse illustration?

The [earlier calculation](ISLANDDATES.md) matched mean dates with adjustable weights on two common exponential signals. That success was easy to obtain because I chose the dates to surround all the means. There is a stronger check using the actual reported two-pulse dates.

For a positive sum of two decaying exponentials, the ratio of signal at two distances is a weighted average of the two decay factors over that interval. Taking the negative log and converting back to years puts the apparent date between the two pulse dates. This conditional prediction can fail if a reported date estimates a different quantity, if the data are noisy, or if the assumed history is incomplete.

Match [Dataset S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11670103.1/pnas.2412355121.sd03.xlsx) to S4 by target and unordered references. Eighteen pairs match. The MALDER point date falls between the two LaNeta pulse dates in **neither order for 14 pairs**, one order for four and both orders for none. Widening the ranges as described below changes those counts to six, six and six. This challenges direct use of the fitted dates in the illustration. MALDER fits a decay curve and [LaNeta uses three-locus associations](https://doi.org/10.1371/journal.pgen.1010281). Neither is simply the two-distance ratio in the illustration. This exercise cannot adjudicate between the methods.

Consider Daa with Sorong and Taiwan as references. MALDER gives 1,537 years with standard error 237. LaNeta rows 39 and 40 put the two pulses at about **1 and 347 years** in one order and **8,810 and 18,749 years** in the other. The near-zero time is a warning about the fit. This is the only pair where all four fitted parameters exceed their printed uncertainty widths in both orders. That simple screen clearly cannot guarantee a credible chronology.

## How much uncertainty was available?

For a sensitivity range, move each parameter independently by up to its printed 95% half-width. For the older date this adds the two time half-widths before multiplying by 27. I leave negative lower endpoints visible as a diagnostic. The resulting range is a rectangle projected onto one axis, without an assigned joint coverage probability. The paper describes a 99% lower-bound screen. I have no joint estimates or resampling draws to reproduce that screen for a sum. Only Lembata with Baining and Sorong, rows 51–52, has both older-date lower endpoints above 3,500 under this calculation. A time parameter near zero can collapse two events into one.

For the widened cross-method comparison, take the lower numerical endpoint of the recent date as 27 × (t2 minus its width) and extend to the older date plus the combined widths. Check overlap with the MALDER date plus or minus 1.96 standard errors. The intervals are deliberately generous. Neither the 18 matches nor the two orders supply independent replications.

## A possible connection to drowning coastlines

The paper links early Sorong mixing to changes in access to coasts and upland valleys. In the four Sorong fits, three older point estimates lie between 12,140 and 13,719 years ago. The fourth is 28,448 with a sensitivity range spanning zero. Only row 5 clears zero for both times and both mixture parameters by their printed widths. It places the pulses around 5,590 and 12,508 years ago. A period of environmental change remains a plausible setting. The figures cannot establish whether movement began with inundation, which way a party travelled or when the route first became usable.

## Replay

Run `sh replay_pulseroles.sh` here with curl, uv and elan. The [runner](replay_pulseroles.sh) verifies both workbook digests through the [S4 reader](pulseroles.py) and [S3 reader](islanddates.py). Compare the [report](pulseroles.txt) and [tests](test_pulseroles.py). [Lean](PulseRoles.lean) checks the weighted-average bound on integer-scaled decay factors. It assumes positive contributions and cannot verify migration histories.
