# How much of a depression trial fits its severity label?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSEVERITYSHAPE.md). Please use public evidence only.

Two synthetic populations can match **every arm's sample size, mean and sample SD** in one NICE severity calculation. In one, 39 of 82 people meet the cutoff. In the other, all 82 do. No rule given only those summaries can always decide whether at least 70% qualify.

[Review B, protocol page 230](https://www.nice.org.uk/guidance/ng222/evidence/b-treatment-of-a-new-episode-of-depression-pdf-11131004415#page=230) proposes exploring whether at least 70% of a study sample is above the cutoff under a normal distribution. [Workbook B1](https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871) separates a label based on the mean (Severity columns F/G) from estimated proportions (H/I). We test the proportion on the assigned side, applying the 70% question symmetrically. This is an audit of the interpretation of the label. We found no evidence that NICE excluded studies using this 70% rule.

## An exact counterexample at a real trial's scale

Severity row 456, Mynors-Wallis 1995, estimates 74.67% at or above 16 on the 17-item Hamilton scale. The workbook uses 82 participants who attended at least four sessions out of 91 randomised. The [earlier study table](https://www.nice.org.uk/guidance/ng222/evidence/full-guidance-appendix-17b-pdf-243833300#page=73) also describes the trial. The following two hypothetical rosters use only integer scores 14–30, consistent with the workbook's minimum of 13.

| Arm | N | Mean (SD) | Sum | Sum of squares | At least 16, roster A | Roster B |
|---|---:|---:|---:|---:|---:|---:|
| Problem solving | 29 | 19.4 (4.9) | 563 | 11,603 | 14 | 29 |
| Amitriptyline | 27 | 19.1 (4.8) | 516 | 10,460 | 12 | 27 |
| Placebo | 26 | 18.4 (3.6) | 478 | 9,112 | 13 | 26 |

The sums and sums of squares agree exactly across rosters. Their implied means and SDs round to the workbook entries. [Lean 4.34.1](SeverityShape.lean) checks both histograms and proves that no function of those arm summaries can always recover the 70% decision. The proof requires no axioms. The [Python analysis](severityshape.py) checks the source and rounding. Neither roster estimates what actually happened.

## How often do the summary statistics settle the question?

We joined by study ID because worksheet rows can shift. Of 676 matched records, 605 had a computable mean classification, all agreeing with the endpoint sheet. We reproduced all 486 numeric Gaussian proportions. Of these, 406 reached 70% on the labelled side. Missing and error cells were excluded.

We examined all 261 numeric records using [HAM-D17](https://site.thoracic.org/assemblies/pr/outcome-measures/anxiety-and-depression-outcome-measures) (0–52) or [MADRS](https://www.apa.org/depression-guideline/montgomery-asberg-scale.pdf) (0–60). B1 sets the cutoffs at 16 and 22 respectively.

| Workbook normal estimate | At least 70% forced by moments | Both sides of 70% feasible |
|---|---:|---:|
| At least 70% | 169 | 65 |
| Below 70% | 0 | 27 |

In 20 of the 234 records clearing 70%, the relaxed model even permits a minority on the assigned side. The model preserves each arm's printed mean and second moment, treats SD as a sample SD, and optimises the mass on the assigned side over integer score values. It checks the primal and dual solutions and combines arm bounds by sample size. The empirical second moment is mean² + SD² × (n−1)/n.

These are bounds on distributions with fractional masses. They do not generally enforce integer participant counts, trial eligibility, within-person histories or rounding uncertainty. Eligibility can settle the question immediately. For example, Raskin 2007 lists a HAM-D minimum of 18, which would settle membership if enforced on the same baseline measure. The 65 are cases where the supplied moments alone leave ambiguity under this model, not demonstrated misclassifications. The exact finite example above avoids the fractional-mass caveat.

## The trajectory claim needs a separate test

In [Kranzler 2006](https://ucsdim.com/wp-content/uploads/2022/11/Sertraline_Treatment_of_Co_occurring_Alcohol.4.pdf#page=5), Hamilton response at a 50% reduction showed a treatment-by-stratum interaction (p = .001). Our [reconstruction](KRANZLER.md) reproduces it. Three other views temper that result.

* Mean Hamilton improvement gave a 2.40-point difference between treatment effects in the two strata (approximate 95% interval −0.35 to 5.15, p = .087). This uses independent arms and workbook change SDs and counts, without covariate adjustment.
* The analogous self-reported Beck response interaction had p = .78. The paper reports no clear medication advantage for days abstinent in either stratum. These results do not establish equivalence or a statistically significant difference between the instruments.
* The trial split participants after a placebo lead-in by current Hamilton score, at 17. NICE's study-level cutoff is 16. A participant scoring 16 belongs to trial group B but reaches the workbook cutoff. The groups do not isolate prior trajectory from current severity.

To test whether history adds information, compare patients at overlapping randomisation severity with different pre-randomisation courses, then estimate treatment interactions on prespecified outcomes. The two published strata alone cannot supply that comparison.
