# A lower undertriage rate can mean more missed emergencies

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fintervention.md). Please use public evidence only.

In a [five-centre hospital trauma study](https://tsaco.bmj.com/content/9/1/e001280), applying a single model threshold to everyone reduced the displayed undertriage rate from **13.1% to 13.0%**. Yet it would have left **two to four more** patients with emergency interventions outside the full response. Tuning the threshold separately at each hospital gave a real improvement on this retrospective classification task. That distinction matters for a hospital considering adoption.

These are reconstructions from aggregate results. The study was observational. Clinicians provided usual care, and model output did not decide activation or destination. No treatment effects, avoidable deaths or current Perth results follow from these counts.

## Which question does the denominator answer?

The study included adults who already had a trauma activation. Its NEI-6 outcome includes interventions within six hours such as chest drainage, intubation and operations, plus a transfusion criterion within four hours. The study treated a recorded intervention as indicating need for a full response. Without evidence about those never activated or those who needed an intervention but did not receive it, the comparison stops short of assessing all arrivals.

We used the interpretation of [Tables 1, 3 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC11086287/) that simultaneously reconciles the main subgroup and overall rates. Undertriage counts intervention cases among those assigned less than a full response (FN divided by FN + TN). Overtriage counts non-intervention cases among those assigned a full response (FP divided by TP + FP). This is inferred from the printed numbers. The fraction missed **among all patients with interventions** instead has denominator TP + FN.

| Policy for the same 2,476 people | Full responses | Interventions outside full response | Published undertriage | Fraction missed among 678 intervention cases |
|---|---:|---:|---:|---:|
| Usual care | 967–970 | 197–198 | 13.1% | 29.1–29.2% |
| One threshold of 0.245 | 931–934 | 200–201 | 13.0% | 29.5–29.6% |
| Threshold selected for each hospital | 1,216 | 115 | 9.1% | 17.0% |

The common threshold makes fewer full calls. The lower tier grows enough to dilute its slightly larger number of misses. A hospital that values a reduction in unnecessary calls might accept that exchange. It cannot claim fewer missed cases on these figures. The locally tuned version buys 82–83 fewer misses with 246–249 extra full responses. The paper selected cutoffs on the validation data at each site. This estimates how well a locally chosen cutoff fitted those cases. Future performance with the cutoff frozen remains open.

### How we recovered the tables

For each possible number of full calls, enumerate the integer errors matching both displayed percentages. Retain tables matching sensitivity and specificity when given. Allow exact rounding ties in either direction. Table 3's blunt and penetrating injury rows each admit one table under these assumptions.

| Injury | Full, intervention | Full, no intervention | Lower, intervention | Lower, no intervention |
|---|---:|---:|---:|---:|
| Blunt | 302 | 415 | 110 | 1,134 |
| Penetrating | 261 | 238 | 5 | 11 |
| Combined | 563 | 653 | 115 | 1,145 |

The displayed **31.2%** for penetrating trauma comes from five interventions among just 16 lower responses (31.25%, an exact tie). Of 266 patients with interventions, **five were missed (1.9%)**. For blunt injuries the displayed rate is 8.8%, yet 110/412 (26.7%) were missed. **Which injury group looks most poorly served reverses with the denominator.** Nearly everyone with penetrating injury gets a full response under this classifier. Its specificity is only 4.4%.

The age partition independently permits that same combined table. Among older people the model would miss 38/104 intervention cases (36.5%), although the displayed undertriage rate is 8.4%. Two race rows do not admit integer tables at the demographic denominators under the same assumptions. Omitted observations, rounding or different analysis sets need clarification before subgroup comparisons.

The overall row alone permits three tables with 677 or 678 intervention cases. The [Lean reversal theorem](Intervention.lean) uses those aggregate constraints directly, without needing the subgroup counts. Forcing the same event count for all three policies suffices to prove the common threshold has more misses and fewer full responses than usual care. The numerical ranges in the first table use the more informative partition total of 678.

## How much of the benefit travels?

Table 4 lists site sizes 1,748, 269, 254, 223 and 82. They sum to **2,576**, exactly 100 above the reported validation total. We do not know which cell is wrong. The following is a conditional repair, separate from the preceding results. Keep the four smaller sites as printed and infer the largest as 1,648. Use the site rates in [Appendix 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11086287.1/tsaco-2023-001280supp003.pdf) and require consistent intervention counts under each policy and consistency with the pooled results. Two solutions survive, differing only in the largest site's usual-care counts.

| Hospital | Usual → model full responses | Usual → model missed interventions |
|---|---:|---:|
| Wisconsin | 779 or 781 → 975 | 154 or 155 → 78 |
| King Saud | 28 → 68 | 16 → 15 |
| Kentucky | 54 → 46 | 11 → 12 |
| Florida | 46 → 34 | 3 → 2 |
| Ohio | 61 → 93 | 13 → 8 |
| Four smaller sites combined | 189 → 241 | 43 → 37 |

In this reconstruction **76 of 82 or 77 of 83 net fewer misses** come from the largest site. The paper used earlier data from the largest prospective site during retraining and later cases for validation. That site offers temporal validation within a familiar institution. The other four contribute six fewer misses together. This concentration could reflect volume, case mix, baseline rules or threshold selection. It does not demonstrate patient overlap or leakage.

As a check, equal-tail exact binomial intervals reproduce 39 of the 40 site confidence limits in Appendix 3 in each solution. For Kentucky's 25/54 usual-care overtriage, the upper limit is 60.4%, against 62.4% printed. We used interval agreement as a diagnostic, without assuming the authors' interval method or silently replacing the source value.

### Which errors does the institution pay for?

The paper describes giving false negatives four times the weight of false positives when selecting a cutoff based on sensitivity and specificity. To illustrate why rates and counts can give different answers, put that weight on **counts** in a separate calculation. For the four smaller sites, missed interventions fall by six, but full calls without intervention rise by 46. At four units per missed intervention, the total loss rises by 22 units. With the largest site included it falls by 164 or 167 units. The four-site break-even ratio is 46/6, or about 7.67. This is not a reimplementation of the paper's index or an estimate of actual harms.

## Why the Utrecht result cannot settle this

The [Dutch external validation cohort](https://link.springer.com/article/10.1007/s00068-026-03175-8) lists 150 emergency interventions. It does not give the joint intervention counts needed for our [same-volume severity comparison](capacity.md). The Dutch outcome need not use the same definition as NEI-6.

Even if all 150 interventions were among the 920 anatomically severe cases, **either policy could capture all 150 and the other none**. For any compatible model yield k between 586 and 641, put k−150 severe cases in both higher groups, 798−k in the service alone, 150 in the model alone and 122 in neither. Both exclusive groups can hold all 150 interventions. Nonsevere routing can fill the remaining slots. These are possible tables, not estimates of what occurred. This construction keeps intervention labels fixed on replay. Actual care could change the interventions themselves.

For Perth, record the full response, the actual intervention and its timing, and a separate assessment of time-critical need. Compare the same cases at the same resource volume. Report misses among patients who needed help alongside residual risk among those given a lower response. A single hospital performance target cannot stand in for both.

[Enumeration](nei.py) · [Tests](test_nei.py) · [Formal checks](Intervention.lean)
