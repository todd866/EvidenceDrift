# Two sample sizes appear as response counts in NICE’s depression review

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FVERSIANI.md). Please use public evidence only.

**The 152 and 157 in the final response plot match both continuous-outcome sample sizes in an older NICE appendix, in the same arm order.** That appendix separately reports nonresponders. Taking their complements gives 101 and 46 responders. This changes the interpretation of one trial and much of the apparent disagreement across studies. The pooled benefit of tricyclics survives.

This updates the [earlier outlier screen](B1_JOINT.md). The evidence points to a possible column mix-up in evidence synthesis. The original extraction trail is needed to establish how it happened.

## Following the third arm

[Versiani et al.](https://pubmed.ncbi.nlm.nih.gov/2695129/) randomised 490 people. The current [B1 workbook](https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871) identifies the earlier guideline source as 2004 GL and omits moclobemide. Its Primary endpoint outcomes row 637 retains the other 326 participants. [Appendix 17c, PDF page 54](https://www.nice.org.uk/guidance/ng222/evidence/full-guidance-appendix-17c-pdf-243833301#page=54) identifies the three arms, the 50% Hamilton criterion and the baseline means and SDs. Page 72 gives the matching citation.

[Appendix 19c](https://www.nice.org.uk/guidance/ng222/evidence/full-guidance-appendix-19c-pdf-8777998552#page=263) calls the study Versiani1989A. The imipramine comparison on pages 263 and 265 and the [placebo comparison on page 299](https://www.nice.org.uk/guidance/ng222/evidence/full-guidance-appendix-19c-pdf-8777998552#page=299) share the same moclobemide arm, including 158 observations, mean −13.49, SD 8.79 and 64/164 nonresponders. That shared arm lets us cross-check the two tables without treating them as independent studies.

| Record | Imipramine | Placebo |
|---|---:|---:|
| Randomised | 164 | 162 |
| Earlier continuous score N | 152 | 157 |
| Earlier nonresponders | 63 | 116 |
| Implied responders if binary categories exhaust randomised arms | 101 (61.6%) | 46 (28.4%) |
| Current response events in B1 and B3 | 152 (92.7%) | 157 (96.9%) |

The current response counts imply just 12 and 5 nonresponders. These are also exactly the numbers without continuous scores in the earlier tables. That equality follows from the first match and adds no independent evidence.

## How far does it propagate?

[Final B3, figure 437](https://www.nice.org.uk/guidance/ng222/evidence/b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873#page=141) includes the row. The [reanalysis](versiani.py) reproduces the published totals, class risk ratio, confidence limits and Q across 34 comparisons. Re-expressing the same rows as odds ratios also reproduces all three displayed pairwise values in [B4, More severe, row 95](https://www.nice.org.uk/guidance/ng222/evidence/b4-pairwise-and-nma-comparisons-for-review-questions-2.12.2-excel-400716158874). Agreement at printed precision supports this reconstruction without uniquely identifying the input file.

| Measure (95% intervals) | Published inputs | Substitute earlier complements |
|---|---:|---:|
| Versiani response risk ratio | 0.96 (0.91–1.01) | 2.17 (1.65–2.85) |
| Imipramine subgroup risk ratio | 1.36 (1.13–1.64) | 1.41 (1.22–1.63) |
| Tricyclic class risk ratio | 1.51 (1.27–1.80) | 1.52 (1.35–1.71) |
| Class heterogeneity I² on risk ratio scale | 89% | 60% |
| Class pairwise odds ratio | 2.05 (1.66–2.53) | 2.18 (1.78–2.67) |

The script checks source hashes, extracts earlier table entries and uses a hand transcription of figure 437. It refits the random-effects model with Mantel–Haenszel centring separately for each effect scale, including an omission analysis. The alternative assumes comparable time, response definition and missing-data handling. The underlying trial table and extraction history remain unverified. We have not rerun the network model or established any recommendation change. Nothing here attributes misconduct to the trial authors.

For automated reviews, preserve the field role alongside every number. Cross-check event counts against the analysis sample sizes for other outcomes in the same arms. An ordinary range check accepts both pairs.
