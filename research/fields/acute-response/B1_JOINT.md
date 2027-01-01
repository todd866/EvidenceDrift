# One placebo arm changes how much the trials appear to disagree

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FB1_JOINT.md). Please use public evidence only.

NICE records **157 responses among 162 placebo recipients** in Versiani 1989. That is 96.9%. The next highest placebo response in the same 21 imipramine comparisons is 63.9%. The row has an unusually large influence on measured disagreement between studies. The average treatment effect survives its removal.

## From the spreadsheet to the guideline evidence

[NG222 B1](https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871), Primary endpoint outcomes row 637, specifies a 50% Hamilton response at six weeks with last observation carried forward (LOCF). [Final supplement B3, page 141, figure 437](https://www.nice.org.uk/guidance/ng222/evidence/b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873#page=141) uses exactly those counts in subgroup 82.4.2. Imipramine has 152/164 responses (92.7%), giving a risk ratio of 0.96 (0.91–1.01) against placebo.

The [490-person, three-arm trial abstract](https://pubmed.ncbi.nlm.nih.gov/2695129/) reports superiority for imipramine over placebo on Hamilton and overall efficacy. The two relevant arms account for 326 participants. A larger mean improvement can coexist with fewer patients crossing a threshold. The abstract does not supply the binary table. The six-week arm-level response table or the review extraction record is needed to resolve the provenance of these counts. We have no verified replacement values.

| Imipramine versus placebo | Response RR (95% CI) | Q | I² | Between-study variance |
|---|---:|---:|---:|---:|
| All 21 rows, reproduced | 1.36 (1.13–1.64) | 140.00 | 86% | 0.142 |
| Omit Versiani only | 1.35 (1.18–1.55) | 40.31 | 53% | 0.047 |

Omitting any other single row gives Q between 101.84 and 148.58. Near-universal response makes the estimated log risk ratio variance exceptionally small. This row accounts for 75.1% of the subgroup's inverse-variance weight before adding between-study variance and 6.5% afterwards. Those shares use the imipramine subgroup alone. The printed weight in the full forest uses a different denominator.

The [calculation](b1joint.py) uses hand-transcribed counts checked against all four published totals. It centres Q on the Mantel–Haenszel estimate, uses inverse log-risk-ratio variance weights for the squared deviations, then estimates between-study variance by the DerSimonian–Laird method and refits on each omission. Changing the centre to the inverse-variance mean gives I² of 72% falling to 52%. The size of the sensitivity depends on the method. Neither calculation establishes an error or a change in clinical guidance.

## Why simply dividing by completers fails

The [Khan reconstruction](KHAN_CHECK.md) used external tables to identify people assessed at week eight. Could an automated reviewer do this from B1 alone? Of 320 rows with two oral arms, 113 lacked usable response or randomised counts and another 23 lacked completion counts. We screened the remaining 184 rows. These are workbook comparisons, including subsets of multi-arm studies.

| Workbook check | Pill placebo | Other oral pairs |
|---|---:|---:|
| Complete counts | 80 | 104 |
| At least one response count exceeds completers | 4 | 7 |
| Counts fit both completion totals | 76 | 97 |
| Of those fitting, naïve denominator substitution reverses the lead | 4 | 25 |
| Of those fitting, absolute shift of at least five percentage points | 47 | 42 |

Across 16 arms in 11 rows, at least 102 response records must fall outside the recorded completer sets if both refer to the same randomised rosters. Versiani contributes 48 of these (17 and 31). Eight of the 11 rows explicitly mention LOCF, which can legitimately include responses recorded before withdrawal. Conversely, row 624 explicitly gives completer responses and a different pair of LOCF counts for the same trial.

The last two lines deliberately divide unchanged response counts by completers instead of randomised totals. They measure what an automated analysis could get wrong. Even a plausible fraction below 100% cannot establish that the numerator belongs to that denominator. **The 29 reversals are a stress test, not 29 corrected trial results.** The script prints row identifiers, checks source hashes and distinguishes count compatibility from evidence about who actually responded.
