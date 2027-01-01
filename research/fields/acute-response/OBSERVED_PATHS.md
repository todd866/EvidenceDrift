# Did the same participants improve across visits?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOBSERVED_PATHS.md). Please use public evidence only.

Across three public psychiatric trial extracts, the active arm had more responders at the final assessment and a higher proportion meeting the threshold at every scheduled assessment. **No direction reversal occurred.** In the two four-visit extracts, knowing every three-visit responder table already fixed the all-visit counts exactly. The [synthetic reversal](CARE_PATHS.md) is possible but need not be typical.

The clearest disagreement was between two measures collected on the same day. In a masked antidepressant example, the symptom scale and a patient rating each counted 28 active-arm responders. Only 19 people appeared in both groups.

## The same patients, two definitions

The [rbmi extract](https://rdrr.io/cran/rbmi/man/antidepressant_data.html) pools a random selection from three active arms and omits week eight. It cannot recover a specific drug effect. This exploratory comparison keeps 127 people with all four Hamilton scores and patient global improvement ratings at weeks four and six. One additional person had complete symptom scores only for purposes of this comparison.

At week six we compare halving HAMD17 against a patient global improvement score of 1 or 2, using the [usual rating direction](https://pmc.ncbi.nlm.nih.gov/articles/PMC2660158/). The package names the field without providing the original codebook. Neither threshold is a gold standard.

| Week six | Both | Scale only | Patient only | Neither |
|---|---:|---:|---:|---:|
| Mixed active, 62 | 19 | 9 | 9 | 25 |
| Placebo, 65 | 16 | 4 | 11 | 34 |

The classifications differ for 33/127 people. The active advantage is 14.39 percentage points on HAMD17 and 3.62 on the patient rating. The entire 10.77-point gap in contrasts arises in the placebo totals. A paired bootstrap interval for patient minus scale spans −28.21 to +6.67 points. This sample cannot establish a systematic difference between the measures.

All nine active scale-only responders rated themselves 3. Expanding the patient threshold to include 3 gives 53/62 versus 49/65, a 10.10-point contrast. Restricting it to 1 gives 6/62 versus 5/65, or 1.99 points. A threshold mismatch can coexist with perceived improvement. Requiring response at both weeks four and six instead gives contrasts of 13.80 points on HAMD17 and 9.11 on the patient rating using 1 or 2.

## How much does timing change the answer?

We compared the same complete histories within each row. Positive differences favor the active arm. The all-visit rule requires early onset and repeated improvement. It cannot establish uninterrupted benefit between visits.

| Extract, active vs comparator | Final responders | Final gap | Last two gap | All responders | All gap (95% bootstrap interval) |
|---|---|---:|---:|---|---:|
| Computerized therapy vs usual care | 19/27 vs 12/25 | +22.37 | +8.15 | 7/27 vs 5/25 | +5.93 (−17.19 to +28.74) |
| Pooled antipsychotics vs placebo | 154/248 vs 16/64 | +37.10 | +30.04 | 42/248 vs 1/64 | +15.37 (+9.73 to +20.61) |
| Masked antidepressant example | 29/63 vs 20/65 | +15.26 | +14.87 | 4/63 vs 1/65 | +4.81 (−1.49 to +11.21) |

For the antipsychotic comparison, 112 active-arm final responders missed at least one earlier threshold. **105 first reached it later and remained above it at subsequent visits.** Only seven lost it and regained it. In the antidepressant example the corresponding split was 24 and one. For computerized therapy it was eight and four. Calling the whole gap relapse would be wrong.

## What survives compression?

For each complete cohort, keep only the number responding at each visit. Next keep all pairwise binary response tables. For each information set, minimize and maximize the all-success cell among nonnegative integer tables with those margins. Separately, use all baseline histories, counting anyone with a recorded failure as unable to succeed at every visit. Allow each missing visit either classification. These are feasible ranges in percentage points, not sampling intervals.

| Extract | Visit counts alone | All pairs | All baseline histories with missing visits unresolved |
|---|---:|---:|---:|
| Computerized therapy | −24.00 to +44.44 | −5.19 to +13.33 | −7.37 to +8.81 |
| Antipsychotics | −6.25 to +21.37 | +14.97 to +18.15 | +8.17 to +18.03 |
| Masked antidepressants | −7.69 to +7.94 | +3.27 to +6.35 | +3.63 to +4.82 |

For the two four-visit examples, the exact three-visit margins force 7 versus 5 and 4 versus 1 all-visit responders respectively. The code independently checks this using the alternating-cell argument from [CarePaths](CarePaths.lean). Multiplying marginal response probabilities as if independent would predict gaps of 7.26, 4.94 and 0.21 points in table order. For example, the masked active arm has 6.35% observed all-visit response against 0.34% under independence.

## Sources and limitations

* [HSAUR BtheB](https://stat.ethz.ch/CRAN/web/packages/HSAUR/HSAUR.pdf#page=7) supplies 100 people, 52 with all follow-ups. The [cited trial](https://pubmed.ncbi.nlm.nih.gov/12622301/) randomized 167. The extract selection is unclear. We use at least a 50% BDI-II reduction at months 2, 4, 6 and 8.
* [NIMH schizophrenia extract](https://hbiostat.org/data/repo/schizophrenia) has 437 people, 434 with baseline, 312 complete at weeks 1, 3 and 6. We use a two-point drop on IMPS item 79 as an exploratory threshold, retaining fractional scores. At one point, the final, last-two and all-visit gaps are +33.87, +34.32 and +25.86. Even the missing-visit range remains positive at +14.39 to +34.10.
* The masked example has 172 baseline histories, 128 complete at weeks 1, 2, 4 and 6. We use at least a 50% reduction in HAMD17. The package reports removal of post-discontinuation observations. The all-visit bounds cannot answer what happened after discontinuation to someone who already missed an early threshold.

[Plan and extension](OBSERVED_PATHS_PLAN.md) · [Hash-pinned calculations](observed_paths.py). The plan preceded our first two score extractions for this analysis. We added the third example and timing decomposition after seeing the first two results. Patient ratings were exploratory. Intervals use 20,000 within-arm participant bootstrap draws and percentile endpoints. Sparse responses, especially one control responder, limit their precision. No adjustment for selection into full follow-up, multiplicity or dependence by clinical site. These are descriptive contrasts in convenience extracts. They do not overturn the parent trial analyses or estimate the frequency of reversals across psychiatry.
