# Can the same trial be low risk and high risk?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRISKPAIR.md). Please use public evidence only.

Six of 20 trials matched across seven Cochrane antidepressant reviews received a **high** risk-of-bias rating in one review and **low** in another for at least one shared domain. All six had ratings for all five domains on both sides. Four involved the fluvoxamine review. Removing it leaves two reversals among 16 matches.

This matters for automated evidence selection. Suppose a system rejects any trial with a high rating in these five domains. Among the 13 fully rated matches, **six would pass in one review and fail in the other**. This is a hypothetical filter. We did not find that six treatment recommendations changed.

| Domain | Comparable pairs | Different ratings including unclear | High versus low |
|---|---:|---:|---:|
| Random sequence generation | 20 | 6 | 0 |
| Allocation concealment | 16 | 1 | 0 |
| Blinding | 17 | 3 | 0 |
| Incomplete outcome data | 20 | 6 | 3 |
| Selective reporting | 18 | 10 | 5 |

Thirteen of the 20 matches differed somewhere. Two trials had opposite ratings in two domains, so the eight high-versus-low cells represent six trials.

## What did the reviewers mean by missing?

The [sertraline review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4163971/) describes complete primary outcome data for Nemeroff 1995. The [fluvoxamine review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4171125/) counts 21 of 49 and 9 of 48 missing at endpoint. For Clerc 2001 the [milnacipran review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4164845/) also describes complete primary outcome data. The fluvoxamine review counts 17 of 56 and 15 of 57 missing.

A third assessment gives a clue. The [Oregon Drug Effectiveness Review Project, pp. 183–184](https://www.ohsu.edu/sites/default/files/2019-01/AD2_final_report-and-evidence-tables_update-2_MAR_06.pdf#page=184) records both an intention-to-treat analysis and 30.9% loss to follow-up for Nemeroff. That agrees with 30/97 overall. Its study header lists 95 and its sertraline attrition percentage differs slightly from 9/48, so it does not independently resolve every count.

A dataset can contain a value for everyone even when a third of the participants have no observation at the scheduled visit. An earlier observation carried forward would do that. These tables alone cannot tell us whether that explains either disagreement. A system needs to distinguish who returned, whose outcome was measured, whose value was imputed and who entered the analysis.

## Which reporting standard was applied?

In 22 of the sertraline review's 24 low-risk selective-reporting assessments, the reviewers acknowledge an unavailable protocol and judge that the reports nevertheless covered expected and prespecified outcomes. The milnacipran review uses this rationale in all four favourable assessments. The fluvoxamine review flags missing standard deviations for Nemeroff and Clerc. These are different questions about completeness. A reader cannot independently check prespecification from an expectation alone.

| Trial | Domain with opposite judgements | Low | High |
|---|---|---|---|
| Burke 2002 | Reporting | [Citalopram](https://pmc.ncbi.nlm.nih.gov/articles/PMC4204633/) | [Escitalopram](https://pmc.ncbi.nlm.nih.gov/articles/PMC4164382/) |
| Clerc 2001 | Missing data and reporting | Milnacipran | Fluvoxamine |
| Nemeroff 1995 | Missing data and reporting | Sertraline | Fluvoxamine |
| Rossini 2005 | Reporting | Sertraline | Fluvoxamine |
| Schoemaker 2002 | Reporting | [Mirtazapine](https://pmc.ncbi.nlm.nih.gov/articles/PMC4158430/) | Fluvoxamine |
| [Thase 2000](THASE250.md) | Missing data | Sertraline | Mirtazapine |

## Scope and checks

The [extractor](riskpair.py) reads 235 study tables from the seven pinned XML records in the [reciprocal comparison audit](MIRROROR.md), including [duloxetine](https://pmc.ncbi.nlm.nih.gov/articles/PMC4169791/). It matches identical study labels across reviews after removing parenthesised codes following a year. Each pair was checked for compatible drug comparisons. Different labels can hide further matches. Each printed row includes both source table IDs and the five ratings in the order above. L, U and H mean low, unclear and high. A dash marks an unavailable judgement.

Older favourable Yes and unfavourable No judgements are mapped to low and high respectively. Missing cells are excluded domain by domain. The complete-case filter requires all ten ratings. Review dates, outcome definitions, source access and assessment rules can differ. The observations share review teams and trials. This is a comparison of published judgements in one selected set, with no independent verdict on which reviewer was right or any inference of wrongdoing.
