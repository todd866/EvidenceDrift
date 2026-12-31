# Does a shared answer imply a shared experience?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FPRESSURE.md). Please use public evidence only.

Suppose for the moment that pressure really is one number. A person endorses an item when pressure reaches the threshold at which that person would describe the situation that way. Even with thresholds shared within each population, adding a constant to every level and every item threshold in one population leaves every answer unchanged. The shift can place a selected person's latent level on either side of any fixed comparison value elsewhere. [Lean](Real.lean) proves this for any number of items and observations under that model. It also covers a common shift across time. A within-person difference then survives the shift, though changing thresholds over time would defeat that protection.

A deeper problem precedes calibration. Someone might freely delegate a decision to family. Someone else might acquiesce because refusing would cost them housing. They can give identical answers about who made the decision. Which alternatives were realistically open, who could revoke the arrangement, and what would have followed refusal are distinct questions. A common score assumes a rule for weighting those differences.

[French-language validation](https://doi.org/10.1186/s12888-017-1519-4) examined translation, consistency and relations with other measures. This can support local use without establishing common response thresholds internationally. A [meta-regression](https://www.cambridge.org/core/journals/the-psychiatrist/article/prevalence-of-perceived-coercion-among-psychiatric-patients-literature-review-and-metaregression-modelling/8D60AD634E382F67D5DA8AEB7B85DCF9) found prevalence varied with instrument. Instrument choice was not randomised.

## Two separate audits

[Ten Norwegian adolescent wards](https://doi.org/10.1186/s12913-018-3208-5) recorded formal coercion (involuntary admission or coercive measures) and high experienced coercion (ECS >2). Of 96 adolescents, 33 reported high pressure. The conditional percentages 73.7 and 24.7 uniquely reconstruct the following counts assuming nearest-tenth rounding and complete status groups.

| Status | High experience score | Other score |
|---|---:|---:|
| Formal coercion | 14 | 5 |
| No formal coercion | 19 | 58 |

Using the formal flag misses 19/33 high reports. Even the best deterministic binary prediction based only on that flag disagrees for at least 24/96 in this sample, as checked in Lean. The report is the prediction target. This says nothing about whether any particular admission was justified.

[Karachi, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6734997/#t2) uses a different instrument, threshold, population and admission practice. All seven breakdowns of the same 87 people sum to 54 high and 33 low. The prose reports 70% high, which would require 61. The table gives 47/53 voluntary and 7/34 involuntary high. The striking direction warrants checking translation, keying and status coding before interpretation. The arithmetic mismatch alone cannot tell us which is right.

Separately, the prose describes 44% versus 41% high on the PES subscale as significantly different. [Enumeration](pressure.py) allows up to one percentage point of error and any smaller positive denominators within the two groups. Across 374 tables the minimum uncorrected Pearson p is 0.675 and minimum two-sided Fisher p is 0.770. A test of the underlying scores or an adjusted model would be a different comparison. This check concerns the printed proportions alone.

## What can travel?

Compare a specified change in a decision process within each setting. For example, offer access to independent advocacy, then record attempted refusal, whether it was honoured, foreseeable consequences, patient accounts and subsequent safety. Keep the local meaning of delegated authority explicit. Before comparing levels, test whether the same concrete scenarios elicit equivalent interpretations, whether the respondent can safely disagree and whether item thresholds are defensibly anchored. Vignettes themselves require comparable interpretation. Report unresolved comparisons separately. Neither of these studies supplies a cross-country ranking.

[European follow-up and decision value](EUNOMIA.md) examines a different question, retrospective endorsement of admission.
