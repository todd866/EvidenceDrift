# What actually changes in the nine threshold comparisons?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Ftelecare%2FSOURCES.md). Please use public evidence only.

[Previous reconstruction](PERSPECTIVES.md) left one favourable crossing stable under currency checks and four unfavourable crossings. This follow-up examines those five against primary reports. A threshold crossing in [review Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7510122/#Tab2) describes a change of point estimate. It does not establish that anyone adopted or rejected care.

## Estimate 85 depends on the sign of the healthcare cost

[The post-stroke trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC4696099/#Tab4) compared augmented CBT with computerized cognitive training. The same Table 4 gives two different healthcare cost contrasts. The table uses the same negative societal cost in both analyses.

| Outcome | Healthcare cost difference | More costly draws (NE + NW) | Societal cost difference | More costly draws |
|---|---:|---:|---:|---:|
| HADS symptoms | −€1,281.40 | 3% + 5% | −€1,912.60 | 5% + 8% |
| Quality-adjusted life-years | +€1,281.40 | 52% + 36% | −€1,912.60 | 5% + 9% |

A different clinical endpoint can change which side of the effectiveness axis a point occupies. It cannot by itself change the sign of a fixed cost contrast. The authors describe regression correction for baseline utility and 5,000 bootstrap replications. Under the printed quadrant definitions, even allowing half a percentage point rounding per cell, the two healthcare distributions differ by at least 3,900 positive-cost classifications out of 5,000 under any pairing. [Lean proof](Quadrants.lean). This does not assume the authors paired the draws. Different analysis populations, cost models, contrast ordering or reporting could matter. The report does not resolve the discrepancy.

Table 2 gives €3,771.30 versus €5,055.30 in healthcare subtotals, a difference of −€1,284. Adding separately listed intervention costs to both yields −€746.30. Neither arithmetic check reproduces the positive sign. Neither identifies the intended bootstrap estimate. The healthcare cost difference interval includes zero.

Review row 85 carries forward +€1,281 and −€1,913. At €40,000/QALY and the displayed 0.01 gain, net benefit is −€881.40 under the positive healthcare cost, +€1,681.40 under the negative one, and +€2,312.60 under societal costs. The crossing disappears under the negative sign throughout the rounding interval. Do not silently change the sign. The fifth favourable switch now needs reconciliation too.

## The four unfavourable switches

- **16, physical activity.** [TREAD Tables 35a–b and 41](https://njl-admin.nihr.ac.uk/document/download/2002239#page=54) give £1,517 additional absence costs from 178 respondents and £296 NHS cost difference from 152 complete cost and QALY cases. These add to the review's £1,813. At £30,000 and 0.014 QALYs the implied net benefits are +£124 and −£1,393. Different sample sizes preclude interpreting the sum as a directly observed common complete-case contrast. A common target population would require missingness assumptions. The primary analysis gives 57% probability of cost-effectiveness at £30,000.
- **36, family meetings.** [Tables 3–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3849827/#T3) give €4,149 adjusted incremental cost for the patient and caregiver together. Removing €4,017 informal care and €57 absence leaves €75. At €30,000 and 0.04 combined QALYs, net benefit is +€1,125 before either addition, +€1,068 after absence alone and −€2,949 after both. Unpaid care drives the point estimate. Its cost interval spans −€8,541 to +€16,715. The displayed ratio of €157,534 does not equal 4149/0.04. Either ratio exceeds €30,000. The paper also reports a different effect for the caregiver alone.
- **38, add-on mirtazapine.** [MIR economic chapter](https://www.ncbi.nlm.nih.gov/books/NBK533909/) directly reports 52-week net benefit at £20,000 of +£118 (95% interval −419 to 655) and −£370 (−1199 to 459). The review's societal inputs yield −£276. The direction is supported even though the figures do not reproduce the exact magnitude.
- **39, online problem-solving.** [Primary abstract](https://pubmed.ncbi.nlm.nih.gov/27155071/) confirms €1,579 additional societal costs (interval −1,395 to 4,382) and a narrower mental healthcare provider sensitivity analysis. The abstract does not verify the review's −€38 provider cost and common 0.01 gain. Keep this crossing provisional.

The [source checks](sign.py) use pinned XML for [stroke](https://pmc-oa-opendata.s3.amazonaws.com/PMC4696099.1/PMC4696099.1.xml), [family meetings](https://pmc-oa-opendata.s3.amazonaws.com/PMC3849827.1/PMC3849827.1.xml) and [review](https://pmc-oa-opendata.s3.amazonaws.com/PMC7510122.1/PMC7510122.1.xml), named by numeric PMC accession for the primary studies and review.xml for the review. MIR and TREAD inputs are manual. Stroke PDF also checked, SHA256 fb08f7ca6cdecdce85777bb906fda98bac9a8a31227169d6d91abeae87e1d017.

[Where the cost figure and contradictory eligibility rules appear downstream](WINDOW.md)
