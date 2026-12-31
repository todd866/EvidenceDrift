# When a better trauma score needs more ambulances going to major centres

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcapacity.md). Please use public evidence only.

In Utrecht, the historical service sent **4,510** patients to a higher-level trauma centre, including **648** with severe injuries. Sending the same number in descending order of the new model's predicted risk would have covered **586 to 641** severe injuries. Even its best compatible ranking falls seven short.

This is a retrospective comparison reconstructed from [the 2026 study, Tables 2 and 3](https://link.springer.com/article/10.1007/s00068-026-03175-8) and [the threshold supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC13090252.1/68_2026_3175_MOESM2_ESM.docx). The paper discusses possible improvements at specified overtriage rates. The fixed-volume comparison is ours. It does not establish superiority of one policy in a new population or estimate deaths prevented.

## What the headline comparison costs

The external validation cohort contained 29,737 people, including 920 with Injury Severity Score ≥16. The paper defines overtriage as the fraction of the **28,817 less severely injured people** routed higher. This differs from the fraction of specialist arrivals who are less severely injured.

| Utrecht comparison | Higher destinations | Severe covered | Severe missed |
|---|---:|---:|---:|
| Recorded service | 4,510 | 648 | 272 |
| Score ranking at that volume | 4,510 | 586–641 | 279–334 |
| Score at 4% predicted risk | 5,209–5,237 | 641 | 279 |
| Score at 35% overtriage | ≈10,870 | ≈784 | ≈136 |
| Score at 50% overtriage | ≈15,249 | ≈840 | ≈80 |

Reducing undertriage from 29.6% to 14.8% sounds like halving the problem. The 35% operating point allows **2.41 times the historical volume**. It adds roughly 6,360 higher destinations for 136 additional severe cases covered in net terms, about 47 extra transports to higher centres per net case. These are destination changes in a fixed cohort, not 6,360 new ambulance journeys. The paper explicitly states the trade-off in rates. The service would have to decide whether it can absorb that workload.

The historical policy spans the earlier app implementation period. Staff could use clinical assessment, the previous tool, patient preferences, travel times and local constraints. This is a comparison with that whole service. A new score combined with staff judgement could behave differently. Holding volume fixed standardises one resource count, without equalising travel time, case complexity, occupancy or access. Treating routing as fixed leaves possible differences in subsequent injury ascertainment unresolved.

## Why we can bound the result without the raw scores

The supplement gives sensitivity 69.7% and false positive rate 15.9% at the 4% cutoff. Even allowing rounding ties in either direction, that forces 641 severe and 4,568–4,596 other cases. At 5% the corresponding counts are 586 and 3,358–3,385. The top 4,510 must contain the 5% group and fit inside the 4% group. This assumes common denominators, one fixed ranking, nested threshold decisions and consistent tie handling. Arbitrary manual overrides, weighted or smoothed curves and different analysis subsets would require new calculations.

At 4% the service actually covered **seven more severe patients with at least 699 fewer higher routes**. Any prefix reaching 648 must contain at least 4,568 less severe cases too. That requires at least 5,216 slots, 706 above the historical volume. These are deterministic differences for this cohort. Statistical uncertainty about performance elsewhere requires paired validation data.

Could the reported c-statistic of 0.850 narrow the result? For each of the 56 possible integer yields we constructed ordered blocks preserving all printed validation sensitivities and specificities, both headline operating points to rounding, and the reported AUC to three decimals. Within a block containing p severe and q other cases, any integer number of correctly ordered pairs from zero to pq can be allocated by placing whole positives first and one at an intermediate position. The certificates address ranking alone. They do not reconstruct the fitted model, its calibration slope or any patient's score.

## The result changes by region and by objective

In Brabant, where the model was developed, the same ranking argument gives 901–1,060 severe cases at 13,246 slots, compared with 873 implied by the historical undertriage count. This direction survives using 13,252 slots. The development data were used for fitting, and the regions have different injury prevalence, geography and routing rates. Region and in-sample evaluation are confounded.

For an alternative comparison, give one additional severe case a value of one and each additional nonsevere referral a cost of p/(1−p) at risk threshold p. Compared with historical Utrecht routing, the model gains 83.7–84.0 severe-case equivalents at 1%, loses 36.4–37.6 at 4%, and gains 21.8–24.9 at 10%. This decision-curve calculation values the injury label. Those cost weights are illustrative and do not measure actual utility to patients. A score can be useful at one trade-off and worse at another.

An aggregate calibration slope of 0.952 also permits local reversals. Subtracting adjacent cumulative counts shows a severe fraction of about 2.85–2.97% in the 1.5–2% score band, versus 1.20–1.26% in the higher 2–3% band. Rounding cannot reverse the observed ordering. Sampling variability could contribute. The comparison is exploratory.

## Source checks

* The threshold table is the second supplemental file, labelled Appendix 2 inside, even though the text points to Appendix 3. The 21 transcribed rows use the sensitivity, specificity and complementary error rates as the primary constraints.
* In 20 rows one or more integer tables also match both predictive values. In Utrecht at 1.5%, 776 severe cases are captured and 144 missed. With 9,553–9,581 false positives the negative predictive value must be about 0.99257–0.99258, rounding to 0.993. The supplement prints 0.992. That discrepancy does not drive the 4% and 5% result.
* Brabant's destination counts sum to 50,974 against 51,001 participants. Also 1,238−365+12,379 = 13,252, six more than reported. The [earlier regional table](ratios.md) gives 207+158 misses and 6,204+6,175 false positives. Utrecht reconciles exactly. The two reports share the underlying implementation study.

## What travelled through the citations?

The [2023 study](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2803028) has a [crude risk-ratio discrepancy](ratios.md). A 29 December 2026 Europe PMC snapshot for PMID 37014639 returned 23 citation records, including three preprints. Of 20 MED records, 14 had linked full texts available for inspection, six lacked a PMC identifier. Preprints were kept separate to avoid counting versions as independent evidence.

The [2024 multicentre paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11086287/) carries the before/after rates and questions the injury-score endpoint. The 2026 paper also reports the original rates. Its introduction describes a 5% fall from 32% to 27%, consistent with an absolute five-point reduction. Neither establishes that the erroneous crude ratio was propagated. Among the 14 linked texts the explicit citation blocks did not reproduce 0.95 as a numeric candidate. Citation ranges, paraphrases, other formats and inaccessible texts limit this screen. No changed guideline has been demonstrated here.

The substantive shift is from observed behaviour in one implementation to projected benefit under a different workload. For Perth the fair comparison would keep the service's available resources explicit and evaluate actual time-critical interventions alongside anatomical severity.

[Lean checks](Capacity.lean) · [Threshold analysis](capacity.py) · Citation ledger · [Source parser](app_follow.py) · [Clinical judgement](discretion.md)
