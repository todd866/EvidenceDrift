# Which biopsy policy wins at 15%?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FDECISIONCURVE.md). Please use public evidence only.

[Rajendran et al.](https://doi.org/10.1093/bjr/tqad027) report that above a 13.9% decision threshold their higher-threshold pathway has the highest net benefit. **At 15%, their formula and published counts instead favour the lower-threshold pathway.** The estimated advantage is small, 1.17 net true-positive equivalents per 1,000 men. These are retrospective comparisons against recorded diagnoses.

The [EAU guideline](EAU26.md) cites this cohort when discussing the safety of risk-based biopsy. We have not established that it adopted these decision-curve boundaries.

## A check using only the men whose eligibility changes

Let p denote the risk threshold used to trade off unnecessary biopsies against significant cancers detected. It is distinct from a PSA density cutoff. With N men, T recorded significant cancers selected and B men selected for biopsy, the paper’s formula is

    net benefit = [T − (B − T) × p/(1 − p)] / N
                = (T − B × p) / [N × (1 − p)].

The denominators are common. A more inclusive policy beats a nested alternative exactly when the significant cancer fraction among additional referrals exceeds p.

| Policy | Men selected | Recorded significant cancers selected | Other referrals |
|---|---:|---:|---:|
| All | 2,055 | 623 | 1,432 |
| MRI | 942 | 589 | 353 |
| Lower threshold | 936 | 590 | 346 |
| Higher threshold | 763 | 562 | 201 |

Going from higher to lower adds three cells from Table 4. The highest PSA density group with PI-RADS 1–2 contributes 9/70. The two middle density groups with PI-RADS 3 add 9/63 and 10/40. Together these give **28/173 = 16.18%**. The same difference follows independently from Table 5. At 15% the lower policy gains 28 detections for 145 additional referrals without recorded significant cancer.

The other crossover is 33/1,119 = 2.95% between all and lower. Lower also selects one more recorded significant cancer than MRI while requiring six fewer biopsies. With fixed rules and the recorded outcomes, lower therefore wins against all, MRI, higher and none between **2.95% and 16.18%**. The paper reports 3.6% to 13.9%. No unpublished model, smoothing or alternative input set was assumed.

A possible source of confusion is the negative biopsy column in Table 5. For biopsy-all, 1,236 excludes both significant and insignificant cancers. For the other three policies the printed counts equal referrals minus significant cancers alone, including insignificant cancers. Substituting 1,236 for 1,432 gives 33/(33 + 1,236 − 346) = 3.58%, close to the first reported boundary. Our [subsequent figure check](CURVEFIG.md) strongly favours 1,432 for the plotted biopsy-all line. The numerical coincidence with 3.6% does not explain the graph.

## The pooled winner changes with the study period

The [two supplementary tables](https://pmc-oa-opendata.s3.amazonaws.com/PMC11027333.1/tqad027_supplementary_data.docx) add back to every cell in Table 4.

| MRI period | Additional significant cancers / referrals | Lower vs higher crossover | Best of five at 15% |
|---|---:|---:|---|
| Through March 2019 | 20/104 | 19.23% | Lower |
| From April 2019 | 8/69 | 11.59% | Higher |
| Combined | 28/173 | 16.18% | Lower |

The period split is descriptive. It does not identify an effect of changing PI-RADS versions. At 10% MRI alone narrowly wins in the later period, whereas lower wins overall.

## How much missing disease would change the result?

For lower versus MRI, at 10%, the score difference after multiplying by N × (1 − p) is 1.6 + x − y. Here x and y count additional significant cancers in lower-only and MRI-only referrals respectively. Shared cases cancel. **Two more unrecognised cancers in the MRI-only group than in the lower-only group would reverse that comparison.** This is a sensitivity condition. It does not say two cases were missed.

The paper classified 897 men who did not undergo biopsy as negative after follow-up. Its published risk tables do not cross-tabulate those men by verification status within the switching groups. We cannot bound the actual imbalance tightly enough to resolve that comparison. Diagnosis under a hypothetical biopsy is also uncertain.

[Python replay](decisioncurve.py) checks hashes, all matrix margins, temporal reconciliation, policy counts and exact rational scores. [Lean 4.36.0](DecisionCurve.lean) verifies the score comparisons and sensitivity condition given those counts. Neither verifies which inputs generated the paper’s figure or establishes an optimal policy for future patients.
