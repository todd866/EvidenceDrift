# Does a richer shore explain dense occupation?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fecology%2FCOAST.md). Please use public evidence only.

[PP13B](https://doi.org/10.1016/j.jhevol.2010.07.011) offers a within-cave comparison as the coast shifted. In Table 5 all three dense layers show both sandy and rocky shore exploitation. None of the other 13 does. Every dense layer also lies in the same 1–2 km distance band. That is a positive result for mixed habitat use and a problem for attributing it to habitat diversity.

[Lean](Coast.lean) checks that either rule predicts every dense label. A layer in the band without mixed use, or mixed use outside the band, separates them. Table 3 actually supplies the latter in Truncation Fill. Table 5 gives it no intensity label. The paper's Table 1 also puts it much later than the dense deposits. A prospective test needs contemporary layers with independent measures of residence duration.

## Check the proxies separately

In the transcription, the 16 classified layers have these median densities. The habitat labels describe inferred exploitation. A label of none allows trace shells.

| Habitat | Layers | Fauna | Lithics | Pigment | Shell |
|---|---:|---:|---:|---:|---:|
| Both | 3 | 8182 | 2342 | 75 | 4255 |
| Rocky | 7 | 4174 | 1062 | 90 | 643 |
| None | 6 | 1082.5 | 279.5 | 0 | 24 |

The lithic and shell medians support greater activity in mixed layers. The pigment median does not follow that order. Lower Roof Spall has only 75 lithics per unit volume despite its dense label. Lithics and magnetic susceptibility inform the classification, so agreement with either is partly built in. Sediment accumulation, transport and preservation affect densities. These layers share a site and some share analytic units. They cannot count as independent populations.

Table 3 labels densities with cm³ while the methods on p. 438 and Fig. 6 specify m³. Preserve the printed values. A common positive rescaling of each column leaves both correlations unchanged.

## Is Table 4 reproducible?

[Code](coast_check.py) and all ten comparisons. Using average tied ranks and available pairs in Table 3 gives one of ten Spearman coefficients after rounding. Restricting to complete rows or Table 5 also fails to recover the matrix. All correlations remain positive. For lithics and pigment the published 0.84 becomes 0.671, and for fauna and shell 0.46 becomes 0.647. Neither printed value falls inside the corresponding leave-one-layer-out range.

Pearson gives 0.843 and 0.461 respectively. **All six comparisons among the four find densities match Pearson** at printed precision. Of four comparisons involving magnetic susceptibility only pigment matches. Two susceptibility readings are unavailable. The original worksheet, row selection and statistical command would distinguish a mislabelled analysis from different inputs. The association survives. The reported strengths and significance markings need checking before reuse.

## What did the crossing model test?

[Tools beneath the Wolo Sege ignimbrite](https://doi.org/10.1038/nature08844) place hominins on Flores by about 1.02 million years ago. Successful arrival alone does not distinguish rafting by chance from planned passage.

In the much later [Sahul simulation](https://doi.org/10.1038/s41598-019-42946-9), Fig. 4 compares four days of drift at Site 8. Success is 25.1% across the year and 82.6% in selected conditions without paddling. Even allowing rounding, the difference exceeds a factor of three. Seasonal knowledge could have substantial value here. Test whether a departure rule based on observable conditions works on unseen years. A favourable week selected from model runs says little about what a traveller could predict.

[Supplementary Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6579762/#MOESM2) changes the years in 16 of 17 optimal scenarios and transit duration relative to purposeful travel in eight. Site 1 gives one day despite a stated optimal range of two to seven days. The paper reports 45,000 intentional launches per site. One release of 100 vessels per listed day for at most eight days over 15 years gives at most 12,000. Additional batches or a different schedule could reconcile this. [Lean](Crossing.lean) checks those assumptions. This is a question about simulation accounting. It leaves the route bottlenecks and demographic model to be tested separately.

Two GPT reads compared the key tables. The Sahul question entered the private queue. PP13B has PMID 20934095 and no PMC ID in Europe PMC, so its open discrepancy is recorded here outside the PMC queue. No independent-system confirmation or human review.
