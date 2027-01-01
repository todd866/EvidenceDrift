# When does applying a clinical cutoff erase a group difference?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBERLINCLINICAL.md). Please use public evidence only.

The Berlin records give a clear answer to a question we added. At baseline, **192 of 729 people with breast cancer or DCIS (26.3%)** crossed published thresholds in at least three functioning domains, compared with **62 of 479 (12.9%)** with other breast diseases. The order of these two proportions survives keeping only the ten two-way tables of original scores. If the scores are first reduced to flags, even all ten exact two-way tables of those flags permit the opposite order.

The threshold itself is unchanged throughout. What changes is how much information survives after removing the link between a person's five scores.

## A comparison with a negative control

| Group | Observed | Bound from ten original-score tables | Extreme attainable with ten binary tables |
|---|---:|---:|---:|
| Breast cancer or ductal carcinoma in situ | 192/729 | At least 125/729 | 122/729 (16.7%) |
| Other breast diseases | 62/479 | At most 82/479 | 95/479 (19.8%) |
| Fibroadenoma | 31/270 | At most 34/270 | 41/270 (15.2%) |

With the original score pairs the first comparison has a certified minimum separation of at least 125/729 − 82/479 = 97/349191, about **0.028 percentage points**. This lower bound need not be attainable. It is a logical guarantee conditional on the recorded tables, not a confidence interval or evidence of population separation.

The binary tables allow 122/729 − 95/479, about **−3.10 percentage points**. The checker constructs both alternatives and verifies all four cell counts for each pair against the data. The fibroadenoma comparison cannot reverse even with the binary tables. It retains at least 1.55 percentage points of separation. We examined these contrasts retrospectively.

The full score pairs still leave considerable uncertainty about the magnitude. Holding the complete four-way table of physical, role, emotional and social scores fixed while varying cognitive scores subject to all their pair constraints allows 142 or 250 people to meet the rule in the first group. Those examples preserve every original score pair.

## What belongs to the study and what we added

[Karsten and colleagues](https://pubmed.ncbi.nlm.nih.gov/35066338/) compared domains and presented reference scores. We matched the three published group sizes using complete QLQ-C30 records in [Data PROM Baseline v4](https://doi.org/10.17632/wrhr5862cb.4). Our counts are unadjusted. The previous [668-person analysis](BERLINPAIRS.md) excluded DCIS. Here we include 61 complete DCIS records. The data are pretreatment assessments at one centre.

We used functioning scores strictly below the [Giesinger et al. thresholds, table 4](https://pure.uva.nl/ws/files/48393817/1_s2.0_S0895435619307085_main.pdf#page=5) of 83 physical, 58 role, 71 emotional, 75 cognitive and 58 social. The three-of-five rule is our analytical probe. It is neither a validated referral rule nor the Berlin authors' claim. The alternatives describe missing information in summaries. They do not contradict the observed comparison or establish a treatment effect.

## How the guarantee works

The [checker](berlinclinical.py) enumerates candidate score combinations consistent with the observed pair cells. For a lower bound it assigns each pair cell a coefficient so that the ten coefficients selected by any possible row sum to at most its three-of-five indicator. Summing those coefficients against the known cell counts gives a lower bound for the whole group. Negating the indicator gives an upper bound.

SciPy proposes coefficients. The checker converts them to fractions, evaluates every allowed row, subtracts the worst positive violation times group size and rounds inward using integrality. For binary tables it also verifies that integer examples attain the bounds. No participant rows are printed.

For this question a single count of people meeting the rule would suffice. Keeping every pair after thresholding costs more space and can still lose the direction of the comparison.
