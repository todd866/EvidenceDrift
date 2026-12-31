# Can there be more remitters than responders?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNESTING.md). Please use public evidence only.

In the [primary care trial](https://pubmed.ncbi.nlm.nih.gov/12702891/) entry required a baseline HAM-D-17 score above 18. The [review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4158430/) identifies HAM-D-17 for both outcomes in this trial. Response requires a reduction of at least half. Remission uses a score of 7 or below. Even 8 is less than half of 19. For the same patient, visit, score and missingness handling, remission therefore entails response. [Lean](Nesting.lean) verifies this implication and the count incompatibility.

| Review window | Outcome | Mirtazapine / 99 | Paroxetine / 98 |
|---|---|---:|---:|
| 6–12 weeks | [Response](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1faf/13500183/c75f5e533cde/nCD006528-CMP-002-02.webp) | 38 | 34 |
| 6–12 weeks | [Remission](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1faf/13500183/17c93720d2fc/nCD006528-CMP-002-05.webp) | 52 | 35 |
| Continuation | [Response](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1faf/13500183/779b6a15a147/nCD006528-CMP-002-03.webp) | 59 | 47 |
| Continuation | [Remission](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1faf/13500183/98eb29ee7867/nCD006528-CMP-002-06.webp) | 35 | 22 |

Only one of the twelve printed acute comparisons has this ordering. The review says proportions were available in figures. The acute window does not establish a common visit. Different visits, different missingness rules, coding or extraction could account for the gap. We have not verified the original acute figures. No attribution to the trial investigators.

[IQWiG pp. 293, 302 and 315](https://www.iqwig.de/download/a05-20c_abschlussbericht_1-1_bupropion_mirtazapin_und_reboxetin_bei_depressionen.pdf#page=293) identifies protocol E-1721 and a sustained threshold of ≤8 across at least two assessments. Its 24-week numerators match the continuation plots, with analysis denominators 93 and 84. Reusing the remission counts on those denominators instead of randomised N shifts the crude OR from 1.89 (1.01–3.54) to 1.70 (0.89–3.23). These are distinct analytic choices. Neither recovers the acute figures.

## How sensitive is the result?

[Calculation](nesting.py) holds other counts fixed. Conditional on a common visit and rules, at least 14 + 1 aggregate event-count units must change. The minimum absolute changes force response and remission counts to meet anywhere from 38 to 52 in one arm and 34 to 35 in the other. The 30 combinations are boundary tests, not a distribution over likely corrections.

* Paroxetine subgroup remission OR 1.58 (1.16–2.15) becomes 1.44 (0.99996–2.07) omitting the row. Across minimum changes p ranges from .0027 to .0621.
* Across all SSRIs, separating the [parallel trials](STRATA.md) alone shifts acute remission p from .075 to .089. Their remission events also sum exactly to the combined row (43+46 and 54+45).
* With those trials separated and all 30 boundary tests, acute response p ranges from .029 to .068. Remission p ranges from .087 to .209. The uncertainties interact. No single corrected estimate follows.

## Decision trace

[South Africa's July 2023 review, pp. 2–5](https://www.health.gov.za/wp-content/uploads/2024/04/Review-Mirtazapine-MDD_N_December-2022-updated-N_July-2023.pdf#page=2) drew on the Cochrane review for tolerability in cardiac and oncology populations and considered separate evidence for third-line treatment. The committee recommended against inclusion for the specified groups given limited direct evidence of superiority. This is documented uptake of the review. No evidence that these particular counts drove that recommendation.

Working note. Independent source check pending.
