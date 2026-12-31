# When does a better prognosis change a decision?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FRESPONSE.md). Please use public evidence only.

A new observation can make a forecast much more accurate while adding nothing to the choice between two treatments. For a fixed binary outcome, the gain depends on whether the observation changes which action minimises risk. We checked this distinction in the [International Stroke Trial](https://pubmed.ncbi.nlm.nih.gov/9174558/) and formalised it in [Lean](Response.lean).

## What the trial can answer

The [analysis plan](RESPONSE_PLAN.md) was committed at 6f6af4e before inspecting these subgroup contrasts, after examining the overall results, baseline frequencies and prior evidence. This is exploratory work on historical trial allocations. An [individual patient data analysis of three trials](https://pmc.ncbi.nlm.nih.gov/articles/PMC4973666/) already found that risk targeting with simple clinical variables did not improve net benefit. It includes this trial, so it cannot independently replicate our analysis.

We kept all 19,435 participants in the allocation frame. The six-month endpoint was known for 19,285. We used baseline age, consciousness and the number of present or unassessable neurological deficits to assign a fixed score. We estimated effects of random assignment to aspirin across the trial's mix of heparin allocations. We never used the outcome-selected Gemini pairs to infer treatment effects.

| Score | Death or dependency without aspirin allocation | With aspirin allocation |
|---|---:|---:|
| 0 | 392/1,275 (30.7%) | 318/1,241 (25.6%) |
| 1 | 1,494/3,102 (48.2%) | 1,471/3,176 (46.3%) |
| 2 | 1,573/2,258 (69.7%) | 1,584/2,266 (69.9%) |
| 3 or more | 2,666/3,011 (88.5%) | 2,627/2,956 (88.9%) |

In the no-aspirin arm the score ranked a randomly chosen adverse outcome above a favourable outcome 74.6% of the time, counting ties as half. The lower bands had the larger estimated absolute benefit. Using the fixed threshold of two, the estimated reductions in adverse outcomes per 1,000 were 25.9 (approximate 95% interval 5.3 to 46.5) below the threshold and −1.9 (−17.0 to 13.3) above it. The high-minus-low difference was −27.7 (−53.3 to −2.2). The high-risk estimate is compatible with both benefit and harm.

A rule allocating aspirin only to the higher-risk group would give an estimated **11.8 additional adverse outcomes per 1,000** compared with allocating it to all (2.4 to 21.2). Restriction to the lower-risk group gives −1.0 (−9.3 to 7.2). Neither supports an improvement over uniform allocation. We weighted each policy difference by the proportion of all randomised participants in the group whose assignment would change. Allowing all missing six-month outcomes to vary gives 7.7 to 15.6 additional events for the high-only policy, conditional on this sample. That sensitivity range excludes sampling variation.

## Why the endpoint matters

These next checks followed inspection of the main analysis. For each row we subtract the event rate with aspirin allocation from the rate without. Death and survival with dependency are mutually exclusive components of the composite. The denominator includes everyone with known status, avoiding conditioning on survival.

| Events avoided per 1,000 | Lower score | Higher score | Higher minus lower, approximate hospital-clustered 95% interval |
|---|---:|---:|---:|
| Death or dependency | 25.9 | −1.9 | −27.7 (−53.4 to −2.1) |
| Death | 7.5 | 9.3 | 1.8 (−18.3 to 21.9) |
| Alive and dependent | 18.4 | −11.2 | −29.6 (−57.8 to −1.4) |
| Death or any incomplete recovery | 18.4 | 0.7 | −17.7 (−42.3 to 7.0) |
| Death or recurrent stroke within 14 days | 10.6 | 11.3 | 0.7 (−16.0 to 17.4) |

The apparent interaction largely sits in the dependent-alive category. We cannot tell whether any particular person survived with disability instead of dying, or became dependent instead of independent. In those allocated no heparin the composite interaction was −19.6 per 1,000 (−53.2 to 14.0). The difference in interactions between heparin allocations was −16.1 (independent-cell interval −67.3 to 35.1). Counting only confirmed deficits gave a composite interaction of −29.9 (−55.1 to −4.7). None of these overlapping checks supplies independent validation.

The intervals use large-sample approximations and no multiplicity correction. Cluster calculations use hospital codes and sums of within-arm residuals. Neither the main nor sensitivity analysis recreates the original minimisation algorithm. The score, policy and threshold require external testing. This analysis does not determine current treatment eligibility.

## What even a perfectly reproduced trial leaves open

Let c and t count adverse outcomes under each assignment on a common population grid within a recorded band. The individual can have an adverse outcome under both assignments, neither, only control (helped), or only treatment (harmed). For population size n the number helped can be any integer from max(0,c−t) to min(c,n−t). The number harmed changes in step. When the marginal risks are fixed, any policy that uses only the band sees the same expected event count across all those possibilities.

We constructed two synthetic populations using the same four pairs of observed risks, weighted by the full randomised band sizes. Entries are per 1,000, rounded. These are logical witnesses. They are not reconstructed patients or estimates of latent responder frequencies.

| Population | Helped | Harmed | Adverse under both | Adverse under neither |
|---|---:|---:|---:|---:|
| Minimum discordance within each band | 12.7 | 1.6 | 621.5 | 364.2 |
| Maximum discordance within each band | 302.0 | 290.9 | 332.2 | 74.9 |

Both have the same band-standardised net benefit of 11.1 per 1,000. This differs slightly from the unstandardised 12.5 because the band weights are common to both arms. Suppose an additional signal could identify exactly whom treatment would help. Compared with the best uniform decision in each band its incremental value ranges from **zero to 289.3 events per 1,000** at these plug-in risks. The ceiling rises to 295.2 allowing arbitrary assignments of missing outcomes in the observed cells. Sampling variation is outside both calculations. Nothing in this exercise shows that such a signal exists, that a clinician has it, or that high-dimensional inputs are necessary to encode it.

The actionable result is smaller and testable. Split a band into two. When the true expected costs of each action are known and measuring the split is free, the best split policy improves strictly only if the two subgroups favour opposite actions, with neither tied. We proved this for adverse counts. Observational prediction accuracy alone cannot establish the reversal. An additional variable might still matter for consent, choice of endpoint or another action outside this model.

[Trial calculation](response.py) · Counts · [Independent coding and small-grid tests](robustness.py) · Checks · [Information bounds](information.py) · Numerical output · Lean 4.36.0 verification
