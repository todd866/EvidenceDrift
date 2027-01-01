# Did the postpartum SSRI result survive removal of the high-risk trial?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSCALESWITCH.md). Please use public evidence only.

It depends on which depression scale is carried forward for another trial. In [Brown et al. (2021)](https://pubmed.ncbi.nlm.nih.gov/33580709/), the sensitivity analysis removes Yonkers **and changes the measurements contributed by Appleby**. Removing Yonkers alone from the printed main analysis gives a smaller average benefit with an interval spanning zero.

## Reconstructing the change

[The results text, PDF page 31](https://eprints.whiterose.ac.uk/171272/1/Brown_et_al_2021_Cochrane_Database_of_Systematic_Reviews.pdf#page=31), says the authors chose Edinburgh Postnatal Depression Scale (EPDS) data for Appleby because that trial reported two scales. The numbers tell a different story.

| Appleby input | Fluoxetine mean (SD) | Placebo mean (SD) | Standardised effect |
|---|---:|---:|---:|
| [Main analysis 1.3](https://eprints.whiterose.ac.uk/171272/1/Brown_et_al_2021_Cochrane_Database_of_Systematic_Reviews.pdf#page=71) | 7.19 (6.67) | 7.96 (6.01) | −0.12 |
| [Excluding high risk, 7.3](https://eprints.whiterose.ac.uk/171272/1/Brown_et_al_2021_Cochrane_Database_of_Systematic_Reviews.pdf#page=84) | 9.06 (6.83) | 14.27 (12.48) | −0.51 |

Each row uses 43 and 44 participants. The first matches the means in Hamilton (HAM-D) analysis 1.5, the second those in Edinburgh analysis 1.4. One SD in each comparison differs by 0.01 from its scale-specific plot. The calculations below keep the exact overall-plot values. The review converted geometric means and acknowledged uncertainty in that conversion.

## A second choice changes the weight

[Yonkers et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3073141/) shows 35 per group at baseline and **17 versus 14** at the final visit in weeks seven to eight. The final HAM-D means and SDs are 8.6 (7.5) versus 13.3 (7.7). Analysis 1.3 pairs exactly those summaries with 35 versus 35. Analyses 1.5 and 8.1 also use 35 per arm with those summaries. A full-sample estimate would need its own justification and uncertainty. The final-visit calculation below is a complete-case sensitivity check. It cannot recover outcomes for those who left.

## Change one input at a time

Pooled standardised mean differences with 95% intervals. Negative values favour SSRIs. Bloch and Wisner remain unchanged throughout.

| Appleby | Yonkers 35/35 | Yonkers 17/14 | Yonkers omitted |
|---|---|---|---|
| Hamilton | **−0.302 [−0.552, −0.052]** | −0.245 [−0.517, +0.026] | −0.187 [−0.480, +0.105] |
| Edinburgh | −0.439 [−0.690, −0.188] | −0.407 [−0.680, −0.134] | **−0.374 [−0.669, −0.080]** |

Bold cells reproduce analyses 1.3 and 7.3. Moving horizontally from the first to the last column weakens the estimated benefit on **both** scales. Moving diagonally between the published results makes it appear stronger. The Edinburgh result survives exclusion if the stated choice is applied consistently. Every point estimate favours SSRIs. These are correlated analyses of the same trials and crossing zero does not establish a difference between effects.

There is a separate check without Appleby. [Analysis 8.1](https://eprints.whiterose.ac.uk/171272/1/Brown_et_al_2021_Cochrane_Database_of_Systematic_Reviews.pdf#page=85) gives −0.401 [−0.712, −0.091]. Using the final Yonkers counts yields −0.334 [−0.689, +0.020]. This isolates the denominator issue from the scale choice.

## What can be concluded?

The [review's sensitivity discussion](https://eprints.whiterose.ac.uk/171272/1/Brown_et_al_2021_Cochrane_Database_of_Systematic_Reviews.pdf#page=35) cannot establish robustness of the **printed main estimate** to exclusion alone. This finding concerns acute symptom severity. Response and remission use different inputs. The review already rates the evidence as low certainty. Neither intent nor a treatment recommendation follows. The original extraction sheet, outcome-selection rule and any additional full-sample estimates supplied by trialists would help reconcile the plots.

[Replay code](scaleswitch.py) uses small-sample corrected Hedges g, the RevMan-style variance and inverse-variance random effects with DerSimonian–Laird heterogeneity and normal intervals. Estimated between-study variance is zero in every run. The checker reproduces all three published pooled estimates, interval endpoints and Q statistics to printed precision and optionally checks all ten input rows against layout-preserving PDF text. [PDF pin and matched trial ledger](RISKMATCH.md). The primary trial counts were read manually.
