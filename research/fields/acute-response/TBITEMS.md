# What got worse when all three breast cancer scores improved?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTBITEMS.md). Please use public evidence only.

At **19 follow-ups** in [TBCRC049](https://doi.org/10.1038/s43018-026-01120-7), quality of life, symptom burden and interference with daily life all improved from baseline. **All 19 had at least one answer worsen by two or more points.** At eight the decline reached five points or more. These visits came from just four people.

We followed the [spreadsheet formulas and dates](TBDATES.md) back to the [individual answers](https://pmc-oa-opendata.s3.amazonaws.com/PMC13035468.1/43018_2026_1120_MOESM3_ESM.zip). Ten people had complete matched baseline and follow-up forms, giving 53 follow-ups on matching dates within matching cycles. We compared five LASA answers, 22 MDASI-BT symptoms and six interference answers. Higher LASA and lower MDASI-BT count as favourable. This simultaneous improvement test is ours. Figure 6 describes separate best changes.

Of the 19 visits, 12 had a decline on a quality-of-life item, 18 on a symptom and two on interference. Across all 39 visits where LASA alone rose, six had lower physical well-being and five had lower intellectual well-being, with nine lower on either. These are self-ratings. The thresholds describe score changes without establishing clinical importance or causation.

## How much ordering did summing create?

Compare every pair of visits within each person, including baseline. One visit outranks another if it is at least as good on every coordinate and better on at least one.

| Matching rule | Pairs | Ordered on three totals | Ordered on all 33 answers |
|---|---:|---:|---:|
| Cycle and date | 303 | 160 | 4 |
| Cycle alone | 536 | 277 | 8 |

So 156 of the 160 same-date-rule comparisons that look unambiguous on totals involve a trade-off in the answers. Requiring agreement on 33 noisy answers is stringent. These counts measure the effect of aggregation, not the fraction of clinical judgements that are wrong. People with many visits contribute more pairs.

## Could a single set of priorities change the result?

Keep the three domains separate. Choose one weight per question from 1 to R and apply it to everyone, at every visit including baseline. Count a person if all three weighted sums improve strictly together at least once. Search every follow-up, including those that originally failed.

| Maximum weight R | Minimum people out of ten | Same-date follow-ups improving under one weighting attaining that minimum |
|---|---:|---:|
| 1 | 4 | 19 |
| 2 | 3 | 18 |
| 4 | 1 | 6 |

At R = 2, doubling spiritual well-being and interference with work, relationships and walking suffices. Two visits lose joint improvement and one gains it. The same minima hold with the same weights when we lift the date requirement. The minima concern people, not visits.

For each favourable-signed change z the weighted change is at least min(z, R × z). Sum these lower bounds within each domain. If all three lower bounds are positive at a visit, that person qualifies for every admissible weighting. This guarantees 4, 3 and 1 people respectively. A mixed integer search found shared weights attaining those counts. The [checker](tbitems.py) verifies the witnesses and lower bounds with integer arithmetic without relying on solver optimality. The elementary bound also holds for real weights. [Lean 4.37.1](TbItems.lean) checks the integer version and preservation of a qualifying visit under bounded weights, separately from the empirical extraction.

We selected these weights after inspecting the data to test sensitivity. They do not represent elicited preferences. A patient might gladly accept a worse symptom for relief elsewhere. The totals alone cannot tell us whether that was the trade they wanted. This single-arm study cannot attribute these changes to the treatment.
