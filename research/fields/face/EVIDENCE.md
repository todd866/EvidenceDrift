# A face records several histories

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fface%2FEVIDENCE.md). Please use public evidence only.

## Trauma and the protective buttressing argument

The [2015 review](https://doi.org/10.1111/brv.12112) asks whether parts of the face that are often injured in fights became more robust. It connects a real pattern of modern trauma to a possible evolutionary function. Its tables cannot provide the risk of fracture given a comparable blow, the developmental history of a particular jaw, or a measure of lifetime reproductive advantage.

* [Table 1, p. 332](https://carrier.biology.utah.edu/Dave%27s%20PDF/Protective%20buttressing%20of%20the%20face.pdf#page=3) gives mandible shares of 40.8%, 41.3% and 4.8% in three settings. The five Stockholm entries sum to 99.0%. Five values rounded to tenths can lose at most 0.25 points from an exhaustive partition. The [cited abstract](https://pubmed.ncbi.nlm.nih.gov/9266031/) gives 6 mandible, 74 nasal and 17 other facial fractures. If complete and disjoint, those 97 yield 6.19% mandible and 76.29% nasal versus 4.8% and 75.0%. The primary coding and any weapon restriction still need reconciliation. The nose remains predominant.
* Table 2 describes shares of fractures. The [US study](https://pubmed.ncbi.nlm.nih.gov/21683499/) counts emergency visits. The [two-city comparison](https://pubmed.ncbi.nlm.nih.gov/17391922/) includes 665 people with 1,042 fractures in one city and 210 with 252 in another. A fracture-weighted percentage can give multiple weight to a single encounter. The leading reported mechanism also differs across settings.
* In the [CT angle study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8712157/), **all 120 already had an anterior mandibular fracture**. Sixty had an additional condylar fracture. The published ranges have a 0.63° gap. The text cites Levene's variance test (p = .041) to support the difference in means. That test addresses dispersion. Treating the ± values as sample standard deviations and groups as independent, [a Welch calculation](trauma.py) gives a difference of 15.21° (95% interval 13.49–16.93). The separation survives. Initial fracture probability, type of contact and exposure in the community remain unknown. The angle uses an incisor axis and a line from point B to pogonion. Tooth orientation can change it with no change in horizontal projection.

## The feeding alternative

[Table 1 of the feeding analysis](https://www.albany.edu/news/pdf_files/strait_2009.pdf#page=3) reports absolute tensile-to-compressive principal strain ratios. Across all 24 matched model comparisons, the *A. africanus* mean is lower than the macaque mean. The largest separations are at the nasal margin. Under normal premolar loading the ratio there is 0.45 versus 1.86. Ratios preserve loading balance while discarding absolute scale. Nodes share a skull, load cases reuse it, and the table compares the rostrum. Counting these as 24 independent evolutionary observations or equating a lower ratio with stronger bone would overstate the result. Numerical checks.

[Developmental work on chin prominence](https://doi.org/10.1111/joa.12307) adds another mechanism. Growth can rearrange the relation between the chin, teeth and the rest of the face. The mandibular simulations here address a different structure from the rostral feeding model. The competition between functions needs both loads on the same anatomical variants.

## Human variation and genetics

In [the CANDELA analysis](https://doi.org/10.1038/ncomms11616), an ordinal chin rating and a surface landmark ratio correlate at .58. The quantitative measure divides distance 30–32 by distance 29–32 ([supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC4874031.1/ncomms11616-s1.pdf), Tables 9 and 11). Neither measure is the CT angle or the frame contact offset. The reported EDAR association with the ratio has p = 4 × 10⁻¹⁰ in a quantitative cohort of up to 2,955. The 501-person replication tested the four ordinal nose associations. [A separate study of 1,027 participants](https://pubmed.ncbi.nlm.nih.gov/26603699/) links the variant to chin type as well as other traits. The multiple developmental effects leave the target of any historical selection unresolved.

### A problem in the variance decomposition

I [extracted](genetics.py) all 24 rows of Supplementary Table 14. The paper describes ordinary R² increments over age, sex, BMI and five genetic principal components. On identical observations the joint fit can always set six added coefficients to zero. Its increase in R² must be at least that of any single variant. [Lean](Histories.lean) checks the optimisation argument for discretised errors and the three gaps below.

| Quantitative trait | Largest single increment | All seven | Gap in percentage points |
|---|---:|---:|---:|
| Upper lip thickness | 0.39% | 0.32% | 0.07 |
| Chin protrusion | 1.32% | 1.09% | 0.23 |
| Nasion position | 1.33% | 1.15% | 0.18 |

All 14 ordinal rows and seven of ten quantitative rows meet that necessary condition. Rounding can cover at most 0.01 points. Differing complete cases, adjusted statistics or transcription could explain the discrepancies. Per-fit sample counts and regression output would help. The individual associations do not depend logically on this nesting check. For nasion position the covariates alone account for 30.21% in the table. Attributing that much variation to the seven markers would be incorrect.

These are analyses of published genetic summaries. No genotype files were used. The CT and genetic papers entered the private review queue. Two GPT readings agree on the key discrepancies and come from the same model family. No separate-system or human confirmation yet. No linked correction surfaced in Crossref for the CT or genetic article.

## Does subsistence explain actual skeletal differences?

A [global comparison of farming and foraging groups](https://escholarship.org/content/qt0p8573bv/qt0p8573bv.pdf#page=4) provides a useful check on what the simulations mean. Table 1 gives a reference mandible centroid size of 215. The estimated dairy contrast is −6.6 units (95% credible interval −11.1 to −2.1), about −3.1% of the reference. The broader soft-food contrast is −3.0 (−6.5 to 0.8), and cereal agriculture −1.5 (−5.6 to 2.4). The male contrast in the dairy model is +10.7 (9.1 to 12.4). Only the dairy interval among those three mandibular diet contrasts excludes zero.

The models substitute one subsistence category for another. These are overlapping comparisons with different reference groups. Food texture was inferred, most genetic relatedness was predicted from geography, and the authors describe why they omitted a chronology predictor. A coastal travel network could make geographic proximity a poor measure of shared ancestry. The dairy result deserves weight. Extending it to all food processing or treating it as a within-lineage experiment would lose those distinctions. Only published estimates were available for this comparison.
