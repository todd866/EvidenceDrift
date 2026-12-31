# Where did the sertraline effect of −2.76 come from?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCGI_SCALE.md). Please use public evidence only.

The [earlier audit](WAN_PATH.md) compared two extractions of SADHART. We can now reproduce both, down to the last printed decimal of each confidence limit. **They point to different outcomes and different interpretations of the numbers in parentheses.** The earlier Hamilton result is an alternative outcome choice. It is not a correction to a global improvement score.

## Trace the inputs

[Glassman et al., Table 6](https://jamanetwork.com/journals/jama/fullarticle/195184) reports 186 participants assigned sertraline and 183 assigned placebo. The [publisher's text rendering](https://cdn.jamanetwork.com/article-minimal/195184) labels both rows as means with SDs. The footnotes describe repeated measures. The [abstract](https://pubmed.ncbi.nlm.nih.gov/12169073/) distinguishes the two full-sample tests.

| Measure | Sertraline | Placebo | Trial P |
|---|---:|---:|---:|
| Clinical Global Impression of Improvement (CGI-I) | 2.57 (0.06) | 2.75 (0.07) | .049 |
| Hamilton depression score change | −8.4 (0.41) | −7.6 (0.41) | .14 |

[Python](cgi_scale.py) checks both outcomes across all three reported populations under two readings of the parentheses. The populations overlap. This is a search for a numerical match, not twelve independent tests.

* **[Wan et al., Figure 2B](https://doi.org/10.1186/s12888-025-06843-y).** Treating 0.06 and 0.07 as individual SDs gives a pooled SD of 0.06515 and Cohen's d of −2.7628. With variance 1/186 + 1/183 + d²/(2 × 369), the rounded result is **−2.76 (−3.05 to −2.48)**. Only the full-sample CGI-I calculation matches all three numbers.
* **[Taylor et al., page 181](https://doi.org/10.1192/bjp.bp.110.077610).** Treating the Hamilton entries of 0.41 as standard errors of independent means and multiplying each by the square root of its arm size gives **−0.14 (−0.35 to 0.06)**. Taylor prints SD 5.59 in both arms. The reconstruction uses slightly different SDs and matches the reported standardized result.

## Why the denominator matters

[CGI-I](https://pmc.ncbi.nlm.nih.gov/articles/PMC2880930/) uses one integer from 1 to 7 at each assessment. For either displayed mean, even allowing rounding, every possible integer is at least 0.24 away. The root mean square distance must therefore be at least 0.24. A raw cross-sectional SD of 0.06 or 0.07 is impossible. [Lean](CgiScale.lean) checks this bound for any list of integer ratings and any rational centre from 2.56 to 2.76.

That proof does not apply to averages across visits or fitted values. Table 6 describes five CGI-I visits and a baseline covariate. Reading the entries as independent standard errors gives an approximate two-sided P of .051, close to the reported .049. That is a diagnostic clue. The model covariance and patient-level dispersion are needed to establish a valid standardized effect. The match alone cannot establish the review authors' workflow or whether the label originated in typesetting.

## Does the headline depend on this row?

Using the same [random-effects reconstruction](wan_path.py), with the unresolved Vasiuk row shown separately, gives the following sensitivity results. Negative values favour treatment.

| SADHART handling | Keep Vasiuk | Omit Vasiuk |
|---|---:|---:|
| Published | −1.023 (−1.671 to −0.375) | −0.667 (−1.294 to −0.040) |
| Omit SADHART | −0.702 (−1.182 to −0.222) | −0.242 (−0.613 to 0.129) |
| CGI-I independent-SE scenario, d ≈ −0.20 | −0.613 (−1.018 to −0.207) | −0.221 (−0.531 to 0.088) |

The published pooled interval still excludes zero if SADHART alone is removed. The joint sensitivity remains even without substituting Hamilton for CGI-I. None of these pools resolves the [overlapping study populations](MI_UNITS.md). The most useful missing evidence is the review's extraction sheet identifying outcome, visit, unit of analysis and source of the SD, alongside the trial's model-based uncertainties.
