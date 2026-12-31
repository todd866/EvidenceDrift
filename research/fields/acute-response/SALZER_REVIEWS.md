# How much of the guideline evidence depends on the interval calculation?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSALZER_REVIEWS.md). Please use public evidence only.

The [Dutch alcohol-use guideline](https://richtlijnendatabase.nl/richtlijn/stoornissen_in_het_gebruik_van_alcohol_2023/interventies_gericht_op_maatschappelijk_en_persoonlijk_herstel.html) quotes two positive findings from [White et al., Figures 3 and 4](https://openaccess.city.ac.uk/id/eprint/25256/1/White2020_Article_TheEffectivenessOfOne-to-onePe.pdf#page=14). Both depend on how uncertainty is calculated with three or four comparisons.

[Reanalysis](salzer_reviews.py) holds the published inputs fixed, including the [previously flagged rows](PEER_SYNTHESIS.md). We calculate Hedges g with inverse variance weights and DerSimonian–Laird (DL) heterogeneity. The second row keeps every estimate and weight, scaling the pooled variance by residual weighted Q divided by k−1 and using Student t with k−1 degrees of freedom (Hartung–Knapp). The third also changes the heterogeneity estimator. The fourth omits one trial under the original method.

| Analysis | Self-rated recovery, g (95% CI) | Empowerment, g (95% CI) |
|---|---|---|
| DL, normal |0.215 (0.008, 0.423)|0.227 (0.036, 0.419)|
| DL, Hartung–Knapp |0.215 (−0.228, 0.659)|0.227 (−0.076, 0.530)|
| REML, Hartung–Knapp |0.216 (−0.227, 0.659)|0.238 (−0.063, 0.539)|
| DL, normal, omit Salzer |0.175 (−0.095, 0.446)|0.192 (−0.037, 0.420)|

The point estimates still favour peer support. With so few trials both variance estimation and the choice of reference distribution matter. These sensitivity analyses establish fragility of a threshold claim. The [guideline](PEER_TRANSFER.md) considers additional material. Its counterfactual recommendation is unknown.

## Two readings of one trial

[Salzer Table 2](https://www.academia.edu/142945559/Effectiveness_of_peer_delivered_Center_for_Independent_Living_supports_for_individuals_with_psychiatric_disabilities_A_randomized_controlled_trial) labels its least-squares mean dispersions SD. [Earlier checks](SMIT_DOMAINS.md) suggest checking whether they are SEs. White uses 12 months, Smit's selected post-test data use six months. White uses both randomized n = 50, although Salzer describes one exclusion after allocation.

At twelve months White uses SD 10.68 in both recovery arms. Multiplying the two printed dispersions by √50 gives 10.68 and 10.47. [Lean](SalzerReviews.lean) excludes rounding as an explanation for the second discrepancy under that conversion. Both empowerment dispersions give 0.28 after scaling. A common SD or further information from investigators could explain the pattern. The actual extraction procedure is unknown.

Using separate arm conversions barely moves White's pooled results (0.216 and 0.226). Taking the SD labels literally instead yields trial g of 2.62 and 2.73 and raises between-study Q from 3.11 and 3.48 to 73.81 and 76.45. This illustrates why the distinction matters. Neither conversion establishes raw sample SDs from model output.

## A direct contradiction in a separate review

[Smit, results p. 6](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/92E0C2FA17EC13A33193B05CFB8D4179/S0033291722002422a.pdf/effectiveness_of_peer_support_for_individuals_with_mental_illness_systematic_review_and_metaanalysis.pdf#page=6) describes functional recovery as remaining significant after Salzer was removed. [Table 3](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/92E0C2FA17EC13A33193B05CFB8D4179/S0033291722002422a.pdf/effectiveness_of_peer_support_for_individuals_with_mental_illness_systematic_review_and_metaanalysis.pdf#page=7) reports p = .09. Both the full interval (−0.02, 0.18) and exclusion interval (−0.01, 0.13) include zero. The Python reconstruction reproduces both. This discrepancy is independent of the [serious mental illness subgroup error](SMIT_APPENDIX.md), the unresolved dispersion question and the guideline's use of White.
