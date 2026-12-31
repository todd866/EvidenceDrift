# Who disappears when a registry raises its threshold?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fvisibility.md). Please use public evidence only.

Norway's [2023 report, p 16](https://nkt-traume.no/wp-content/uploads/2024/10/Arsrapport-for-2023-26.09.2024.pdf#page=16) identifies a reporting difficulty for patients with New Injury Severity Score (NISS) 13 or 14 who arrived without a trauma team. The [2024 council agenda, p 100](https://nkt-traume.no/wp-content/uploads/2025/09/Arsrapport-for-2024-01.09.2025.pdf#page=100) asks whether to exclude them. A [2026 study](https://doi.org/10.1007/s00068-026-03091-x) examines that question in records from 2017–21. Its discussion acknowledges incomplete capture, the effort involved and the feedback that would be lost. I found no adoption decision in these sources.

## The plotted probabilities disagree with the equation

[Table 1 and Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12957029/#Fig3) describe a logistic regression. Taking age in years, men as reference, and f = 1 for women gives the printed linear predictor

    −3.086 + 0.0263 age − 0.509 f + 0.017 age f

The table heading describes receiving a team. The figure describes the opposite outcome. At age 75 the alternatives give the following probabilities of **no team**.

| Stratum | Read from figure | Model if predicting no team | Complement if predicting team | No-team model with intercept omitted |
|---|---:|---:|---:|---:|
| Men | 87.9% | 24.7% | 75.3% | 87.8% |
| Women | 94.2% | 41.4% | 58.6% | 93.9% |

[Replay](visibility.py) measures red and blue contrast on the source JPEG. The visual axis calibration puts age zero at x = 87, adds 5.345 pixels per year and maps y = 487 to zero and y = 24 to one. We sampled every five years from 0 through 100 except 30, where the curves cross. Across 40 points the mean absolute discrepancies are 55.12, 27.34 and 0.17 percentage points respectively. The last model misses by at most 0.42 points. Shifting the sampling columns right by up to two pixels and the vertical calibration by ±2 pixels keeps its worst error below 1.3 points. With the published slopes fixed, the mean implied logit intercept below age 50 is +0.011. Applied to the older points it gives a mean absolute error of 0.11 points. This is a diagnostic on one graph, with no independent validation cohort.

Omission of the intercept is a close numerical explanation. Different model specifications or a mislabeled plot remain possible. The fit sample, outcome coding, transformations and plotting code are needed to assign the cause. The article restricts access to the source records. We cannot establish which curve is calibrated to patients.

**A rank-based check would miss this entirely.** Subtracting a constant preserves every ordering and tie, hence the empirical ROC curve for the same labels. [Lean](Visibility.lean) proves order preservation on the printed scores and opposite sides of a 50% cutoff for both sexes at every integer age from 12 to 83. This is a diagnostic cutoff. The study did not direct clinicians to act at 50%.

There is also a check against the sample total. For nonnegative age, the zero-intercept model assigns men at least 50% and women over 37%. If all 2,151 patients in groups 1 and 2 formed the unweighted fit sample, at least 330 were men from group 1 alone given the reported sex mix. The sum of model probabilities would exceed 815, violating the usual fitted-intercept score equation for 815 observed no-team cases. That check is conditional on the fit population and model. It does not depend on the graph's pixels.

## What the proposed exclusion would hide

[Figure 1 and Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12957029/#Tab3) separate 815 patients without a team from 1,336 with one at the same NISS scores. Another 234 have independent eligibility criteria. The analysis removes them from group 1. Within the first two groups alone, deleting group 1 removes **37.9% of records and 57.1% of known 30-day deaths**. Complete-case mortality falls from 77/2,127 (3.62%) to 33/1,317 (2.51%) with no change in care. This is a replay of the analysed comparison. Other eligibility routes mean it is not a whole-registry forecast.

| Recorded outcome | No team | Team | Range if every unreported result can go either way, no team vs team |
|---|---:|---:|---|
| 30-day mortality | 44/810 | 33/1,317 | 5.40–6.01% vs 2.47–3.89% |
| ICU admission | 77/813 | 527/1,332 | 9.45–9.69% vs 39.45–39.75% |
| Higher-level transfer | 28/520 | 117/1,211 | 3.44–39.63% vs 8.76–18.11% |

These are extreme completions within listed group sizes. Some endpoints may be undefined for some patients. The transfer ordering is not identified under these assumptions. The mortality ordering survives even assigning all 234 special cases to the no-team arm as survivors and all 19 unobserved team outcomes as deaths. An additional 82 unregistered no-team survivors would suffice to erase that extreme contrast. The groups differ substantially in age, comorbidity and mechanisms. These data cannot establish preventable deaths or the effect of activating a team.

The national undertriage indicator uses ISS above 15. For consistent coding, ISS ≤ NISS. Removing NISS 13–14 alone leaves both sides of that indicator unchanged. A surveillance system can therefore lose observations of deaths and transfers without moving its headline measure at all.

## Source checks before interpreting intervention rates

* The Results say intubation and thoracostomy were confined to groups 2 and 3. Table 3 records 22 in-hospital thoracostomies among 815 in group 1. The prehospital row is zero. The timing distinction matters.
* The methods describe 1,969 miscoded interventions and the caption describes excluded patients. If they were distinct people excluded from the hospital procedure denominators, at most 42,232 would remain. The intubation and thoracostomy denominators total 43,414 and 43,365. Repeated procedures or suppression of specific codes could explain the mismatch. The affected patient count and denominator policy are unresolved.
* Table 2 gives 257/808 as 34.0% for ASA ≥3 in group 1. The fraction gives 31.8%. Group 3 mortality is 1,381/40,875 or 3.38%, printed as 3.2%. The replay also records smaller rounding mismatches.

For an audit after a threshold change, keep a sample of otherwise excluded patients ascertained independently of activation. Link the first available signs, activation decision, intervention and mortality records. Preserve the reason for missing outcomes and independent eligibility. Without this sample, the apparent improvement in a registry cannot distinguish fewer deaths from fewer opportunities to count them.

[Independent grouped calibration check](score_check.md) tests Table 1 against Figure 2 without using Figure 3.
