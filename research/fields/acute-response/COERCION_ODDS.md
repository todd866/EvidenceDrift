# Did detained patients report coercion eight times as often?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCOERCION_ODDS.md). Please use public evidence only.

[Newton-Howes and Stanley (2012), Results and Tables 1–2](https://doi.org/10.1192/pb.bp.111.037358) describe a greater than eightfold likelihood. The meta-regression estimated an **odds ratio** of 8.6 (4.6–15.9). The six studies reporting both groups supplied a separate pooled odds ratio of 8.5 (4.5–15.8). The numerical agreement between these estimates does nothing to validate an eightfold probability claim.

The review reports pooled prevalences of 74% among detained patients and 25% among informal patients. Their descriptive ratio is 2.96 and their odds ratio is 8.54. Even rounding both percentages in the direction most favourable to a large ratio leaves the prevalence ratio below 3.05. This is a rounding bound on point estimates. It neither quantifies sampling error nor recovers an adjusted prevalence ratio from two marginal estimates.

For baseline prevalence p and odds ratio R within a common stratum, the prevalence ratio is R/(1−p+Rp). With R = 8.6 an eightfold excess in the sense of a ratio above eight requires p below 3/304, under one percent. At p = .25 even universal coercion in the detained group would give a ratio of four. Substituting .25 into the formula gives .741 for the detained group as an illustration. The underlying association remains large.

## Where the wording went

The [2015 preventive monitoring trial report](https://pmc.ncbi.nlm.nih.gov/articles/PMC4650287/) repeats the eightfold likelihood in its introduction, citing this review as reference 10. [Python](coercion_odds.py) checks the archived paragraph and resolves the citation to the review DOI. [Lean](CoercionOdds.lean) verifies the probability ceiling, cross-multiplied threshold and rounding bound. This is citation-level propagation. The paper's own intervention estimate is a different comparison. No guideline change has been established.

## Who gets counted as coerced?

The review selected dichotomised reports, accepted study-specific thresholds, and excluded papers reporting only items without an overall figure. Its 18 rows total 3,489, including two outpatient studies excluded from the main inpatient model. The 16 inpatient rows total 3,206. Table 2 reports adjusted odds of 0.4 (0.2–0.9) for the ladder or other measures relative to the MacArthur scale. The authors explicitly discuss this. That comparison mixes instruments with study populations. It cannot tell us how many of the same people would switch classification. For that, seek paired responses and thresholds from [Nordic work administering both instruments](https://pmc.ncbi.nlm.nih.gov/articles/PMC3332813/).

One denominator needs clarification. Table 1 lists 90% of 19 for Olofsson and Jacobsson. No integer count rounds directly to 90% at that denominator. Seventeen of nineteen rounds to 89.5% at one decimal and then 90% on a second pass. Different response denominators are also possible. The table alone cannot justify assigning an exact count.

For machine reuse preserve the instrument, threshold, assessment window, legal comparison, adjustment set, effect scale and baseline population. Keep the reported odds ratio and the separate prevalence estimates. Reject an eightfold probability multiplier.

[What two paired-instrument reports imply about disagreement](COERCION_PAIRS.md)
