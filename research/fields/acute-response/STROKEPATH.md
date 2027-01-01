# Did the same head and neck cohort enter the stroke estimate twice?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSTROKEPATH.md). Please use public evidence only.

**We found no double counting of Addison and Alvi in the same forest plot.** [Pakeerathan et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12882525/) use Addison in Figure 2 for cerebrovascular events and Alvi in Figures 3 and 4 for major cardiac events and prescribing. The two reports should be linked for review, but collapsing them into one row would discard distinct outcomes.

## Why the match looks strong and where it breaks

[Addison](https://pmc.ncbi.nlm.nih.gov/articles/PMC5836583/) and [Alvi](https://pmc.ncbi.nlm.nih.gov/articles/PMC9367378/) both describe 1,011 head and neck radiotherapy patients, 288 using statins and 723 without. Both have Massachusetts General Hospital connections. Alvi cites Addison as prior work. Addison gives January 2002 through December 2012 and median follow-up of 3.4 years. Alvi gives 2001–2012 and 6.6 years for the untreated analysis.

Among nonusers, Addison's Table 1 lists 238 women (485 others) and Alvi's Table 1 lists 506 men (217 others). Under complete, stable binary coding, at most 485 + 217 = **702 of 723** can match within the nonuser groups. Different coding or reporting errors would invalidate that bound. The actual overlap is unknown. This is a reason to retain both provenance and uncertainty in a graph of cohorts.

## Which event was pooled?

The review describes stroke or transient ischaemic attack (TIA). The three rows in [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12882525/#Fig2) track stroke counts. In particular, Addison's primary composite has 17 versus 85 events. The review uses 16 versus 73, excluding one and twelve TIAs respectively. [Boulet](https://pmc.ncbi.nlm.nih.gov/articles/PMC6662340/) supplies stroke alone and [Lin](https://pubmed.ncbi.nlm.nih.gov/38142934/) studies ischaemic stroke. The pool does not identify a TIA effect.

Boulet's exposure starts with the first qualifying prescription. Changing the endpoint can change the time available to start treatment. Table 2 reports 4,166 users and 1,552 nonusers for the broader cardiac outcome and 4,186 and 1,532 for stroke. If membership is unchanged and the classifications are correct, at least 20 people changed exposure groups. The review's Table 1 shows the first pair alongside both outcomes.

For stroke, multiplying the second pair by the paper's reported mean follow-up times of 594 and 534 days and dividing by 365 reproduces **6,812 and 2,241 person-years** after rounding. The paper does not explicitly label these means as stroke-specific. Its Results give annualised stroke rates of 1.62% and 2.19%. Using the forest plot times with 110 and 56 strokes gives 1.615% and 2.499%. For a simple count divided by person-time, 56 strokes at a rounded 2.19% require more than 2,551 person-years. The rate calculation or the relevant time totals need clarification.

## Does the association survive?

| Three observational studies unless specified | Estimate | Conventional 95% interval | Knapp–Hartung 95% interval |
|---|---:|---:|---:|
| Review incidence rate ratios | 0.738 | 0.602–0.905 | 0.499–1.093 |
| Replace only the Boulet point with 1.62/2.19 | 0.788 | 0.686–0.905 | 0.615–1.010 |
| Omit Boulet | 0.786 | 0.639–0.967 | 0.205–3.017 |
| Separate synthesis of adjusted hazard ratios | 0.663 | 0.541–0.813 | 0.430–1.022 |

The [checker](strokepath.py) reconstructs Figure 2 with restricted maximum likelihood, Poisson log-rate variances and a normal critical value. The between-study variance is 0.01138 and weights are 12.3%, 28.1% and 59.6%. The point substitution retains the event-count variance. The small-sample sensitivity uses the unmodified Knapp–Hartung interval with k−1 degrees of freedom. With two or three studies its uncertainty is substantial.

The last row uses adjusted stroke hazard ratios of 0.42, 0.68 and 0.70 with standard errors inferred from their reported intervals. For Boulet we used Table 2's upper limit of 0.98, also in the abstract, versus 0.95 in the Results prose. Exposure timing, adjustment sets and populations differ. This is an exploratory check of direction, not an interchangeable estimate of the same quantity.

All three adjusted estimates favour statin exposure. The direction is more robust than the claim that the pooled interval excludes one. Neither the timing discrepancy nor suspected cohort reuse establishes a spurious association.

[Lean 4.37.1](StrokePath.lean) checks the conditional overlap, reclassification and person-time bounds. The code verifies primary table values against archived sources, pins the review image and uses a manual transcription of the forest plot and Lin abstract. See also the [cardiac event audit](HEARTMIX.md) and [Alvi table check](SCOREGAP.md).
