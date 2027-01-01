# Can the published Edinburgh summaries describe the same 44 women?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FEPDSBOUND.md). Please use public evidence only.

**No, if both summaries are treated as empirical moments of the same scores.** A later review estimated arithmetic moments from transformed summaries. Its placebo estimates cannot jointly reproduce the earlier geometric means on the Edinburgh Postnatal Depression Scale (EPDS), even allowing for ordinary rounding. This is a limit on using converted estimates as observations. It gives no evidence of invented patients.

## What was reported

[Appleby et al.](https://www.bmj.com/content/314/7085/932) compared fluoxetine and placebo with one or six counselling sessions. They analysed log scores. The [earlier Cochrane review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10589908/) reports 12-week geometric means by counselling group. The [2021 review, PDF page 44](https://eprints.whiterose.ac.uk/171272/1/Brown_et_al_2021_Cochrane_Database_of_Systematic_Reviews.pdf#page=44) supplies the group sizes. Its [Analysis 7.3](https://eprints.whiterose.ac.uk/171272/1/Brown_et_al_2021_Cochrane_Database_of_Systematic_Reviews.pdf#page=84) supplies the converted arithmetic means and SDs.

| Arm | One session | Six sessions | Pooled geometric mean | Converted mean (SD) | Highest compatible geometric mean |
|---|---:|---:|---:|---:|---:|
| Placebo | 10.3 (23) | 9.5 (21) | 9.91 | 14.27 (12.48) | 9.39 |
| Fluoxetine | 7.1 (22) | 7.5 (21) | 7.29 | 9.06 (6.83) | 7.91 |

Numbers in the session columns give the geometric mean and group size. The last column allows even continuously valued scores in the [0–30 range](https://meteor.aihw.gov.au/content/704377/Print). The fluoxetine row passes this necessary condition. Passing does not prove the original data were recovered.

## Why there is a ceiling

Let m be the arithmetic mean, v = (n−1)s²/n the variance of the empirical distribution, and b = 30. Put a = m − v/(b−m) and p = (m−a)/(b−a). A distribution with mass p at b and the rest at a has exactly those moments. For these inputs a is positive.

That distribution maximises the average of f(x) = log(x+c) for offset c ≥ 0. To see why, interpolate f by a quadratic q that matches its value and derivative at a and its value at b. The interpolation remainder is f'''(ξ)(x−a)²(x−b)/6 ≤ 0. Thus q dominates f throughout the scale. If c is zero, an observation of zero already makes the unshifted geometric mean zero. The expectation of q depends only on the first two moments and equals the expected log for the two-point distribution. Exponentiate and subtract c to obtain the ceiling.

The [checker](epdsbound.py) uses a fixed interpolation point of 4.6 and exact rational bounds on the logarithms for the rounding test. It allows ±0.05 on each geometric mean and ±0.005 on the arithmetic mean and SD. Even the lower geometric endpoints imply a pooled value above 9.8. The quadratic gives an upper bound below 9.8. With log(score + 1) and subtraction of one after conversion, the nominal ceiling rises to 9.74 and the rounding test still rejects compatibility.

## Does it change the finding?

Holding both means fixed and varying only the placebo SD gives an illustrative boundary of 12.05 under plain logs. At that boundary the [three-study sensitivity estimate](SCALESWITCH.md) moves from −0.374 to −0.381. With offset one, the boundary is 12.33 and the estimate is −0.377. These are moment limits allowing arbitrary probability weights, not corrected trial estimates. The apparent benefit slightly increases in this particular exercise.

The [review explicitly acknowledges conversion uncertainty](https://eprints.whiterose.ac.uk/171272/1/Brown_et_al_2021_Cochrane_Database_of_Systematic_Reviews.pdf#page=31). The calculation assumes the earlier summaries are ordinary group geometric means for the same analysis population and visit. Adjusted model estimates, different imputation sets, a different transformation or a transcription discrepancy could break that link. The subgroup figures here come from the earlier review. The original analysis worksheet would distinguish those explanations. Until then, retain the transformation, source and uncertainty when using these values downstream.
