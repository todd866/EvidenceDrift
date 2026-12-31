# What supports the recommendation to offer peer support during transitions?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPEER_PANEL.md). Please use public evidence only.

[RNAO recommendation 5.2](https://rnao.ca/media/6184/download?inline=#page=76) is conditional and grades certainty very low. Its benefits paragraph cites three studies. Separating the comparisons changes the reading of both benefits.

| Reference | What can be compared |
|---|---|
| [95, CORE](https://pmc.ncbi.nlm.nih.gov/articles/PMC6083437/) | Randomised workbook with versus without facilitated support. Satisfaction favoured the programme at four months. The eighteen-month interval includes no difference. [Service returns](PEER_WARD.md) are a separate outcome. |
| [101, Welcome Basket feasibility study](https://pubmed.ncbi.nlm.nih.gov/27786523/) | 31 referred, 23 completed. Quality of life improved before versus after. The unit comparison concerned rehospitalisation. It does not establish how life satisfaction would have changed after discharge without the programme. |
| [102, Hospital to Home](https://doi.org/10.1186/s12888-017-1469-x) | 64 engaged, 38 consented to evaluation, 26 completed the satisfaction questionnaire at programme end. The guideline describes two studies as showing improved satisfaction. This one measured perceived helpfulness at the end, with no baseline satisfaction score or concurrent comparison reported. |

If all 26 answered the lived-experience recovery item on an integer 1–5 scale, the 4.4 mean requires at least 18 ratings of four or five. Both 18 and 26 are possible. With 38 unobserved, even a majority among all 64 is unresolved. This conditional calculation concerns one item, not overall satisfaction. [Lean](PeerPanel.lean) checks it.

## A trial absent from the cited set

The [2021 phase 2 trial](https://pubmed.ncbi.nlm.nih.gov/33895598/) of Welcome Basket randomised 110 participants with schizophrenia spectrum illnesses to full, brief or usual care. It reported no demonstrated superiority over usual care on any primary or secondary measure. Its narrower population and incomplete follow-up matter. Non-superiority does not establish equivalence.

Published online 22 April 2021, it precedes both June and August endpoints given in the guideline's systematic retrieval section. Its title matches the [search strategy](https://rnao.ca/media/6705/download#page=4) hospital/transition proximity and peer support terms (lines 38 and 56 combined via 44, 62 and 63). Quality of life is a priority outcome. The pilot was cited, the trial was absent from the three-study discussion and I found no second entry for this programme in the references. A lexical match cannot establish historical indexing, access, retrieval, eligibility under the navigator criterion or the reason for absence. The screening record is needed.

The [registry results](https://clinicaltrials.gov/study/NCT02946255?tab=results) first appeared in March 2024, after the guideline. They now let us check precisely the two domains highlighted in the pilot. Full programme minus usual care, in registry units:

| Follow-up | Full / usual observed | Living situation | Social relationships |
|---|---:|---:|---:|
| Four weeks |33/41 and 33/46|−0.07|0.00|
| Six months |31/41 and 27/46|+0.44|+0.25|

These are descriptive differences, not baseline-adjusted treatment effects or a test of time interaction. Six-month observation rates differed by 17 percentage points. The pilot signal lacks confirmation in the randomised paper. That weakens the quality-of-life rationale without deciding whether to offer the service.

## What would a machine ingest?

[Registry JSON](https://clinicaltrials.gov/api/v2/studies/NCT02946255) describes subscale maxima of 16, 24, 8 and 24. [Python](peer_panel.py) checks all 24 mean/standard-error pairs across arms and visits. Under complete raw integer sums at the reported denominators, 14 means fail even with rounding, and two more standard errors fall below the minimum implied by adjacent attainable scores. Under item averages only the four-week full-arm work mean fails the necessary checks (1.78 over 33 people answering two items). Adjusted means, missing items or different denominators could explain this. Keep the units unresolved until scoring and modelling are verified. These checks do not establish invalid observations.

[Two six-month hospitalisation counts in the same trial registry](BASKET_RETURN.md)
