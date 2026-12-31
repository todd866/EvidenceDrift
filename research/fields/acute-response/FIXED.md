# Can a six-point difference hide disagreement about a quarter of patients?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FFIXED.md). Please use public evidence only.

Yes. In three depression trials, 38% met the symptom threshold, 32% met the disability threshold and 23% met both. That leaves about 15% with symptom remission alone and 9% with functional remission alone. Subtraction cancels these errors in opposite directions. It reports a six percentage point gap while the two labels disagree for about 24% of people.

[Sheehan et al. (2011)](https://pubmed.ncbi.nlm.nih.gov/21102344/) explicitly studied this divergence. Our addition is to bound the disagreement under rounding, test what one binary label can recover and audit the construction of the functional target. This independent duloxetine programme used fixed cutoffs, unlike the [desvenlafaxine trajectory analysis](LINKED.md).

## What does the best rule using one symptom bit miss?

[Methods and results, pp. 77–78](https://doi.org/10.1097/YIC.0b013e328341bb5f). Rates are percentages of each reported group, combining active and placebo arms. Symptom cutoffs are HAM-D ≤7, MADRS ≤10 or HAM-A ≤7. The headline functional criterion is SDS total ≤6. The methods also discuss domain scores ≤2. A total of six alone permits a single domain of six.

| Group | N | Symptom | Function | Both | Symptom minus function, pp | Disagreement, % allowing rounding |
|---|---:|---:|---:|---:|---:|---:|
| Depression HAM-D, 8 weeks | 1,419 | 38 | 32 | 23 | +6 | 22.13–25.86 |
| Depression HAM-D, 24 weeks | 1,419 | 48 | 40 | 34 | +8 | 18.18–21.85 |
| Depression MADRS, 8 weeks | 755 | 57 | 37 | 31 | +20 | 30.33–33.77 |
| Depression MADRS, 24 weeks | 755 | 68 | 52 | 48 | +16 | 22.12–25.83 |
| Anxiety HAM-A, 10 weeks | 1,847 | 30 | 45 | 25 | −15 | 23.12–26.91 |

Each row uses the stated N as common denominator and allows half a percentage point either way for each printed proportion. These are arithmetic ranges, not confidence intervals. The MADRS subset covers two of the three depression studies. Scale and cohort both change. The extension overlaps the acute cohort and uses endpoint observations. These rows cannot establish individual recovery paths or a treatment effect.

Of the acute HAM-D symptom remitters, 37.52–41.39% missed functional remission. In generalised anxiety the larger discrepancy runs the other way. Among functional remitters, 42.82–46.07% missed symptom remission. The trials differ in duration, entry requirements and scales. A biological explanation for the reversal would require more evidence.

[Python](fixed.py) enumerates feasible four-cell tables and compares all four possible mappings of one symptom bit to the functional bit under equal error costs. Copying the symptom label minimises mistakes in every compatible table. Disagreement equals symptom rate plus function rate minus twice the joint rate. [Lean](Fixed.lean) verifies the cancellation identity and acute sign reversal even with unknown positive common denominators, bounding the disagreements at 22–26% and 23–27%. Separate denominators would invalidate this reconstruction.

## What does the disability label actually observe?

The [scoring description on p. 77](https://www.academia.edu/82218312/Assessing_remission_in_major_depressive_disorder_and_generalized_anxiety_disorder_clinical_trials_with_the_discan_metric_of_the_Sheehan_disability_scale) substitutes the average of social and home ratings when work or school is missing. Other missing domains invalidate the total. With social and home scores of two each, the imputed work score is two and the total six. An observed work score of three would make it seven. The imputed case passes even the stricter per-domain rule. Lean checks the ambiguity for the total criterion. This is a possible record, with unknown frequency. Work may also be inapplicable.

For reuse in clinical AI, preserve the observed domains, whether work applied, how missing scores were filled, and whether the score came from the scheduled visit. Job retention and return to work need direct follow-up. No classifier can learn the actual missing work score from this arithmetic alone.

Pending independent review.

[What happens with register-based work outcomes?](IBBIS.md)

[Reconstruct symptom and functional remission by randomised arm](LUR_JOINT.md)
