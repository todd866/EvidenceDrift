# Which 22 events became 112?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Flr_trace.md). Please use public evidence only.

A [systematic review, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9545392/) reports medication likelihood ratios for two outcomes after head injury. The [source study, Table 2, printed page 755](https://escholarship.org/content/qt5pd4h6pq/qt5pd4h6pq_noSplash_d23762877defa688fe32db041edddc89.pdf#page=6) reports **112 intracranial haemorrhages** and **22 in-hospital neurosurgical interventions or trauma deaths** among 1,147 people who received CT. Both numbers are outcome counts. The composite counts patients with either event.

| Exposure | Patients | Bleeds | Composite | Review composite LR+ | Reconstructed composite LR+ (95% interval) |
|---|---:|---:|---:|---:|---:|
| Any anticoagulant or antiplatelet | 434 | 47 | 6 | 0.72 | 0.72 (0.36–1.42) |
| Direct oral anticoagulant alone | 41 | 3 | 0 | 0 | 0, log interval undefined |
| Aspirin alone | 204 | 25 | 1 | 0.05 | 0.25 (0.04–1.72) |
| Other antiplatelet alone | 49 | 4 | 2 | 0.39 | 2.18 (0.56–8.40) |
| Warfarin alone | 88 | 8 | 2 | 0.21 | 1.19 (0.31–4.53) |

The first row also includes 52 patients on combinations. For each drug indicator, compare its prevalence in outcome cases with its prevalence among everyone else without that outcome. This compares observed records, without a causal interpretation. If n patients are exposed, a exposed patients have the event, and e patients have the event overall, LR+ = (a/e) / ((n−a)/(1147−e)).

## How we located the discrepancy

[Lean](EndpointLink.lean) checks exact integer inequalities allowing half a final decimal place either way. Given those source counts, the aggregate LR+ of 0.72 requires e = 22. The three nonzero single-drug composite LR+ entries together require e = 112 or 113. There is no shared event total. With 22 events, two estimates cross one and the aspirin and warfarin positive likelihood ratio intervals now include one.

[Python](lr_trace.py) independently reconstructs both LR signs and approximate log intervals. Keeping the composite exposed counts and substituting the bleeding total of 112 reproduces **all eight** single-drug composite point estimates. Of 14 printed interval limits, 13 also match. The warfarin lower LR+ limit calculates to 0.0536 versus 0.06 printed. The zero-event row alone cannot discriminate the candidate totals. As controls, all five bleeding rows and the aggregate composite row match their own outcomes, including the published limits at displayed precision. Source counts were transcribed manually. The review and guideline are checked against archived XML. The numerical pattern cannot identify the original calculation process.

## Did the discrepancy reach triage policy?

The [2021 US field triage guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC9323557/) cites this review as reference 36 and the original study separately as 85. It places anticoagulants and antiplatelet agents within EMS judgement. Its range of 0.73–1.8 is consistent with the bleeding rows (0.73–1.78), although the exact selection rule is unclear. The panel also discusses the original bleeding comparison. The disputed drug-specific composite results do not appear verbatim in that rationale. The evidence connects the publications. It does not establish that correcting the table would change the recommendation.

All nonzero reconstructed composite LR+ intervals include one, consistent with substantial uncertainty. This audit concerns the quantitative basis for a claim about predictive utility. It supplies no treatment or destination recommendation.

## What can a reader recover without the primary table?

We audited the auditor by progressively withholding information. Gemini flagged this cluster in the broad screen and suggested the bleeding denominator as a possible explanation. Its claim of incompatibility depends on what evidence one admits.

| Information retained | Composite | Intracranial haemorrhage |
|---|---:|---:|
| N = 1,147 and five pairs of rounded LR points | 720 event totals | 913 event totals |
| Aggregate points and their two intervals alone, assuming log-Wald | 1 total (22) | 9 totals |
| Every row's points and intervals, same assumption | No common total | 1 total (112) |

[The inverse search](inverse_lr.py) treats each row as an unadjusted binary indicator in the same cohort, with unknown exposure counts. It intersects event totals across rows. The first line counts row-wise possibilities before imposing subgroup constraints. For each possible number of cases and exposed cases, both LR rounding bands bound the integer number of exposed noncases. Both half-unit ties are allowed. The printed zero is treated as 0.00. The interval check uses floating point with z = 1.96 and tolerance 0.005000001 on each displayed endpoint. Where the LR is zero it expects no interval. The interval method is a reconstruction assumption. Alternative methods can produce different sets.

[Lean](LatentCounts.lean) exhibits a counterexample to a points-only accusation. With 108 cases, an aggregate of 29 exposed cases and 387 exposed noncases fits all ten displayed composite points together with disjoint single-drug subgroups. That hypothetical cohort disagrees with the primary study. It shows exactly why the extra evidence matters.

Once the source supplies **only the event total of 22** in addition to N, no choice of exposed counts can reproduce the reported pair for aspirin, other antiplatelets or warfarin. Lean proves the three impossibilities independently, without confidence intervals or drug group sizes. It also checks that the corrected pairs admit the actual counts. For the direct oral anticoagulant, the two points alone still allow 39 through 48 exposed noncases at zero exposed cases. The original 41 fit. Distinguish an incorrect choice of denominator from a visibly incorrect rounded number.

The discovery screen and this reconstruction reuse the same example. This is an audit of an explanation, with no out-of-sample detection claim.
