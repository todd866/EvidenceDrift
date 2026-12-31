# Which symptoms decide the drug ranking?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fmood-items%2FREADME.md). Please use public evidence only.

A person can sleep through the night and remain miserable. Another may value sleep above all else. The HDRS-17 awards points for three kinds of insomnia. An AI trained on the total inherits that weighting without ever asking either person.

## Direct comparison

The [2024 patient-level reanalysis](https://pubmed.ncbi.nlm.nih.gov/39568633/) reports 1,362 mirtazapine and 1,369 SSRI participants in this comparison across company trials. These are comparison totals, not complete week-six counts. We inspected the [aggregate workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11576391.1/mmc1.xlsx), sheet Figs 1 to 3, rows 6, 11 and 16. Negative estimates favour mirtazapine. Scales have different units.

| Day 42 outcome | Mirtazapine minus SSRI | Nominal 95% CI | p |
|---|---:|---:|---:|
| HDRS-17 | −0.7118 | −1.2631 to −0.1606 | .0114 |
| HDRS-6 | +0.1920 | −0.1163 to +0.5003 | .2222 |
| Depressed mood | +0.1289 | +0.04451 to +0.2134 | .0028 |

The [authors](https://pmc.ncbi.nlm.nih.gov/articles/PMC11576391/) already reported the reversal. Their abbreviated scale dropping items 4–6, 12 and 16 found no significant difference at any reported visit. The single item cannot establish superior overall recovery. Many contrasts were examined.

## How easily can the direction change?

Our [workbook check](check.py) adds separately fitted item contrasts, rounded to 0.00001. At six weeks the three sleep items, gastrointestinal/appetite and weight loss sum to −0.73940. The other twelve sum to +0.05177. Together they give −0.68763, slightly different from the separately fitted total. Each component has estimation error. The workbook lacks the covariance needed for a new interval.

* Of 6,188 ways to drop exactly five items, two reverse the sign. Both drop all three sleep items and weight loss, plus either appetite or somatic anxiety. The latter leaves just +0.00064. No four suffice. This is a sensitivity count, not a probability.
* [Lean](Weights.lean) checks the arithmetic and the common weight boundary. Holding the other twelve weights at one, the five need less than 5177/73940 (about 7%) of their original weight for the sum to favour SSRIs. Modest downweighting leaves the sign intact.
* At days 7, 14, 21 and 28 the remaining twelve still favour mirtazapine numerically. At day 42 against placebo the remaining twelve sum to −1.96359 and depressed mood alone to −0.29810. The result is specific to the comparator and time.

A system that selects by the six-week total and one that selects by depressed mood give opposite population rankings. Neither estimate supplies individual preferences, functional recovery, long-term harms or a validated treatment rule. This audit uses published model outputs. Independent verification pending.

## Which conclusions survive another analysis of the same trials?

The [supplement, figure 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC11576391.1/mmc2.pdf#page=12) confirms a week-six endpoint. The authors compared a repeated-measures model with ANCOVA carrying the last observation forward for participants with a post-baseline assessment. These change modelling and missing-data assumptions together. Neither recovers unobserved outcomes by inspection.

[The sensitivity check](sensitivity.py) pairs the same 17 items across workbook sheets, rounds each to a millionth of a point and enumerates every nonempty subset. It counts strictly opposite signs of the two sums. Ties do not count. The last column requires at least 0.1 raw points on each side of zero, an arithmetic sensitivity check with no clinical interpretation.

| Comparator to mirtazapine | Opposite signs among 6,188 twelve-item sets | Among all 131,071 sets | Among all sets with the added margin, denominator still 131,071 |
|---|---:|---:|---:|
| Placebo | 0 | 1 | 0 |
| SSRIs | 1 | 2,098 | 0 |
| Amitriptyline | 0 | 1,427 | 0 |
| Venlafaxine | 2,922 | 60,752 | 42,536 |

Against SSRIs, only removing items 4, 5, 6, 12 and 16 favours SSRIs in both twelve-item reconstructions (+0.05177 and +0.031024). The other reversal above disappears. For both methods to favour SSRIs at once, the common relative weight of those five must fall below 31024/941100, about 3.30%, with all other weights fixed. Depressed mood alone favours SSRIs in both analyses (+0.1289 and +0.1068).

Against venlafaxine, removing the same five gives +0.85383 versus −0.158907. Only two trials (202 versus 189 participants in Table 1) underpin that comparison. The separately fitted full score is inconclusive (−0.3004, 95% CI −1.843 to 1.2422). The authors describe overall similarity between methods. Our narrower finding concerns how the individual estimates combine. The subsets are dependent and many have no clinical justification. Counts measure sensitivity to scoring choices, never independent replications or the probability that a trial is wrong.

## What reaches clinical summaries?

The [Cochrane summary](https://www.cochrane.org/evidence/CD006528_mirtazapine-versus-other-antidepressive-agents-depression) reports an acute response OR of 1.19 (1.01–1.39) versus SSRIs in a review including 12 SSRI trials. The [CANMAT update](https://pmc.ncbi.nlm.nih.gov/articles/PMC11351064/) places mirtazapine alongside several SSRIs among eight drugs with some comparative response advantage. Both precede the item analysis. Neither establishes superiority on depressed mood. Their response outcomes and populations differ from our continuous contrasts. We cannot recalculate a responder count or demonstrate a changed guideline recommendation from these coefficients.
