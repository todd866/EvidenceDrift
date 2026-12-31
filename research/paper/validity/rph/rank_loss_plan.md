# Rate prediction and ordering with a fixed outcome

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Frank_loss_plan.md). Please use public evidence only.

After the exploratory under-35 Q025 result, hold that label, features, folds and ridge penalty fixed. Earlier validation uses the 2021 to 2022 transition. Repeat for 2022 to 2023. Both train on 2020 to 2021 outside each testing state. Years overlap for the earlier exercise, but training excludes held-out states and matching IDs. The CDC public success-rate API catalogue lists 2020–23. No claim of independent prospective replication.

Compare carrying forward Q025, an increasing affine calibration of Q025 fitted in each training fold (least squares slope floored at 0.001), and the four-variable ridge model. Report RMSE and equal-pair gap in realised Q025 against carry-forward, disagreement count and gap, state resampling and leave-state-out range. Verify calibration preserves all ordering and ties. Repeat by age and for Q019 as secondary checks.

Before retrieving diagnosis-specific Q025 outcomes, plan a transport test. Apply models trained on unfiltered under-35 clinics to each of eight CDC diagnosis filters separately for 2022–23, using each filter's own feature values. Report all usable subsets, no pooled significance. Do not interpret fewer than 100 same-state pairs as a replication test. Diagnosis groups overlap. Positive complete decimals only. Prior diagnosis-level Q011/Q019 order summaries are already known. Filter-level Q025/Q027 are new. No claims about referral effects.
