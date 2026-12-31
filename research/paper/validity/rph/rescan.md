# When the intervention changes who gets measured

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Frescan.md). Please use public evidence only.

A [single-centre head injury study](https://tsaco.bmj.com/content/10/4/e001892) introduced selective repeat imaging. The [published PDF](https://tsaco.bmj.com/content/10/4/e001892.full.pdf#page=7) reports worsening on repeat head CT as 5% in both groups. The probability of looking for it changed substantially.

| Table 3, reconstructed | Before | After | Two-sided Fisher p |
|---|---:|---:|---:|
| Patients rescanned | 56/62 (90.3%) | 46/83 (55.4%) | |
| Detected worsening per analysed patient | 3/62 (4.84%) | 4/83 (4.82%) | 1.000 |
| Worsening per rescanned patient | 3/56 (5.36%) | 4/46 (8.70%) | 0.698 |

The printed percentages match the second row and the printed p of 0.7 matches the third. The paper allows several tests. This reconstruction cannot recover the actual code. There is also a small rounding discrepancy (46/83 prints as 56%). The results text says four underwent repeat scans, while the table gives four worsening and 46 repeat scans. We use the table because the surrounding text also reports a majority rescanned.

## How little unobserved change would matter?

Suppose everyone could have received a comparable assessment at a fixed time, with each observed scan measuring that same binary outcome. This assumes comparable timing and ignores changes in treatment before imaging. There are 6 and 37 unobserved results. With no restriction on those results the post-minus-pre difference spans −9.70 to +44.56 percentage points. These are logical bounds on the two cohorts, not confidence intervals or estimates of harm.

Give selective imaging a strong assumption. In each realised cohort, the fraction worsening among unscanned patients cannot exceed the fraction among those scanned. Then at most floor(6 × 3/56) = 0 and floor(37 × 4/46) = 3 further cases are compatible. A tendency to select higher-risk patients in expectation would be weaker than this assumption.

| Additional post cases | Difference in percentage points |
|---:|---:|
| 0 | −0.019 |
| 1 | +1.185 |
| 2 | +2.390 |
| 3 | +3.595 |

[Lean](Rescan.lean) checks that both directions satisfy the restriction and derives the one-case tipping point. The [source checker](rescan.py) reads the versioned table and computes exact bounds. No extra cases have been found. Imaging changes and clinical deterioration are different endpoints. The study reports zero neurosurgical procedures and in-hospital deaths in the analysed cohorts and explicitly acknowledges limited power. The ICU reduction is substantial even allowing for the inconsistent post ICU quartile in the abstract and table.

## Which patients does the safety claim cover?

Figure 3 starts with 461 post patients. It removes 364, then 10 under-triaged, 3 over-triaged and one unrelated ICU admission to reach 83. The text explicitly reports no serious events of the listed kinds among the ten under-triaged. Excluding classification errors from the main analysis still changes the question from performance as deployed to outcomes among selected patients. The 97 remaining after the first exclusion include both directions of error, so they cannot all be interpreted as one classification label under the definitions in the text.

The 97% accuracy claim survives a separate [integer feasibility check](rescan_months.py). Treat Figure 4's 17 monthly pairs as nearest whole percentages, half up. Assume 461 eligible cases, 13 errors among applications, pooled use of 83% and pooled accuracy of 97%. Search all integer monthly counts with those totals, first without and then with a positive unplotted January count. Each total from 381 through 384 applications is possible when accuracy uses applications. Using all eligible patients as the monthly accuracy denominator is incompatible with 13 errors under those assumptions. These are constructed witnesses. Actual month counts and January coverage remain unknown.

## Resources and follow-up

The [abstract](https://pubmed.ncbi.nlm.nih.gov/41158728/) projects 188 ICU days saved and reports 38 repeat scans avoided. The results give 92 versus one ICU day over different accrual periods. Applying the earlier rate to 83 patients gives 83 × 92/62 − 1 = 122.16 days. The analogous calculation for patients receiving any repeat scan gives 83 × 56/62 − 46 = 28.97 patients. A count of patients cannot establish the total number of scans. Neither calculation validates the projections. The article, electronic record illustration and STROBE checklist did not supply a reproducible projection horizon and formula.

For a prospective audit, keep all eligible presentations, assignment, overrides and actual imaging times. Link subsequent urgent care and procedures across facilities under the same follow-up protocol. Report the clinical endpoint for everyone and the imaging yield separately. This can test clinical safety without requiring an extra scan solely for research.
