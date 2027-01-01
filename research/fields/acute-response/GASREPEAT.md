# How did a combined gastric cancer test become two top-ranked biomarkers?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FGASREPEAT.md). Please use public evidence only.

[Li et al.](https://pubmed.ncbi.nlm.nih.gov/29098316/) report an AUC of 0.966, sensitivity of 95.5% and specificity of 95.7% for combined use. [Bahramirad et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13097200/#T1) give the two RNAs separate places at the top of the gastric cancer list. Their abstract singles out hsa_circ_0001017. **The high combined score cannot tell us how well either marker works alone.** A second input can supply all the information the first lacks.

[Appendix A1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13097200/#AT1) gives both markers the same AUC and identical counts. [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13097200/#F2) plots both entries. Two more pairs repeat the same tissue test under the same study name.

| Primary report | Appendix rows | Forest positions from top | Sensitivity and specificity with 95% intervals, % |
|---|---|---|---|
| [Li, 0001017 and 0061276](https://pubmed.ncbi.nlm.nih.gov/29098316/) | 59, 60 | 9, 10 | 95 (90–98), 96 (91–99) |
| [Geng, 0005556 tissue](https://pmc.ncbi.nlm.nih.gov/articles/PMC7412919/) | 4, 53 | 23, 53 | 56 (46–65), 72 (63–80) |
| [Xu, 0007766 tissue](https://pmc.ncbi.nlm.nih.gov/articles/PMC7359391/) | 27, 42 | 32, 40 | 53 (34–72), 83 (65–94) |

The [checker](gasrepeat.py) matches all 65 sensitivity and 65 specificity estimates to the printed counts within half a percentage point. For the three pairs it also reproduces the displayed exact binomial limits. Identical entries can trade places. The source for Li is the abstract cited as reference 19. Separate single-marker validation would require its own results. Li's appendix counts give 115/121 and 116/121, close to but different from the primary percentages. Geng's tissue percentages also differ slightly. Geng's plasma result stays in all fits because it measures a different specimen despite sharing the tissue AUC.

## How much does it matter?

Using the [same bivariate binomial model](girows.py) with the printed counts gives the review's rounded 71% sensitivity and 75% specificity.

| Entries retained | Sensitivity | Specificity |
|---|---:|---:|
| All 65 | 70.74% | 75.28% |
| One copy each for Geng and Xu, 63 | 71.19% | 75.20% |
| One Li result only, leaving the others unchanged, 64 | 70.10% | 74.70% |
| One per pair, 62 | 70.54% | 74.60% |

Removing the two weaker tissue repeats partly offsets removing the strong Li repeat. The net change is under one percentage point on both axes. **The individual marker claim is more vulnerable than the pooled average.** Even counting the joint test once cannot supply the missing individual estimates.

This is a reconstruction with each row treated as independent. We cannot see the authors' analysis file. Six rows already fail sample-size checks in [the wider audit](GIROWS.md). Shared cohorts, paired tissue and heterogeneous specimens remain, so 62 entries do not establish 62 independent studies or clinical screening accuracy. Increasing quadrature order from 32 to 56 changed the full and three-removal estimates by less than 0.000001. The checker records the figure transcription and PDF hash. The companion module pins the XML.
