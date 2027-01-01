# A retracted trial in four NICE depression plots

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FFLUOTRACE.md). Please use public evidence only.

PLOS ONE [retracted HOMDEP-MENOP on 23 April 2020](https://doi.org/10.1371/journal.pone.0232415) over design and reporting concerns, including questions about fluoxetine dosing and duration. The June 2022 [NICE evidence review B, p. 198](https://www.nice.org.uk/guidance/ng222/evidence/b-treatment-of-a-new-episode-of-depression-pdf-11131004415#page=198) lists the article as Macias-Cortes 2015. NICE excluded the homeopathy arm but retained fluoxetine and placebo. Those 89 participants enter four comparisons. They are the same trial across different outcomes.

**Removing the trial shrinks the estimated fluoxetine symptom benefit by 21% relative to its original magnitude.** The absolute change is 0.046 standard deviations. The wider SSRI estimate moves by just 0.011. Both still favour treatment. These calculations concern the pairwise plots. We have not established any change to a clinical recommendation.

## Recalculated estimates and 95% intervals

| NICE B3 plot, more severe depression vs placebo | Reconstructed | Without HOMDEP |
|---|---:|---:|
| [400, SSRI symptom endpoint](https://www.nice.org.uk/guidance/ng222/evidence/b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873#page=121) | −0.226 (−0.289 to −0.163) | −0.214 (−0.271 to −0.158) |
| 400, fluoxetine subgroup | −0.218 (−0.355 to −0.082) | −0.172 (−0.277 to −0.067) |
| [402, fluoxetine remission](https://www.nice.org.uk/guidance/ng222/evidence/b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873#page=123) | 1.236 (1.068–1.432) | 1.226 (1.061–1.417) |
| [403, fluoxetine response](https://www.nice.org.uk/guidance/ng222/evidence/b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873#page=124) | 1.291 (1.155–1.445) | 1.269 (1.143–1.410) |
| [405, fluoxetine discontinuation](https://www.nice.org.uk/guidance/ng222/evidence/b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873#page=126) | 0.908 (0.824–1.000) | 0.906 (0.821–1.000) |

Symptom effects are standardised mean differences. Other entries are risk ratios. The smaller fluoxetine effect after exclusion is also more precise. Between-study disagreement falls from Q = 22.44 on 11 degrees of freedom to 12.75 on 10.

## Two labels for the same four sets of counts

Figure 405 gives both Study 62b (FDA) and Wernicke 1987 a fluoxetine total of 137 discontinuations among 308 and a placebo total of 21 among 48. [B1, Primary endpoint outcomes](https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871) rows 595 and 652 also match **before pooling** at 38/100, 41/103, 58/105 and 21/48. The records differ on adverse-event discontinuations in the third arm (30 vs 32). Overlap is plausible. Participant identity remains unconfirmed.

| Fluoxetine discontinuation scenario | Risk ratio | Upper 95% limit | Two-sided p |
|---|---:|---:|---:|
| As plotted | 0.90777 | 0.99971 | 0.04932 |
| Remove HOMDEP only | 0.90591 | 1.00016 | 0.05036 |
| Count the matching pair once | 0.90094 | 0.99733 | 0.04427 |
| Both changes | 0.89883 | 0.99766 | 0.04508 |

The apparent threshold crossing says little about the importance of HOMDEP. Omitting 14 of the 25 rows one at a time gives p ≥ 0.05. The published upper limit rounds to 1.00 either way. All-cause discontinuation also mixes perceived benefit, tolerability and other reasons for leaving.

## How we found the pair

The [previous dropout error](MORAD13.md) prompted a scan of 676 B1 records (1,541 arms). Of 852 arms with numeric completers and at least one remission or response count, 24 in 17 of 368 eligible records had more events than completers. This can arise legitimately with last observation carried forward, explicitly mentioned in row 79. The screen does not establish a second percentage conversion error.

Among 562 records with integer randomisation and discontinuation counts in every arm, three pairs matched exactly on the unordered collection of treatment labels, arm sizes and discontinuations. Besides 595/652, rows 197/326 share SCT-MD-16 via B1 study characteristics and the [Cipriani review dataset](https://doi.org/10.17632/83rthbp8ys.2). That dataset also groups names corresponding to rows 220/553 under MY1021/BRC. These links alone do not show double weighting. Only the 595/652 pair is tested here in a common forest plot.

[Reconstruction and checks](fluotrace.py) pin the workbooks and PDFs. Aggregate inputs were transcribed manually from the plots. The script checks group totals, pooled estimates, intervals and Q against the printed values. It recomputes random effects after each deletion using DerSimonian–Laird variance, Hedges-adjusted standardised differences or log risks with Mantel–Haenszel centring for Q and a half-cell correction for a zero event. Extra decimals describe the reconstruction, not additional clinical precision. No inference about intent, extraction date or prior discovery follows.
