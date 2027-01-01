# How secure is the genetic link between Goyet and Tianyuan?

> **Working reanalysis · open for review.** AI-assisted comparison of three studies. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Goyet%20affinity). The most useful check would rerun every contrast on matched markers with joint block errors.

[Did burial customs travel with people?](MORTUARY.md)

**The roughly 35,000-year-old Goyet individual in Belgium shares more alleles with Tianyuan in China than Kostenki14 in Russia does.** The direction survives two DNA damage checks. A similar contrast appears with people from the earlier occupation of Bacho Kiro in Bulgaria. Later genetic relationships across Eurasia need not follow simple east–west distances.

This matters because Goyet supplies the largest positive contribution to the eastern adjustment of [our oldest Southwest Asian gradient](HUBADJUST.md). A shared ancestral population contributing to several later groups could produce this pattern without a direct journey from China to Belgium. These comparisons cannot distinguish that history from multiple exchanges, identify a route through the Gulf or measure the proportion of technology that travelled with people.

![The estimated preference for Goyet persists across three filters. Indirect estimates differ more from direct ones in comparisons using fewer markers.](goyet.png)

## What survives the damage checks?

[Yang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6592271/) report D(GoyetQ116-1, X, Tianyuan, outgroup) in [Table S3B](https://ars.els-cdn.com/content/image/1-s2.0-S0960982217311958-mmc4.xlsx). A positive D favours Goyet over X. The table below uses Mbuti as outgroup. Transversions exclude the substitution class most affected by cytosine deamination. The damage filter retains Goyet fragments showing damage typical of ancient DNA, reducing concern about modern contamination.

| Comparator | Sites | Printed D | Z | Markers |
|---|---|---:|---:|---:|
| Kostenki14 | All | .03 | 4.5 | 693,737 |
| | Transversions | .03 | 2.9 | 164,855 |
| | Damage filter | .03 | 3.6 | 208,062 |
| Věstonice16 | All | .02 | 3.1 | 580,818 |
| | Transversions | .02 | 2.3 | 133,118 |
| | Damage filter | .02 | 2.1 | 188,206 |

The printed effect sizes are rounded. The lower Z scores accompany a large loss of markers. Among 16 comparators, 15 have positive Z scores under all three filters with Mbuti. Four exceed 3 throughout. Across five outgroups the count consistently positive ranges from 13 to 15 and the count consistently above 3 from one to six. These comparisons reuse genomes, often the same sites. They cannot be counted as independent replications.

The earlier [Fu et al. Tables S8.1–2](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/FuQ_nature17993-s1.pdf#page=59) compare Goyet with Kostenki14 using different third populations. After orienting the sign toward Goyet, the four combinations of capture or shotgun data and all sites or transversions give Z from 1.7 to 2.9 with Han, 0.8 to 1.9 with Ust’-Ishim and 0 to 2.1 with Oase1. Evidence for the Tianyuan connection alone cannot explain all of the [Ust’-Ishim comparisons](HUBADJUST.md).

## Can a different European comparison recover the same result?

[Posth et al., section 7](https://doi.org/10.1038/s41586-023-05726-0) examine ancestry related to [early Bacho Kiro](BACHO.md) as a possible link. We read their [Supplementary Data 2, sheet P](https://pmc-oa-opendata.s3.amazonaws.com/PMC9977688.1/41586_2023_5726_MOESM4_ESM.xlsx). With Mbuti first, their f₄ statistic compares sharing with Tianyuan or early Bacho Kiro. A positive value for the pair Kostenki14, Goyet favours Goyet. We use f₄ values directly, since the cancellation below does not generally work for D ratios or Z scores.

Let F(A,B) denote that contrast for a fixed reference. On the same markers with the same weights, **F(Kostenki, X) − F(Goyet, X) = F(Kostenki, Goyet)**. The term for X cancels at each site. With different sets of markers the estimates can vary. We calculated the left side for every common X and compared it with the direct result.

| Reference | Direct f₄ | Direct Z | Indirect estimates positive | Both comparisons ≥100,000 markers |
|---|---:|---:|---:|---:|
| Tianyuan | .003395 | 4.254 | 23/25 | 10/10 |
| Early Bacho Kiro | .002711 | 4.385 | 24/26 | 11/11 |

The marker threshold is an illustrative split. Counts give no guarantee of identical marker sets. For Tianyuan the median absolute difference from the direct estimate is .001505 below that threshold and .000277 above it. For early Bacho Kiro it is .001122 and .000237. Across all targets the Spearman correlations of absolute difference with the smaller marker count are −.73 and −.66.

The Tianyuan estimates change sign through LRO and Paglicci133.pmd. The early Bacho Kiro estimates change sign through Brillenhohle.pmd and Paglicci133.pmd. The latter is a different sample from [Paglicci 12](PAGLICCI.md). For Paglicci133.pmd the indirect Tianyuan estimate is −.004380 with only 5,143 and 4,746 markers. The discrepancy exceeds rounding by a wide margin. Sampling variation can produce this without any mistake in the original estimates.

Even above the threshold, ranking targets by F(Kostenki, X) versus F(Goyet, X) reverses 8 of 45 pair orders for Tianyuan and 9 of 55 for early Bacho Kiro. These are point estimates. Small separations may be unresolved. Without joint errors we cannot assign significance to the changes.

## Which Goyet?

The [metadata, sheet G](https://pmc-oa-opendata.s3.amazonaws.com/PMC9977688.1/41586_2023_5726_MOESM3_ESM.xlsx) distinguish GoyetQ116-1 from six younger records labelled GOY at the same locality. Fournol 85 in France, about 28,700 years old, resembles the older Belgian individual in these comparisons. Against Kostenki14, Fournol gives Z = 3.596 with Tianyuan and 5.119 with early Bacho Kiro. Against the older Goyet individual those scores are −0.074 and 1.214. The younger GOY group gives −2.791 and −1.756 against older Goyet. Geographic proximity and continuity of ancestry are separate questions. These two contrasts cannot establish replacement or equivalence.

## Reproduce

Run `sh replay_goyet.sh` here with curl, uv and Lean via elan. The [code](goyet.py) verifies source hashes and reads numerical cells. Sheet P has 106 rows and 105 distinct comparisons. One Tianyuan–Kostenki–Paglicci133.pmd row appears twice, and the corresponding comparison with GoyetQ2 is absent. We count the duplicate once and leave the missing comparison out. The spreadsheet reader warns about an unsupported extension in the Yang workbook. No formatting is used. [Report](goyet.txt) · [tests](test_goyet.py) · [replay](replay_goyet.sh). [Lean](Goyet.lean) checks per-site cancellation and the Paglicci rounding bound only.
