# The same 10,584 people, two kidney results

A trial can keep the treatment, participants and named endpoint fixed and still change its answer by changing how an event enters the record.

In SCORED, early termination and suspension of adjudication left study forms and laboratory results incompletely reconciled. The investigators later used the laboratory records for the kidney filtration components of a prespecified composite. They retained case forms for the other components. [Table 1 of their exploratory reanalysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC11108248/) reports both versions.

| Source for the eGFR components | Sotagliflozin, of 5,292 | Placebo, of 5,292 | Hazard ratio (95% CI) | p |
|---|---:|---:|---:|---:|
| Case report forms | 37 | 52 | 0.71 (0.46–1.08) | .10 |
| Laboratory records | 87 | 136 | 0.62 (0.48–0.82) | <.001 |

The direction of the estimate stayed the same. The event count rose from 89 to 223. The point estimate moved further from one and its interval narrowed. The authors disclosed this change. This is a documented example of how ascertainment affects the conclusion, with no inference about intent.

## How many patients changed classification?

**At least 134.** Exactly 134 requires every original event patient still to count. The totals do not establish that.

For a treatment arm, let *a* be the number with an event on forms, *b* the number under the reconstruction and *x* the number counted both ways. Then *a + b − 2x* patients change binary status. This counts patients whose first event disappears or appears. It misses changes of date or component in patients who still count.

| Assumption | Compatible numbers changing status across both arms |
|---|---:|
| Only the four composite counts | 134–312 |
| Same 15 treated and 22 control dialysis or transplant patients included both ways | 134–238 |
| Every original event patient retained | 134 |

Every even total in the first two ranges is attainable under the stated count constraints. [`classificationRange`](../lean/GuidelineUse.lean#L42) proves both directions in Lean. Actual patient histories can narrow these ranges. The shared-patient assumption is motivated by the use of forms for those components and matching counts. Equal counts alone cannot prove identity.

## Was it just extra precision?

Either change alone would clear the conventional threshold in a simple interval calculation. For a log-symmetric interval with limits *L* and *U*, the multiplicative half-width is √(*U/L*). Place that half-width around the other analysis's centre.

| Diagnostic combination | Approximate upper 95% limit |
|---|---:|
| Laboratory estimate with form-based precision | 0.950 |
| Form-based estimate with laboratory precision | 0.928 |

[`scoredNewCentre`](../lean/MortalityModel.lean#L50) and [`scoredNewPrecision`](../lean/MortalityModel.lean#L55) check that both limits stay below one allowing half a hundredth of rounding in the inputs. The calculation recombines summaries. It cannot reproduce event times, refit the survival models or test a difference between the two correlated estimates. Neither analysis establishes a gold standard for kidney injury.

## Which trial was the guideline talking about?

We reached SCORED through a [Polish nephrology position statement](https://pmc.ncbi.nlm.nih.gov/articles/PMC11641270/). The paragraph ending with reference 48 names SCORED, places its population at a mean eGFR of 24 ± 4 and discusses a failure to demonstrate kidney benefit. The next paragraph uses the severity of kidney disease in that population to frame comparisons with other trials.

| | [Reference 48](https://pubmed.ncbi.nlm.nih.gov/34338408/) | [SCORED](https://pubmed.ncbi.nlm.nih.gov/33200891/) |
|---|---|---|
| Registration | [NCT03242018](https://clinicaltrials.gov/study/NCT03242018) | [NCT03315143](https://clinicaltrials.gov/study/NCT03315143) |
| Participants | 277 | 10,584 |
| eGFR entry range, mL/min/1.73 m² | 15–30 | 25–60 |
| Main comparison | HbA1c change at 26 weeks | Revised cardiovascular and heart failure composite |

The mean of 24 ± 4 belongs to reference 48. The name belongs to the other trial. The kidney composite in the reanalysis above is distinct from both primary outcomes. Failure to reach a significance threshold for one secondary outcome cannot by itself establish lack of kidney benefit in the other population. We excluded this passage from our [count of attributable comparisons](guideline_use.md).

A smaller copying error occurs in the [accompanying editorial](https://pmc.ncbi.nlm.nih.gov/articles/PMC11108235/), which gives 233 kidney events in the reconstruction. The original paper's abstract, results and treatment-arm sum agree on 223. This leaves the main contrast intact.

Two AI systems checked the source extracts and arithmetic. No human review is claimed. The event-count change is the original investigators' finding. Our contribution is the classification bound, the interval check and the audit of how these results are described elsewhere.
