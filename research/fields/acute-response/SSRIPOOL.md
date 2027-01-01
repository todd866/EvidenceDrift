# What gets left out of a leave-one-out analysis?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSSRIPOOL.md). Please use public evidence only.

[Sun et al.](https://doi.org/10.1093/noajnl/vdaf075) pooled six observational papers on antidepressants and glioblastoma survival. Their main random-effects estimate for death was HR 1.27 (95% CI 0.90–1.79). In [eAppendix 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC12224260.1/vdaf075_suppl_supplementary_appendix.docx), all eleven omissions give intervals above one. **The appendix changes the statistical model and drops individual comparisons. It never removes the entire Swedish cohort.**

## Separate the two choices

We transcribed the log hazard ratios and standard errors from [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12224260.1/vdaf075_fig2.jpg). Edström contributes two drug classes, Seliger three time points and Bi three drugs. Three other papers contribute one row each. Each cell below gives the range of pooled point estimates across deletions and the count of nominal 95% intervals excluding HR 1.

| Model | Drop one row | Drop one paper |
|---|---|---|
| Common effect | 1.35–1.65 · 11/11 | 1.15–1.91 · 6/6 |
| Random effects, REML | 1.16–1.39 · 1/11 | 1.11–1.45 · 0/6 |

The appendix explicitly labels the common-effect model. We matched all eleven point estimates within 0.006. That model gives HR 1.57 (1.44–1.70) with all rows. The main model allows effects to vary across rows. We recovered HR 1.272 (0.904–1.789) and between-row variance 0.2928. **Changing the model alone accounts for most of the apparent difference in robustness.** The appendix cannot establish the robustness of the main model.

The single random-effects exception drops Bi's fluoxetine row while retaining citalopram and escitalopram, giving 1.387 (1.007–1.912). Remove Bi entirely and the interval just crosses one, 1.454 (0.995–2.125). Remove both Swedish rows instead and the estimate falls to 1.106 (0.960–1.274), with variance 0.0165. These are overlapping sensitivity checks. The threshold counts are descriptive and the borderline result depends on interval convention.

## A traceable error with little impact on the main result

[Edström Table 4](https://doi.org/10.1093/nop/npad057) reports adjusted grade 4 non-SSRI HR **3.54 (2.52–4.99)**. Sun's prose gives **3.54 (2.52–4.0)**. The plot gives **3.17 (2.52–4.00)**. The geometric midpoint of the shortened limits is 3.1749 and their implied log standard error is 0.11787, matching the plot. This arithmetic cannot identify where the error entered.

Replacing just that row with the source estimate and a log standard error derived from its limits gives **1.277 (0.901–1.811)** under REML. The main inference survives. The common-effect estimate moves from 1.566 to 1.491.

## An earlier review spotted the shared comparison

[Ge et al.](https://doi.org/10.1093/noajnl/vdae181) explicitly separated the two Swedish estimates because both used the same controls. We reproduced their two reported analyses at 1.16 (0.69–1.93) and 1.18 (0.75–1.85) using DerSimonian–Laird random effects. The [Figure 3C](https://pmc-oa-opendata.s3.amazonaws.com/PMC11582889.1/vdae181_fig3.jpg) grand total of 1.17 (0.85–1.63) is also reproducible by stacking the two analyses. That repeats five rows exactly. The authors discuss the two separate results in the text. The narrower grand total cannot be read as twelve independent estimates.

## How much evidence is independent?

As a sensitivity check, choosing one row from each of Sun's six papers gives 2 × 3 × 3 = 18 possible sets. After the Swedish repair their pooled HRs range from 1.118 to 1.324. All 18 intervals include one. These choices change the drugs and treatment times being compared. None uniquely estimates the effect of starting an antidepressant for a particular patient.

[Reconstruction](ssripool.py) checks four source hashes and uses inverse-variance weights, refitting heterogeneity at each deletion with normal intervals on the log scale. Paper deletion leaves dependence among retained rows. No within-paper covariance or patient linkage was available for this reconstruction. The [registry audit](RISKNORTH.md) explains how the reference group itself changes the question.
