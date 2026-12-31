# Does the evidence support improved functioning in serious mental illness?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSMIT.md). Please use public evidence only.

[Smit et al.](https://doi.org/10.1017/S0033291722002422) report a significant benefit across clinical, personal and functional recovery in the serious mental illness (SMI) subgroup. Their [Table 1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/92E0C2FA17EC13A33193B05CFB8D4179/S0033291722002422a.pdf/effectiveness_of_peer_support_for_individuals_with_mental_illness_systematic_review_and_metaanalysis.pdf#page=4) and [Table 3](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/92E0C2FA17EC13A33193B05CFB8D4179/S0033291722002422a.pdf/effectiveness_of_peer_support_for_individuals_with_mental_illness_systematic_review_and_metaanalysis.pdf#page=7) print the same SMI row, down to 14 comparisons, g = 0.18 (0.10–0.26), I² = 0% (0–55), p < .001 and prediction interval 0.10–0.26. The clinical data reproduce it. No choice of 14 of the released SMI functional rows can produce that point estimate under conventional inverse-variance random effects.

## Source checks

[Python](smit.py) reads the [pinned MetaPsy release](https://github.com/metapsy-project/data-peer-support-interventions/blob/46236f9ea35edf5415d0f5c8fb4bde014a1ab921/data.csv) through peer_clock.py. It verifies every printed estimate and interval in [supplement Figure K2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10476060.1/S0033291722002422sup001.docx) against the 25 functional rows at two decimals. The release postdates the paper. We have not recovered the original analysis session. We use restricted maximum likelihood with Hartung–Knapp t intervals as a reconstruction, retaining the published row structure including separate Rogers strata. Row counts need not equal independent trials.

| Post-test comparison | Rows | Reconstructed g (95% CI) | I² |
|---|---:|---:|---:|
| Clinical, all |22|0.19 (0.11, 0.27)|10%|
| Personal, all |19|0.15 (0.04, 0.27)|43%|
| Functional, all |25|0.08 (−0.02, 0.18)|36%|
| Functional, depression |6|0.02 (−0.34, 0.37)|47%|
| Clinical, SMI |14|0.18 (0.10, 0.26)|0%|
| Personal, SMI |17|0.15 (0.02, 0.28)|48%|
| Functional, all SMI-labelled rows |18|0.085 (−0.033, 0.202)|38%|
| Functional, matching the cited study labels |13|0.042 (−0.062, 0.146)|11%|

The first six rows reproduce the corresponding published estimates. The last two are reconstructions with different inclusion rules. The functional and clinical paragraphs list the same references. Russinova contributes clinical and personal rows but no functional row in K2. The paper also describes the functional effect after excluding Salzer as significant, while Table 3 gives p = .09. We reproduce 0.061 (−0.012, 0.135) without Salzer.

## Can different study selection or heterogeneity estimation explain it?

Across 3,060 subsets of 14 from 18, the largest g was 0.152 with REML, 0.153 with DerSimonian–Laird and 0.153 with Paule–Mandel. A stronger check avoids choosing an estimator.

Write t for any nonnegative between-study variance and vᵢ for the square of each released SE. To reach 0.175, the weighted sum of (gᵢ − 0.175)/(vᵢ + t) over selected rows must be nonnegative. Multiply by the product of all 18 positive denominators. Each selected row contributes a degree-17 polynomial. At every degree, even the sum of the largest 14 coefficients is strictly negative. This upper bound permits a different subset at each degree, so it also covers every fixed subset.

Python checks those 18 inequalities using exact decimal fractions. [Lean](Smit.lean) verifies the general selection bound after common-denominator scaling. For a cutoff c, the sum of 14 selected coefficients is at most 14c plus the sum of all positive excesses over c. Lean does not validate the source transcription or execute the polynomial calculation. The exclusion applies to these released values, labels and weights. Revised inputs, other effect definitions, covariances or a different population require separate evidence.

## What changes?

The evidence supports the overall clinical and personal estimates under this reconstruction. The SMI claim extending the result to functioning is unsupported by the available data. A repeated row is a plausible explanation. The source of the discrepancy remains unknown. The findings do not establish absence of benefit, misconduct or a changed recommendation.

The [earlier timing issue](PEER_TRANSFER.md) concerns time-filtered reuse. No date filter was applied here. Substituting interview counts for Johnson's precision only leaves clinical and personal pooled effects at 0.190 and 0.155. [Salzer Table 2](https://www.academia.edu/142945559/Effectiveness_of_peer_delivered_Center_for_Independent_Living_supports_for_individuals_with_psychiatric_disabilities_A_randomized_controlled_trial) explicitly labels the dispersions SD. Treating them hypothetically as ordinary SEs instead gives functional 0.063 (−0.008, 0.134) and personal 0.135 (0.060, 0.211). Neither explains Table 3.

SHA-256 for the PDF is 545e3319fc796e97eff53c542cffb76816088232d95eb7c7dc7177806068b852 and for the supplement 1648b8869f2bbba343ba544a4bef8290928766c3dc0945becb26bf808e917bc1.

[Appendix I and downstream uses of the subgroup claim](SMIT_APPENDIX.md)

[What functional recovery measured and a trial-level dispersion check](SMIT_DOMAINS.md)
