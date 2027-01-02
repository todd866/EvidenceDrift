# How can a biopsy pathway detect 94% of cancers while its decision rule detects 25%?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBIOPSYGATE.md). Please use public evidence only.

Fifty of the 54 significant cancers in [Girometti et al.](https://doi.org/10.1259/bjr.20210886) were in men with PI-RADS 4 or 5 findings. A strategy that biopsies all of them automatically starts with 50 detections. Only four cancers remain where PSA density can change the decision.

This is a retrospective reconstruction from Table 1 of one cohort cited as reference 67 in [Haj-Mirzaian et al.](https://doi.org/10.1001/jamanetworkopen.2024.4258). Apply the strategy in the last section of the review’s Table 2. Defer biopsy only if MRI is PI-RADS 3 or below and PSA density falls below the specified cutoff. Use biopsy grade group 2 or higher as the outcome. The primary paper also evaluates other rules. We do not substitute their performance for this reconstruction.

| PSA density cutoff | Biopsies deferred out of 123 | Significant cancers deferred | Whole pathway sensitivity | Sensitivity within PI-RADS ≤3 | Negative predictive value |
|---|---:|---:|---:|---:|---:|
| 0.10 | 22 | 3 | 51/54 | 1/4 | 19/22 |
| 0.15 | 36 | 3 | 51/54 | 1/4 | 33/36 |
| 0.20 | 37 | 4 | 50/54 | 0/4 | 33/37 |

The move from 0.10 to 0.15 spares 14 additional biopsies without deferring another significant cancer in this sample. The next step spares one more and defers the last significant cancer in the subgroup. The whole pathway still detects 92.6%. The four subgroup events cannot establish stable population rates or an optimal cutoff.

## Which denominator belongs to the decision?

For a screening programme, whole-pathway sensitivity is meaningful. For a clinician already looking at a low or equivocal MRI, the automatic referrals are no longer in the decision set. Within that set, sensitivity asks how many cancers the rule retains. Negative predictive value instead asks how many deferred patients do not have the target condition. At 0.15, those answers are 25% and 91.7% respectively.

The review reports pooled whole-strategy sensitivities of 97%, 95% and 87% for these cutoffs. The conditional figures above are from one included study. They cannot be used to infer pooled conditional sensitivity. The review also reports separate MRI strata. Its 67% estimate for PI-RADS ≤2 at 0.15 concerns avoidance of unnecessary biopsies, defined by the absence of clinically significant disease. Its sensitivity estimate in that row is 66%, with a 95% interval of 45–83%.

## The general result

Let a be significant cancers automatically referred, b those facing the rule, and c those it retains, with b positive and 0 ≤ c ≤ b. The difference in sensitivity is

    (a+c)/(a+b) − c/b = a(b−c) / [b(a+b)].

If the rule retains zero and a = m × b, whole sensitivity is m/(m+1). It can approach one with no improvement in the rule. A useful evidence record keeps the cancer counts entering and leaving each branch, plus the corresponding non-cancer counts.

[Lean 4.36.0](BiopsyGate.lean) verifies the cross-multiplied identity and the family of counterexamples. The [source check](gate.py) pins both XML files, checks the reference and reconstructs the decisions from published biopsy counts. Neither establishes the effect of delayed diagnosis or the safety of deferral. See also [the separate screening trial and 2023 guideline audit](PATHWAY15.md).
