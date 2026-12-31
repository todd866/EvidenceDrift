# What can a first-place ranking establish?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Frank_bounds.md). Please use public evidence only.

The [2025 fracture network review](https://doi.org/10.1186/s12891-025-08700-1) ranks percutaneous surgery first for operating time. The Results say it is significantly faster than all three alternatives. [Figure 5A](https://link.springer.com/article/10.1186/s12891-025-08700-1/figures/5) displays the three comparisons against traditional surgery. The comparison with 3D printing requires an extra calculation.

## What the forest plot implies

Use the pooled red bars. The network is a star with distinct two-arm studies on each edge. Reconstruct the usual normal contrasts treating the estimated heterogeneity as fixed. Subtract the two estimates against the common reference and add their variances for the indirect comparison. Signs below favour the first treatment when positive. Values are approximate, from pixels, with nominal two-sided intervals and no multiple-comparison adjustment.

| Operating time saved by percutaneous fixation | Minutes | 95% interval | P |
|---|---:|---:|---:|
| vs traditional | 45.1 | 32.9 to 57.3 | <.001 |
| vs robot-assisted | 32.9 | 3.6 to 62.1 | .028 |
| vs 3D printing | 9.7 | −9.4 to 28.8 | .320 |

The comparison with 3D printing would need an unusually large positive correlation between the two effect estimates for a normal 95% interval to exclude zero. No shared trial arm appears in the star. The underlying software outputs could resolve any difference in model or labelling.

## A second test using the rankings alone

SUCRA is the expected proportion of opponents ranked behind a treatment under a distribution of strict rankings. With four options, percutaneous fixation at 94.5% averages 2.835 wins. Even beating both remaining alternatives every time, it must beat 3D printing at least 83.5% of the time. Conversely, 3D printing at 69.3% averages 2.079 wins. It must beat percutaneous fixation at least 7.9% of the time.

So the fraction of rankings favouring percutaneous over 3D is **83.5% to 92.1%**. [Lean](RankBounds.lean) checks the inequalities for finite weighted rankings and constructs distributions attaining both ends while keeping all four published scores fixed. Allowing rounding by 0.05 percentage points gives 83.35% to 92.25%. The [linear program](rank_bounds.py) checks all 24 orders and generalises the calculation to other small networks.

This concerns rankings under the model. It is neither a patient's probability of benefit nor a generic conversion from SUCRA to P. If rankings and intervals use the same continuous normal contrast distribution, a positive two-sided 95% interval requires more than 97.5% of its mass above zero. Here the rank bound rules that out even without specifying covariance. Simulation noise, prediction intervals or a different ranking model could break that link. Rounding alone cannot.

## A second discrepancy in the opposite direction

The Discussion describes conventional and robot-assisted accuracy as indistinguishable. In [Figure 5F](https://link.springer.com/article/10.1186/s12891-025-08700-1/figures/5) their pooled red bar spans approximately −2.32 to −0.62 log odds, excluding zero. The Discussion also describes 3D printing as significantly outperforming the others. The estimated 3D advantage over robotics is 0.14 log odds (−0.88 to 1.16). Even perfect positive correlation cannot make the half-width smaller than the absolute difference of the original half-widths. That difference exceeds the distance between the centres. Lean checks the pixel margins allowing two pixels of error in centres and half-widths. These comparisons concern the reported model. [Clustering](network_variance.md) is a separate question.

## Calibration and scope

The replay checks the source XML for the claim wording and the set of rank percentages in each paragraph. Treatment assignments and plot-row locations are transcribed manually. From 16 pooled bars it reconstructs 30 pairwise contrasts across six panels. Averaging normal pairwise win probabilities reproduces the reported rank scores to within 1.40 percentage points in every panel. Panel F uses the complement to orient higher accuracy as favourable. This agreement checks interpretation, without establishing the source model exactly. [Tests](test_rank_bounds.py) cover unattainable scores, deterministic orders, sharp bounds and digitisation.

At the audit snapshot, [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/40312373/citations?format=json), [Crossref](https://api.crossref.org/works/10.1186/s12891-025-08700-1) and [OpenAlex](https://openalex.org/W4410015330) each returned zero indexed citing records. There is no verified downstream adoption from this search. The review's statement about operating time is the endpoint of this trace.
