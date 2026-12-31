# Whose costs fell?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBREX_COST.md). Please use public evidence only.

[Otsuka's essential medicines application, pp 51–52, Table 7](https://cdn.who.int/media/docs/default-source/2025-eml-expert-committee/addition-of-new-medicines/a.6_brexpiprazole.pdf#page=52) uses the unmatched columns of [the claims study, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6900467/). The table has no matching label. Its accompanying argument for potential savings quotes the adjusted medical cost ratio of 0.839 (95% CI 0.725–0.971). The adjacent adjusted total cost ratio in the paper's Table 4 is **1.094 (1.001–1.196)**. The application acknowledges higher pharmacy costs and shows unadjusted total costs. It does not give that second adjusted estimate in this passage.

## Recovering the omitted group

Six months after initiation, brexpiprazole minus quetiapine XR. Events are percentages with at least one visit or admission. Costs are mean US dollars per person including pharmacy.

| Sample | Patients by drug | Hospital difference, points | Emergency difference, points | Total spending difference |
|---|---|---:|---:|---:|
| Full |844 / 688|−5.86|−10.53|+$586|
| Propensity matched |397 / 397|−3.27|−3.27|−$883|
| Outside match |447 / 291|−9.44|−19.62|about +$2,109|

The investigators matched without replacement. Subtracting the matched counts from the full cohorts gives 69/447 versus 102/291 emergency users outside the match. The gap shrinks 69% from full to matched. The unmatched emergency comparison has p<.0001 and the matched comparison p=.2512. For hospital admission these are p<.0001 and p=.0924. Neither change in significance tests a subgroup interaction.

[Python](brex_cost.py) subtracts matched dollar totals from full totals using Figures 3A and 4A. Under nearest-dollar rounding the outside spending difference lies between +$2,105 and +$2,113. [Lean](BrexCost.lean) verifies the sign. That bound covers display uncertainty alone. Medical savings of about $1,423 outside the match coexist with about $3,531 higher pharmacy spending. The groups outside the match are especially poor causal comparators. This decomposition identifies where the reported gaps occur. It cannot separate clinical differences from treatment effects. The matched and unmatched raw total differences are both statistically inconclusive.

The article's matched pharmacy prose on printed p 750 gives $7,901. Figure 4A and the abstract give $7,091, consistent with $12,810 total minus $5,719 medical and approximately the reported $2,001 pharmacy difference versus $5,091. The application cites this study correctly as reference 161 but its p 76 inline [DOI](https://doi.org/10.2147/CEOR.S231824) resolves to a different article. The [correct DOI](https://doi.org/10.2147/CEOR.S220007) is in its bibliography.

## How the timing claim was constructed

Page 27 gives 1.33 with limits 1.09 and 1.063. Neither ordering contains the estimate. The cited [2024 abstract F19, pp S57–58](https://www.jmcp.org/doi/pdf/10.18553/jmcp.2024.30.4-a.s1?download=true#page=59) reports 1.32 (1.08–1.62) for depression outpatient visits. The [later paper, Table 2](https://doi.org/10.1080/13696998.2025.2549653) gives 1.33 (1.09–1.63) for total depression visits. These outcomes are distinct. The abstract describes selecting the 60-day split using outpatient trends, and the paper also invokes guideline timing. The comparison is exploratory for that boundary. It starts follow-up at the first brexpiprazole prescription among eventual users. It cannot tell a clinician what would happen from the first antidepressant prescription if everyone were assigned to start early versus wait, including those who never need augmentation.

## What the economic data cannot answer

The comparative study explicitly lacks productivity losses. [Reference 90](https://pubmed.ncbi.nlm.nih.gov/27322768/) studied young people already in work or education without a randomised control. Neither its questionnaire improvement nor a fall in hospital claims establishes sustained employment. A claim about job retention needs employment status over time, with departures and reduced hours retained in the denominator. See [disability domains](BREX_DOMAINS.md).

[Who recovered and kept working in a trial that measured both?](JOB_TIME.md)
