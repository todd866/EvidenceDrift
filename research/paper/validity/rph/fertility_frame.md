# A stable estimate of what?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Ffertility_frame.md). Please use public evidence only.

The [2025 review](https://doi.org/10.1186/s40834-025-00411-1) starts with a 12-month definition of infertility. We can reproduce its prevalence of **16.98% (11.62–22.33%)** and I² of 99.4%. Omitting any single study gives 15.85–18.30%. The authors flag differences in definitions and populations and caution readers about heterogeneity. The question is whether the pooled event has a common meaning.

## Follow each number to its denominator

[Table 1 and Figures 2 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC12625511/) contain three sample-size summaries. The text says 22,303. The 16 rows sum to 31,525. The ten prevalence rows alone sum to 29,771. These sums describe printed cells, not distinct people. Omitting risk-factor-only rows does not reconcile the discrepancy.

* **Douala, 5.6%.** [Ngalle](https://www.sciencepg.com/article/10.11648/j.ijcu.20200402.22) describes 137 male infertility records. The rate concerns urology consultations. Using 137 as the denominator reproduces the forest interval 1.75–9.45% under a normal approximation. No integer numerator over 137 rounds to 5.6% at one decimal. Figure 5 groups this male study with mixed populations.
* **Douala, 19.2%.** Reference 15 is a [tubal infertility case-control study](https://pubmed.ncbi.nlm.nih.gov/32161654/). A [different Egbe paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8351857/) gives exactly the review's 5,092 and reports 979 infertility cases, combining 4,732 files and 360 prospective participants.
* **Malawi, 13%.** Reference 21 follows [1,030 women, about 20% reporting a two-year history](https://doi.org/10.1371/journal.pgph.0001646). A [different Bornstein study](https://pubmed.ncbi.nlm.nih.gov/36942485/) reports 13% among 484 men. Figure 5 places this row under male, but Table 1 labels it mixed. The alternative matches are evidence for likely source mix-ups. The authors' extraction files would settle provenance.
* **Ghana, 13%.** [Polis](https://doi.org/10.1111/sifp.12136) measured women's expectations of difficulty becoming pregnant. This number reflects respondents selecting the strongest likelihood category. It does not require a year trying to conceive.

## Sensitivity to the question being asked

Classifying by recruitment setting using the source ledger, including the two likely alternative sources, gives six clinic rows with 59.74% of the total weight. Re-pooling them gives 17.62%. The four community rows give 16.04%, still mixing definitions. Excluding both disputed citations gives 17.19%. These are diagnostics. None is a replacement regional estimate.

The female rows in Figure 5 yield 22.01% (I² 98.7%), matching the figure. The Results prose says 21.36% (98.4%). Omitting the male urology study from the mixed group moves its estimate from 13.72% to 15.67%. Recruitment setting and outcome definitions also vary between groups, precluding a simple sex comparison.

[Reconstruction](fertility_frame.py) uses the displayed percentages p, variance p(100−p)/n and DerSimonian–Laird random effects on the percentage scale. This recovers the figures without assuming the survey designs warrant binomial variances. All scenarios. Figure groupings and source classifications were read manually.

## What additional data would narrow the answer?

[Dakar](https://www.wecmelive.com/open-access/epidemiological-and-etiological-profile-of-infertility-in-couples-at-principal-hospital-of-dakar-in-senegal.pdf) reports 267 of 4,810 patients consulting for infertility. Even granting one encounter per person and perfect classification, observed odds equal population odds times the ratio of attendance probabilities among cases versus others. Restricting that ratio to 1/2–2 gives a compatible underlying proportion of 2.85–10.52%. Allowing 1/5–5 gives 1.16–22.71%. These are illustrative restrictions with no sampling uncertainty. Actual reasons for consultation can also misclassify disease.

[Lean](ClinicSelection.lean) proves that without a population size or constraints on selection, any interior rational population proportion admits a finite population containing the observed counts. It does not say every completion is equally plausible. [Exact arithmetic](selection_bounds.py) quantifies the contribution of explicit attendance assumptions. A catchment survey sampling attendees and nonattendees with the same exposure window, eligibility and outcome questions could estimate that ratio. More precise estimates of the clinic fraction alone leave it unknown.

[Two questions, different people](paired.md) uses paired survey answers to measure the loss from substituting perception for history.
