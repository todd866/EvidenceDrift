# Did anyone ask whether the patient wanted admission?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLIDZ_PRESSURE.md). Please use public evidence only.

[Lidz et al. (1997)](https://pubmed.ncbi.nlm.nih.gov/9335194/) compared patient accounts with a judgement made using patient, clinician, collateral and chart evidence. The [methods and results, pp. 368–370](https://www.academia.edu/78549759/The_validity_of_mental_patients_accounts_of_coercion_related_behaviors_in_the_hospital_admission_process) explain how a clinician could count a general invitation to describe the problem as asking about admission. A patient could hear it as an invitation to describe symptoms. The study reports recurring disagreements but gives no direct patient-by-clinician table here. Table 5 correlates each source with the combined account. Its .715 for patients and .184 for clinicians on preference cannot establish which reporter is independently accurate. Both helped construct the criterion.

## What happened to uncertainty?

Coders retained the highest rating across actors for each behaviour. Scores 1–3 became absent and 4–5 present. The paper reports 65% at 3 for asking preference. This is a coding category, not a count of explicit disagreements. The reported .733 kappa in 30 cases concerns agreement between coders.

[The 1998 paper, Methods and Table 2](https://psychiatryonline.org/doi/pdf/10.1176/ajp.155.9.1254?download=true#page=3) identifies the same recruitment dates, site counts, 433 source cases, 171 selected cases and earlier coding work. It reports 96 positives (56.8%). If the earlier percentage describes the same 171 case summaries, 111 or 112 had the middle score, leaving at most 60 positives. At least 36 of the 96 would need a different classification. Even the implied 169 denominator for that row cannot rescue this if it only drops two cases from 171.

This conditional conflict needs the original frequency table, unit behind the 65%, coding version and case linkage. Ratings by actor, an alternative denominator, a transcription error or a revised rule could change the result. The first paper treats asking as evidence against coercion. The second includes it among positive symbolic pressures alongside inducement and persuasion. Table 2 gives correlations of −.135, .101 and .167 respectively. A composite can conceal those opposite signs. The aggregates cannot identify the regression effect of removing the preference item.

## Independent arithmetic checks

[Python](lidz_pressure.py) checks all nine Table 2 rows under direct rounding to one decimal and unweighted integer counts. Persuasion (106, 61.6%), orders (49, 28.5%), threats (32, 18.6%) and legal force (57, 33.1%) each require 172. Missing observations alone cannot increase 171 to 172. [Lean](LidzPressure.lean) verifies the preference bound and the impossibility for persuasion.

[Site comparisons, p. 1257](https://psychiatryonline.org/doi/pdf/10.1176/ajp.155.9.1254?download=true#page=4) reconstruct exactly to printed precision under a likelihood-ratio chi-square with one degree of freedom. Entries are yes/no within each conditioning group.

| Question | Pennsylvania | Virginia | G² | Asymptotic p | Fisher two-sided p | Reported p |
|---|---|---|---:|---:|---:|---:|
| Negative pressure given force |32/10|15/0|6.837|.00893|.04889|<.001|
| Positive pressure given negative pressure |51/4|11/7|9.162|.00247|.00339|<.005|

The first printed statistic 6.84 itself implies p ≈ .00891. Its stated threshold fails even without reconstructing cells. The second passes. Both remain below .05 without multiplicity adjustment. The apparent strength of the first comparison is sensitive to test choice with a zero cell. Neither establishes the temporal sequence of pressures.

Source status. The 1997 full text used here is a transcription and the 1998 source is publisher PDF text. Check both against page images before public release. No patient records, direct pairwise disagreement rate, intent or changed recommendation inferred.

[Can the published subgroup and regression describe the same admissions?](LIDZ_MODEL.md)
