# Whose functioning counts when work is part of the score?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FWORK_ROLE.md). Please use public evidence only.

Five levomilnacipran ER depression trials contribute to both a [symptom report](https://pmc.ncbi.nlm.nih.gov/articles/PMC4411644/) and a [post hoc functional analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC4047314/). Table 1 of the latter explicitly identifies **403 unemployed participants without a baseline Work/School score**. The total Sheehan Disability Scale (SDS) required all three domains. The resulting functional analysis omits 15.5% of the modified intention-to-treat population, including 258/1,566 on drug and 145/1,032 on placebo. Other unemployed people could have valid scores. The footnote documents the restriction.

| End of acute treatment, last observation carried forward | Drug | Placebo |
|---|---:|---:|
| Symptom remission, MADRS ≤10, full population | 27.7% | 21.5% |
| Functional remission, SDS total ≤6 and each domain ≤2, eligible subset | 26.7% | 20.0% |
| Both, eligible subset | 21.7% | 15.1% |

The last two rows share denominators. Reading the rates as raw percentages rounded to one decimal, 65/349 drug functional remitters and 43/177 placebo functional remitters missed symptom remission. The converse cannot be estimated by subtracting row three from row one. A symptom remitter outside the subset lacks a joint classification.

## Can this omission reverse the comparison?

Suppose we could extend the function measurement to everyone while preserving every observed classification. This is a hypothetical measurement extension. Having no applicable work role is a different problem from losing a completed questionnaire. There is no uniquely correct score for that situation.

The [enumeration](work_role.py) matches the five trial authors, arm sizes and endpoints across the reports. It pins the PMC XML files and manually transcribed overall rows of Tables 1–3. It assumes common analysis populations apart from the documented exclusion, unadjusted proportions with the printed denominators and the same symptomatic status in both analyses. The reports use regression for inference. No individual records were linked.

* Drug has 433 or 434 symptom remitters and 284 observed joint remitters. At most 150 more could qualify for both.
* Placebo has 222 symptom remitters and 134 observed joint remitters. At most 88 more could qualify for both.
* Across those completions, the full-population joint remission difference ranges from −3.38 to +14.73 percentage points. These are logical bounds under the selected margins, without sampling uncertainty.
* [Lean](Real.lean) verifies that erasing the observed advantage requires the excluded placebo group's joint remission rate to exceed the excluded drug group's by at least **36.85 percentage points**. The sharp case is 54/145 versus 1/258. These are hypothetical counts. Applying the same procedure to combined response (≥50% symptom reduction, SDS total ≤12 and each domain ≤4) gives a minimum gap of 53.02 points by enumeration.

This makes reversal demanding while leaving the treatment effect for people without a work score unresolved. The next measurement should retain the social and family domains for everyone and distinguish lack of opportunity, inability to perform a role and freely choosing a different role. Changing the definition for everyone would require a new analysis and could invalidate these bounds.

[Companion analysis](ROLE_SHIFT.md) checks which published improvements require a change outside work when only available domains are averaged.

[Registry and label comparison](ROLE_LABEL.md) traces the disability claim into prescribing information.
