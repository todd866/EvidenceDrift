# When a guideline says route makes no difference

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcfas.md). Please use public evidence only.

The [Canadian Fertility and Andrology Society guideline](https://cfas.ca/_Library/Clinical_Practice_Guidance_Documents_/FET_RBMO.pdf#page=9) pools three trials also used by the [network review](birth.md). This is an independent synthesis of overlapping evidence. No reliance on that network ranking has been established.

The guideline's discussion says there is insufficient evidence to recommend a route. Statement 5 goes further and says route “does not impact live birth rate or pregnancy loss”. The table grades the evidence low. This audit covers live birth only, specifically vaginal versus intramuscular (IM) progesterone in artificial frozen embryo transfer.

## What the guideline actually computed

Figure 5a has a sound directional key. Higher ratios favour vaginal treatment. Below are the manually transcribed inputs from PDF page 9, SHA-256 e99f6882e2f2b75784a84a7b2ccf2718278cf0e1d11d982b1397928b0e8585d3. Each pair gives vaginal then IM live births over participants or cycles.

| Trial | Guideline | Alternate analysis | Why they differ |
|---|---|---|---|
| [Devine](https://pubmed.ncbi.nlm.nih.gov/33992421/) | 60/231, 185/421 | 63/231, 186/421 | [Another review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10293378/) gives counts compatible with 27% and 44% in the abstract. 60/231 rounds to 26%. Source of disagreement unresolved. |
| [Pabuccu](https://pubmed.ncbi.nlm.nih.gov/36153226/) | 21/55, 19/54 | 21/55, 19/44 | The [conference report](https://academic.oup.com/humrep/article/37/Supplement_1/deac105.052/6620407) distinguishes 163 randomised from 151 completing follow-up. Figure 5b adds 54 oral participants to the 109 in 5a. The journal abstract gives 52, 55 and 44, summing to 151. |
| [Wang](https://pmc.ncbi.nlm.nih.gov/articles/PMC4519178/) | 235/750, 230/750 | 235/721, 230/726 | Randomised versus analysed cycles. Both groups also received dydrogesterone. |

The pilot's odds ratio moves from 1.14 to 0.81 under the smaller IM denominator. This is a population choice with potential selection bias either way. With denominator 54, two extra IM live births suffice to switch direction. We do not know that these outcomes occurred.

[Replay](cfas.py) uses a Mantel–Haenszel centre for Q, DerSimonian–Laird variance, inverse-variance random effects and a Wald interval. It recovers OR **0.78 (0.41–1.48)**, Q 16.29, I² 88%, between-study variance 0.26 and all three weights to published precision. The alternate rows give **0.74 (0.40–1.34)**. Neither establishes equivalence. Even to contain the printed 95% interval, a reciprocal band would need an upper limit of at least 2.44 at hundredth precision. This diagnostic imposes no clinical equivalence margin.

## The classification changes the question

Using Figure 5a, the micronised vaginal regimen in Devine gives OR 0.45 (0.31–0.64). The two vaginal gel trials pooled separately give 1.04 (0.84–1.28). Their ratio of odds ratios is 0.43 (0.29–0.65), or 0.46 (0.31–0.69) with the alternate inputs. This exploratory comparison uses independent log estimates and plug-in variances. It was selected after inspecting the studies.

One trial supplies the entire non-gel category. Any fitted difference attributed to preparation can be moved to a Devine-specific effect without changing the observations. Dose, background treatment, population and study conduct are competing explanations. [Lean](Cfas.lean) proves this ambiguity for an additive model on an integer scale, plus the denominator threshold and interval arithmetic. A useful new study would randomise formulations within the same protocol and retain follow-up by assigned group.

## What missing outcomes could change

Keep the randomised denominators in the last two rows. Allow 0–10 additional IM events in the pilot, 0–29 vaginal and 0–24 IM events in Wang, and either Devine extraction. These are conditional bounds, including implausible extremes if some cycles never proceeded. No claim is made that every exclusion was lost to follow-up.

Across 16,500 combinations, pooled ORs span 0.616–0.857. Every 95% interval includes one. I² remains 78–92%. The exploratory ratio stays below one as a point estimate, while some intervals cross one. Scenarios are dependent and unweighted.

The reproducible defect is the jump from an inconclusive average to a categorical statement. The evidence supports leaving the preferred route unresolved. It cannot establish interchangeability of the specific regimens or show that any clinician changed practice.
