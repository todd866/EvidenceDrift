# How different would the missing contexts have to be?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcontext.md). Please use public evidence only.

Among 436 linked cases where the Dutch app advised higher-level care, crews took 219 to a higher centre and 217 elsewhere. Severe injuries occurred in **51/219 (23.3%) versus 9/217 (4.1%)**. These are the [published Table 3 counts](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2803028). The following sensitivity analysis is ours.

A hidden combination of geography, referral pathways, available beds and injury mix could account for all of that association. But it would have to produce a substantial spread in at least one observable rate. **If no hidden group has a positive association between higher routing and severe injury, either the severe injury rate or the higher routing rate must span at least 48.53 percentage points across groups.** This is an exact descriptive statement about the printed proportions, conditional on that explanation. It places no lower bound on skill.

## How the association can reverse

Here is one constructed split. Every cell contains cases. The two rows sum exactly to the original table.

| Hidden context | Severe among higher routes | Severe among lower routes | Overall severe | Routed higher |
|---|---:|---:|---:|---:|
| A | 1/122 | 2/204 | 3/326 | 122/326 |
| B | 50/97 | 7/13 | 57/110 | 97/110 |

In each context the patients sent higher are **less** likely to be severely injured. Most severe injuries occur in B, where nearly everyone goes higher. This example does not describe an observed hospital, diagnosis or ambulance region.

There are 4,336 such strict reversals over positive integer splits into two groups, counting a swap of names once. The smallest possible maximum of the two absolute rate differences is 50.90 points, attained above. Allowing ties gives 4,412 splits and 50.76 points. These are possibilities, without probability weights. The number of tables is no measure of how plausible an explanation is.

## Any number of groups

Let S be severe injury and T higher routing in this selected sample. Write a = 60/436, b = 219/436 and c = 51/436 − ab. For each hidden group let s and t be its two rates. Weight by group size. If every within-group covariance is nonpositive, averaging the joint probabilities gives c ≤ Cov(s,t).

Subtract each rate's minimum to obtain nonnegative variables U and V with means u and v. Suppose each range is bounded by R. Then E[UV] ≤ R min(u,v). Consequently

    c ≤ R min(u,v) − uv ≤ u(R−u).

The second inequality holds whether u or v is smaller since u ≤ R. Take R = a + c/a = 529/1090. Here R ≥ 2a and 0 ≤ u ≤ a, so u(R−u) ≤ a(R−a) = c. If both ranges were strictly below R the first bound on E[UV] would be strict, since positive covariance requires positive means. This proves the lower bound. [Lean checks the weighted finite-group argument](Context.lean) over rational rates scaled by 2,180.

The bound is sharp for probability mixtures. Mix two internally independent groups with weights 379/529 and 150/529. The first has severe rate zero and routing rate 159/436. The second has severe rate 529/1090 and routing rate 17/20. Both spreads meet the bound exactly and the mixture recovers all four observed proportions. This permits fractional masses and a zero risk, unlike the integer calculation.

## What would count as evidence in Perth?

An audit could first define transport-time bands, ambulance catchments, referral status, bed availability and time of day **before** seeing injury outcomes. For a given joint partition, report both ranges and the within-group associations, with counts. If both empirical ranges fall below the bound for that cohort, those contexts alone cannot make every within-group association disappear. Large ranges merely leave the explanation open. A richer joint partition can have a wider range than any factor inspected separately. Small groups, selection, imputation and sampling variation require a separate uncertainty analysis before making population claims. The Dutch number cannot be carried over as a Perth threshold.

For perspective, the observed conditional mutual information is 0.06073 bits per higher-advice case, or 0.04435 per linked registration across both advice categories. Selecting 219 uniformly from those 436 gives probability 1.92 × 10⁻⁹ of covering at least 51 of the 60 severe cases. Uniform selection ignores every other cue, including location. Rejecting that benchmark tells us little about how the association arose. Both the constructed reversal and the pooled observation have exactly the same value of that statistic.

[Calculation](context_bounds.py) · [Tests](test_context.py) · [What the separate flags can recover](discretion.md)
