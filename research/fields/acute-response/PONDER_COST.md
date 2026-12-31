# What did PoNDER save?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPONDER_COST.md). Please use public evidence only.

[Henderson et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6518383/) evaluated [the same English trial](PONDER_FLOW.md) among women below the six-week screening threshold. Their >99% figure concerns modelled cost-effectiveness at £20,000 per quality-adjusted life year (QALY). It does not estimate the probability that an individual mother benefited.

## Follow the minutes

The resource logs came from health visitors using their own and GP records. Tables 1–3 value 172.7 minutes of usual care at £77/hour and 116.8 minutes of trained care at £79/hour including training overhead. This reproduces £67.85 of the reported £72 unadjusted saving per mother in 2003/04 prices. The rounded total means (£300 and £227) differ by £73. The unadjusted component calculation cannot decompose the adjusted model.

Total recorded contacts average 8.0 versus 6.4. Visit purposes overlap. The adjusted all-visit rate ratio in supplementary Table S3.1 points the other way, 1.336 (0.983–1.815), conditional on variables including visit reason and a treatment by cluster-size interaction. Neither estimate establishes that training works by reducing visits. The number, duration and content of contacts are different quantities.

The practical distinction is between freeing staff time, reducing payroll and shifting work to families. Only the first is directly suggested by these minutes. To distinguish them, link staff rosters and redeployment, unpaid support time, requests that went unanswered and subsequent patient outcomes. The authors' proposed improvement in clinical discrimination between fatigue and depression needs an independent assessment of missed cases.

## Follow the sample

Of 767 usual-care and 1474 intervention women with paired depression scores, 417 and 1042 had complete economic and utility records. The 100 practices fell to 70 represented (23/37 and 47/63). After covariate exclusions the model retained 411 and 1035 women, 53.6% versus 70.2% of the respective paired samples. Selection need not be random. The authors did address missingness.

| Model | Saving | QALY gain | Net monetary benefit at £20,000/QALY |
|---|---:|---:|---:|
| Table 5, complete cases | £82 (£31–133) | 0.002 (−0.001 to 0.004) | £122 |
| S5.1, imputation to 2241 | £47 (£10–85) | 0.003 (0.001 to 0.005) | £107 |

Net values use rounded inputs. The saving falls by 43% with imputation. Both point decisions favour training. An extra uncounted differential of 35.7 trained staff minutes at £79/hour would erase the imputed **cost saving**, leaving the estimated health gain still valued at £60. This is a sensitivity threshold, not an observed omission. The imputation sample still requires paired EPDS observations.

## Two reproducibility problems

The [original supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC6518383.1/S0033291718001940sup001.zip) describes regression group means as estimated marginal means. If computed on a common population with the same weighting as the reported difference, they must subtract. S5.1 gives the following combined estimates.

| Six-week inclusion | Cost from means / printed contrast | QALY from means / printed contrast |
|---|---:|---:|
| EPDS <10 | −£78 / −£95 | .003 / .001 |
| EPDS <13 | −£71 / −£83 | .004 / .002 |
| Multiple imputation, EPDS <12 | −£47 / −£47 | .003 / .003 |

Both alternative thresholds fail for both outcomes and all three intervention columns, 12 of 18 checks. These are dependent entries in one table. The six imputed contrasts pass. The bootstrap rows explicitly report unadjusted means and are excluded. All combined point estimates still favour training. Different covariate distributions, interaction reference values or unadjusted columns could explain the discrepancy. Reproducing it requires the prediction and contrast commands and the target weights.

Separately, the clustering paragraph gives r = −.03 with p = .005 for QALYs versus cluster size in the person-centred arm. Table S4.1 gives 489 women in 22 clusters. With 489 independent observations, the conventional two-sided Pearson test gives p ≈ .508, at least .440 allowing rounding. Using 22 independent cluster observations gives p ≈ .895 at the printed r. S4.1 reports intracluster correlations, a different statistic. A different variance estimator or test could give a different p. The printed pair needs clarification and does not invalidate the economic regression.

[Python](ponder_cost.py) reads the hash-checked archive directly and tests each contrast. [Lean](PonderCost.lean) bounds the combined rounding error on a half-unit grid and the conventional squared test statistic at the maximum rounded magnitude. No patient-level regression was reproduced.

[What changes when a trial counts unpaid care and lost productivity?](POMET.md)
