# Which order holds for new patients?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fnew_patient_plan.md). Please use public evidence only.

Freeze before fetching Q025 and Q027. This follows the exploratory clinic_order comparison. Use published clinic summaries only. No patient linkage or causal interpretation.

Primary comparison uses the 2022 release to order same-state clinic pairs for patients under 35 using their own eggs, no diagnosis filter. Include only discordant pairs strictly ordered on both Q011 (deliveries per intended retrieval) and Q019 (per transfer), where the rankings favour opposite clinics. Match state and clinic ID to the 2023 release. Primary target is Q025, live-birth deliveries among patients with no prior ART after one intended retrieval. Report the mean target difference in percentage points oriented toward the higher Q011 clinic. Count wins, losses and ties. Weight pairs equally. Reuse the prior decimal-only, positive-value restriction, with a zero-inclusive sensitivity.

Secondary analyses use Q027 after all intended retrievals and Q019 as a target favouring continuity of the competing metric. Repeat for the remaining age bands, for prior gaps of at least five points on both measures, and across all US pairs as a descriptive sensitivity. Report missing coverage. Repeat with the 2021 release as predictor of 2023 to widen the lag. This is a retrospective comparison, not a claim that figures were available before patients chose clinics. New patient data overlap with all-patient measures within releases. No inference of patient-level benefit.

For within-state comparisons resample state blocks, not pairs, with replacement 10,000 times, seed 2023. Report percentile limits for the mean when at least ten contributing states. Check influence by dropping each state. No multiplicity-adjusted claims for secondary analyses.
