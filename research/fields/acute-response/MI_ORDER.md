# Which group was in the numerator?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMI_ORDER.md). Please use public evidence only.

The mortality panel in [Wan et al., Figure 3B](https://doi.org/10.1186/s12888-025-06843-y) combines one estimate for **untreated versus treated** depression with six estimates running the other way. Reversing the comparison moves the pooled ratio from 0.957 to 0.854. Both intervals include 1. This example matters because the statistical conclusion survives a demonstrable error in what the numbers mean.

## Seven estimates labelled HR

| Source | Displayed ratio | What the source compares |
|---|---:|---|
| [Fehr](https://pubmed.ncbi.nlm.nih.gov/30704672/) | 1.67 | Odds ratio for discharge prescription versus none, one-year death |
| [Kim](https://pubmed.ncbi.nlm.nih.gov/30043065/) | 0.82 | Hazard ratio for escitalopram versus placebo |
| [Smolderen](https://pmc.ncbi.nlm.nih.gov/articles/PMC5796757/) | 1.75 | Hazard ratio for untreated versus treated depression in the TRIUMPH registry |
| [Zuidersma](https://pubmed.ncbi.nlm.nih.gov/23272985/) | 0.74 | Hazard ratio for a depression care strategy versus usual care |
| [Taylor](https://jamanetwork.com/journals/jamapsychiatry/fullarticle/208766) | 0.59 | Adjusted hazard ratio for SSRI users versus nonusers within ENRICHD |
| [Berkman](https://jamanetwork.com/journals/jama/fullarticle/196763) | 0.98 | Hazard ratio for ENRICHD psychosocial intervention versus usual care |
| [Glassman](https://jamanetwork.com/journals/jama/fullarticle/195184) | 0.39 | Risk ratio for sertraline versus placebo, two versus five deaths |

TRIUMPH counted documentation of a discharge diagnosis, a medication prescription or a counselling referral as treatment. A diagnosis alone could qualify. Its HR of 1.75 (0.83–3.72) becomes 0.571 (0.269–1.205) when expressed with the treated group first. Taking reciprocals fixes the direction. It cannot turn a recorded diagnosis into medication exposure.

## Reconstruct the pool

[Python](mi_order.py) recovers log standard errors from the displayed limits and applies DerSimonian–Laird random effects. All seven weights match Figure 3B to two decimals. The reconstruction uses 1.75 exactly as printed. The reversal changes the log estimate's sign, preserves its within-study variance and triggers a fresh estimate of between-study variance.

| Diagnostic | Pooled ratio (95% interval) | I² |
|---|---:|---:|
| As printed | 0.957 (0.699–1.311) | 66.7% |
| Reverse TRIUMPH | 0.854 (0.626–1.167) | 66.1% |
| Omit TRIUMPH instead | 0.894 (0.644–1.243) | 68.4% |
| Reverse TRIUMPH and omit Taylor to retain one ENRICHD row | 0.923 (0.667–1.277) | 62.5% |

The Results text reports no significant heterogeneity for mortality. Figure 3B reports P = .006. We obtain Q = 18.044 on six degrees of freedom, P = .00612. This test concerns variation across estimates. It does not test a treatment benefit.

[Lean](MiOrder.lean) counts four of seven rows with the specified hazard measure and treatment-first direction and checks the sign change for a fixed positive contribution. Source coding is a human judgement. Even those four rows address different interventions and two share participants. None of these diagnostic pools can establish mortality safety or a causal survival benefit. See the [related audit of recurrent infarction](RECURRENT_MI.md).

## Did the estimate travel?

An [OpenAlex citation lookup](https://api.openalex.org/works?filter=cites:W4409698132) returned eleven records on 31 December 2026. We checked two citation contexts. A [systematic review, introduction reference 4](https://doi.org/10.1093/eurjpc/zwag144) describes the earlier review's pharmacological focus. A [narrative review, reference 88](https://www.mdpi.com/2077-0383/15/18/6967) cites it for tricyclic toxicity, although Wan's limitations restrict the included drug classes to SSRIs and mirtazapine. Neither passage repeats the mortality number. The other nine records remain unclassified. Citation counts alone cannot show that clinicians relied on this estimate.
