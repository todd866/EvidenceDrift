# Do social support and capital reinforce each other?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FNIGER.md). Please use public evidence only.

A [Niger village-randomised trial](https://doi.org/10.1038/s41586-022-04647-8) enrolled women already receiving transfers. The 81 control villages continued routine transfers. The remaining villages received savings groups, coaching and business training plus either a capital grant (80 villages), psychosocial support (78), or both (83). Psychosocial support included life skills and community work on aspirations and norms. It did not randomly assign belonging or decision rights.

## A decision the experiment supports

[DIME supplementary table SI.14](https://github.com/dime-worldbank/niger-asp-reprod/blob/064595cb89160f0e702ccf27cf0248d9340fc367/Joint/Output/NER/report_tables/vertical/interim/table_si14.tex) includes 4,175 observations at 18 months. Adding psychosocial support to a programme already offering the core and grant gave the following reported direct contrasts. Higher scores are favourable. Use the direct contrasts because the printed arm estimates round separately.

| Outcome | Increment | Standard error | Reported p |
|---|---:|---:|---:|
| Mental health index | 0.10 SD | 0.04 | .007 |
| Less depression (0–70) | 0.58 | 0.43 | .178 |
| Less disability (0–28) | 0.16 | 0.19 | .422 |
| Life satisfaction (1–10) | 0.25 | 0.08 | .003 |
| Inner peace (1–10) | 0.13 | 0.08 | .092 |
| Self-reported mental health | 0.02 | 0.04 | .563 |

The depression estimate is about 0.051 control SD (0.58/11.35). In contrast, the **whole** package versus routine transfers improves that score by 2.06 points, about 0.18 control SD. Substituting the whole-package estimate for the incremental effect would credit psychosocial support with a comparison that also changes capital and group infrastructure. The individual p-values do not test differences between components. No new adjustment for multiple comparisons is applied here.

## A question more observations in the same arms cannot settle

The authors acknowledge the missing core-only arm. Let B denote its unknown index gain over routine transfers. C, P and F are the corresponding capital, psychosocial and full package gains. The additive interaction is the grant effect with psychosocial support minus its effect without it, or (F − P) − (C − B). Its sign depends on B.

[Extraction](niger.py) checks all six printed package estimates and contrasts for each 18-month example against a compatible set of unrounded values. In SD units one possible triple is C = .153, P = .213, F = .257. These are illustrative, not recovered raw estimates.

| Assumed B | Grant without psychosocial support | Grant with psychosocial support | Interaction |
|---:|---:|---:|---:|
| .050 | .103 | .044 | −.059 |
| .130 | .023 | .044 | +.021 |

Every addition helps in both examples. [Lean](Real.lean) verifies the opposite signs even allowing for rounding of the printed C and F − P. The break-even core gain lies between .10 and .12 SD allowing for that rounding alone. For less depression the corresponding bracket is 1.09–1.11 points. These brackets exclude sampling uncertainty and are not confidence intervals.

The missing comparison matters because the shared infrastructure may itself change social relationships. A core-only arm would identify average additive interaction on this scale. Establishing whether changed agency mediates the effect would require further evidence. The audit used the public aggregate output and did not refit individual records.

[What can a four-arm Kenyan trial identify?](KENYA.md)
