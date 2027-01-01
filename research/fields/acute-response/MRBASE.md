# Can the released baseline scores belong to the published MRLN trial table?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMRBASE.md). Please use public evidence only.

**No, if the later baseline values are unchanged observations from the original arms on the stated scale.** Even giving every remaining respondent a perfect 100 cannot reach the published baseline mean in either arm. Separately, 93 of 229 linked records produce at least one out-of-range three-year score when the reported change is added to baseline.

The [original BMJ paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9900470/) reports 451 baseline QLQ-C30 questionnaires. [Appendix 2, page 8](https://pmc-oa-opendata.s3.amazonaws.com/PMC9900470.1/maoy072133.ww2.pdf#page=8) specifies a 0–100 scale. [Table S13, page 23](https://pmc-oa-opendata.s3.amazonaws.com/PMC9900470.1/maoy072133.ww2.pdf#page=23) gives pretreatment means and standard deviations. The [five-year paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13036590/) describes selecting people with both baseline and five-year questionnaires. The [released workbook](https://doi.org/10.17632/vvnswtgdz8.1) labels column DI as baseline global health.

| Arm | S13 mean (SD) | Released baseline mean | Highest possible full mean |
|---|---:|---:|---:|
| Sparing | 74.0 (19.1), n=221 | 46.35, n=130 | 68.44 |
| Standard | 76.5 (19.0), n=230 | 44.97, n=126 | 69.86 |

The sparing scores sum to 6025. Adding 91 scores of 100 and dividing by 221 gives 68.44. The standard scores sum to 5666⅔ with 104 places left. Allowing rounding, the remaining participants would have to average at least 113.38 and 114.58 respectively. Even retaining only the 112 and 117 baseline values also linked to a three-year global change gives ceilings of 72.89 and 71.92. Survivor selection alone cannot account for this under the subset assumption.

## How many values could carry over unchanged?

Using the mean alone, at least 17 and 22 released values must be excluded or changed. Adding the SD raises those lower bounds to **39 and 46**, even allowing arbitrary real-valued scores for everyone else. This bounds numerical overlap. It does not establish which file is wrong or imply deliberate editing.

For any fixed centre c, the sum of squared distances from c is at most n × (SD² + (c − mean)²), allowing either sample or population SD. A subset cannot spend more than that total. We work in sixtieths of a point and allow half a last digit either way in S13. Both centres below exceed the entire rounded mean interval, so use the lowest mean and highest SD for the most generous budget.

| Arm | Centre in ticks | Cheapest retained subset | Squared cost | Full budget |
|---|---:|---:|---:|---:|
| Sparing | 5377 | 92 of 130 | 492,017,868 | 487,040,021 |
| Standard | 5420 | 81 of 126 | 465,338,400 | 460,077,740 |

The centres were chosen from the data to expose the incompatibility. The inequality holds for every centre. Sorting individual costs gives the smallest possible cost at each count. Passing the bound would only be necessary for compatibility.

## A separate check within the workbook

For the 229 people with baseline and three-year change fields, adding the changes gives out-of-range values for social functioning (71), role functioning (23), fatigue (22) and global health (2). Counts overlap. Subtracting instead gives 25, 18, 64 and 22. Four social and two global entries fail in **both** directions. In contrast, all 256 five-year records reconstruct the supplied score in all four domains by addition, within 0.000001 points.

The original Figure S15 gives visit summaries only and cannot settle [how individual swallowing scores were linked](MRPATH.md). These baseline checks concern different domains. The discrepancy warrants comparing the original scoring script, participant crosswalk and release transformations, including whether baseline was redefined or rows were independently reordered. Reordering within an arm could break a row calculation but cannot change its baseline mean. The finding does not by itself invalidate survival outcomes or establish misconduct.

[Python checker](mrbase.py) for BMJ.xlsx from Ma and Mao, MRLN-sparing Radiotherapy Trial v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Only aggregate analysis is reproduced. [Lean 4.37.1](MrBase.lean) proves the bounded sum and numerical contradictions conditional on the inputs. The table transcription, score interpretation, overlap calculation and data extraction remain outside Lean. Appendix SHA-256: `f1bce94faf255835a25e8a80e71aa3c34cc25cd4f4ce63c098684face3f7d34b`.
