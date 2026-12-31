# What did mild IVF change?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fivf_bundle.md). Please use public evidence only.

[Datta et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7902993/) pooled cumulative live births across five trials and suggested wider use of mild stimulation. For normal responders their cumulative evidence came entirely from one trial. [Heijnen et al.](https://pubmed.ncbi.nlm.nih.gov/17336650/) changed stimulation, suppression and the number of embryos transferred together. Randomisation can compare those care strategies. Recovering a stimulation effect requires an extra assumption.

The review makes that assumption explicit in the study selection section. It treats differential transfer policy as a problem for pregnancy per randomisation, then assumes cumulative pregnancy escapes it because both groups had fresh and frozen transfers. The review acknowledges different cumulative windows. Figure 6 uses 92/205 and 102/199. The primary paper's abstract highlights *term* live birth, 86 in each group. We reproduced the figure, without substituting the term endpoint.

## A testable reason the assumption can fail

Suppose everyone has two embryos, each with independent birth probability p. With immediate double transfer the probability of at least one birth is p + (1−p)p. With sequential single transfer, let q be the probability that a second opportunity is realised before the deadline following a first failure. Under the same per-embryo success probability this gives p + (1−p)qp. At p = 0.30 and q = 0.70 the difference is 6.3 percentage points despite identical stimulation. This illustrative model suggested by Gemini ignores biological interactions. It estimates nothing about actual attrition. Record transfer dates, embryos remaining, thaw losses, discontinuation and reasons, further retrievals, and births linked to each retrieval. Keep multiple gestation and prematurity separate from any live birth.

[Lean proof](IvfBundle.lean) generalises the ambiguity. For any observed interior risks a < b on a common integer scale there are two completions of the unobserved policy combinations. Both permit double transfer to weakly increase cumulative birth under each package. In one completion mild wins at both fixed transfer policies, in the other it loses at both. Even exact diagonal risks cannot decide the sign. This is an identification result for a two-factor surface. The remaining stimulation package still includes suppression, so isolating dose would require more comparisons.

## How far can eligibility move the estimate?

[Figure 6](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/af27/7902993/c92ffff9de07/dmaa035f6.jpg) gives 379/1021 versus 392/1016. [Recalculation](ivf_bundle.py) reproduces its five individual risk ratios to two decimals, pooled estimate, interval and Q = 2.01. Lower ratios mean fewer cumulative births with the mild strategy.

| Post hoc inclusion rule | Figure denominators summed | Fixed MH RR (95% CI) | Random effects RR (95% CI) |
|---|---:|---:|---:|
| Published | 2037 | 0.960 (0.860–1.071) | 0.957 (0.858–1.067) |
| Remove Heijnen | 1633 | 0.990 (0.870–1.127) | 0.992 (0.872–1.129) |
| Add Zhang | 2601 | 0.903 (0.827–0.987) | 0.903 (0.810–1.007) |
| Replace Heijnen with Zhang | 2197 | 0.910 (0.824–1.004) | 0.917 (0.797–1.055) |

Removing Heijnen leaves zero normal-responder trials in this analysis. The other four retain their original populations and protocols. [Zhang et al.](https://pubmed.ncbi.nlm.nih.gov/26259908/) reported 140/285 versus 176/279 over six months. Table II explicitly excludes it for a further difference in freezing and transfer. That is a defensible distinction. Adding it deliberately broadens the question to care strategies with different horizons. The review's default fixed method still applies at I² = 27.9% under its 50% rule. Our alternative uses MH-centred Q, a DerSimonian–Laird variance and normal intervals. All scenarios are dependent sensitivities. The crossing of 1 is fragile and supplies no corrected dose estimate or proof of equivalence. We have no evidence of selective intent.

## What reached guidance?

The [ESHRE 2025 update](https://doi.org/10.1093/humrep/deag018) explicitly abandons the mild category, citing difficulty mapping intent to dose, heterogeneous protocols and sometimes equivalent total doses. It introduces dose comparisons. This is independent evidence of a classification problem. We have no direct causal link from this review to the guideline decision.

The [disputed abstract](birth_links.md) prompted the search. The review itself identifies Zhang by citation, so this calculation does not depend on confirming its NCT mapping. The frozen registry audit remains unchanged.

[Source checks](ivf_sources.md) show that the figure uses first-cycle data for Oudshoorn. Its denominator excludes two randomised women.
