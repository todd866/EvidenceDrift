# Did Jeju divers have lighter bones at the hip?

> **Working analysis · open for review.** AI-assisted reconstruction from published summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Jeju%20hip%20density). Pair correlations by menopausal status would improve the uncertainty estimates.

The women divers had **higher average mineral density at the femoral neck** than matched controls, 0.756 versus 0.694 g/cm². Yet 45 of 61 divers also farmed. In this community, the same skeleton experienced both underwater work and work on land. A simple division of people into aquatic and terrestrial specialists would miss that overlap.

I used the [2003 hospital study, pages 414–417](https://ksoem.or.kr/?jet_download=a1570428b69930f4273cbf893760787f627582f5#page=4). A [later report](https://pubmed.ncbi.nlm.nih.gov/16626996/) describes the same city, group sizes, matching factors and approximate diving tenure. It reports total hip and neck results. I treat the samples as potentially overlapping and use only the 2003 numbers here. The women averaged about 54 years of age and divers reported an average of 34 years of diving.

## Where the difference comes from

Each entry is the diver mean minus the control mean in g/cm² from Table 4. The last column gives the premenopausal contribution to the difference after weighting the two groups by their sizes.

| Region | All 61 pairs | Before menopause, 16 pairs | After menopause, 45 pairs | Share from the 16 |
|---|---:|---:|---:|---:|
| Femoral neck | +0.062 | +0.165 | +0.025 | 70% |
| Trochanter | +0.041 | +0.099 | +0.020 | 64% |
| Ward's triangle | +0.057 | +0.167 | +0.019 | 76% |

For the neck, 16 × 0.165 divided by (16 × 0.165 + 45 × 0.025) gives 70.1%. Allowing each mean half a last digit of rounding keeps this between 69% and 72%. Sampling uncertainty is much larger. The standard deviation among premenopausal divers was 0.255 compared with 0.071 in their controls.

I assumed matching within menopause groups. At zero within-pair correlation the approximate 95% interval for the overall neck difference is +0.009 to +0.115. The difference between the two subgroup gaps is +0.140 with an interval of −0.005 to +0.285. Assuming correlation +0.5 in both strata changes the latter interval to +0.016 to +0.264. These are sensitivity calculations. The paper does not give the needed pair correlations. The three regions share women and the intervals are unadjusted for multiple comparisons.

## Does time underwater explain it?

The later abstract proposes a reduction proportional to time in water. The earlier study lets us check the direction and precision of a related comparison. Within divers, annual hours correlated weakly negatively with density at the neck, trochanter and Ward's triangle (−0.090, −0.199, −0.104). With age and weight included, the corresponding p values were 0.885, 0.223 and 0.783 (Tables 5–6). Exposure error, changes in work with health and the difference between annual and lifetime hours limit this comparison. The adjusted coefficients and standard errors round too close to zero to recover useful effect sizes.

The neck age gradient was about −0.112 per decade in divers versus −0.062 in controls. The estimated slope difference has an approximate 95% interval of −0.102 to +0.0002 assuming independent groups. Both other regions also give intervals spanning zero. Matching can change these intervals. More fundamentally, a single examination compares women born in different years. [Jeju's changing workforce](COHORTS.md) makes recruitment history a serious alternative to faster loss within a woman.

Farming deserves the same scrutiny. The paper lists farming as secondary work for 45 divers and as the occupation of 23 controls. If those labels meant identical exposure and farming alone explained the neck gap through a constant additive effect, the required increment would be 0.062 × 61 / 22 = **0.172 g/cm²**. This large requirement is a benchmark. The categories are asymmetric and we lack hours or bone measurements by farm work. Health selection into diving, diet, body proportions and other loading remain possible contributors.

## What this changes in the coastal reconstruction

I would give more weight to histories in which underwater work, farming or hauling and access to a fishing ground vary independently. [Land training in swimmers](JUMPS.md) offers a separate way to investigate loading. Hip density here is mineral per projected area. It cannot tell us the total mass of a skeleton, its [effect on swimming](TRIM.md), brow geometry or whether any difference was inherited. A prediction that divers should consistently have lower hip density fares poorly in this sample. Selection for lighter bodies in some earlier coastal settings remains open.

## Reproduce

Run `sh replay_diverhip.sh` with curl, sha256sum, uv and elan. The [replay](replay_diverhip.sh) verifies the PDF hash, checks the [numerical output](diverhip.txt) and runs [Lean](DiverHip.lean) for the rounding and farming bounds. The [analysis](diverhip.py) reads Table 4 and checks subgroup reconstruction of marginal means and standard deviations. For paired contrasts it uses (s₁² + s₂² − 2ρs₁s₂)/n and combines strata with Welch degrees of freedom. For each simple regression the fitted line passes through the means, so the slope is (mean density − intercept)/mean age. Its estimated variance is [(SD density / SD age)² − slope²] / (n − 2). The diver correlations provide a cross-check. The near-zero endpoint is sensitive to rounding.
