# WHO's main text incorporated a correction that its evidence table only partly reflects

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fwho_version.md). Please use public evidence only.

For letrozole versus metformin in anovulatory infertility associated with polycystic ovary syndrome, the [WHO guideline](https://www.ncbi.nlm.nih.gov/books/NBK620409/) cites Wang et al. and the [2022 BMJ correction](https://www.bmj.com/content/379/bmj.o2436). The correction removed two retracted reports and one non-randomised study. All three point estimates and confidence intervals in the main WHO comparison agree with the corrected review after reversing the direction of comparison. The accompanying [WHO Web Annex D](https://doi.org/10.2471/B09589) gives different figures.

## Which patients contributed to each estimate?

| Outcome | Original review | Corrected review | WHO annex D, printed pp. 9–10 |
|---|---:|---:|---:|
| Entire review | 57 trials, 8,082 women | 54 trials, 7,173 women | — |
| Live birth | 23 trials, 4,206 women | 23 trials, 4,206 women | 57 trials, 8,082 women |
| Miscarriage | 27 trials | 25 trials | 57 trials, 8,082 women |
| Multiple pregnancy | 20 trials | 18 trials | 57 trials, 8,082 women |

The annex's participant and study columns repeat the original review totals for all three outcomes. Neither version supports reading 8,082 as the live-birth network population. That overstates the number by 3,876 (92%). The 4,206 women are in the entire live-birth network across treatments. They are not all direct randomisations between these two drugs. The discrepancy concerns the displayed evidence base. It does not mean the authors calculated the confidence interval with an inflated sample.

## How much does the version matter?

| Outcome | WHO annex OR (95% CI) | WHO main text and corrected OR (95% CI) | Annex → main change in expected events per 1,000 |
|---|---|---|---:|
| Live birth | 1.85 (1.02–3.45) | 1.85 (1.02–3.45) | +116 → +116 |
| Miscarriage | 1.32 (0.54–3.23) | 1.30 (0.54–3.13) | +18 → +17 |
| Multiple pregnancy | 2.08 (0.44–10.00) | 2.22 (0.47–11.11) | +21 → +23 |

The last column applies the two odds ratios to the same assumed metformin risks of 200, 60 and 20 per 1,000 respectively. It gives excess events over those baselines. Both harm intervals cross the null. For multiple pregnancy, the upper absolute bound moves from about 149 to 165 additional events per 1,000. These are conversions using rounded odds ratios, not observed event counts.

The benefit estimate survives the correction. No reversal of the WHO recommendation follows from this audit. The BMJ correction does report losses of statistical significance for **other** contrasts, including multiple pregnancy for letrozole versus clomiphene. The annex's harm values are verified from its own footnotes. The original harm forest plots were not independently matched, so their precise provenance remains open.

## What happened to the fertility cost estimate?

The [main guideline](https://www.who.int/publications/i/item/9789240115774) cites the [cost review](art_cost_source.md) in an access discussion (PDF p. 29, ref 83) and in research priorities for affordability (PDF p. 159, ref 31). Neither passage repeats the disputed upper value. A text search found no exact $18,592 or $18,593 amount in the main PDF or Annex D. This check does not cover other annexes, image-only content or transformed values.

## Verification boundary

The [original article](https://digital.library.adelaide.edu.au/server/api/core/bitstreams/d6d38119-5e76-4c68-84f6-b26c2df85bcc/content), [corrected text](https://pmc.ncbi.nlm.nih.gov/articles/PMC5421445/) and [corrected appendices](https://pmc-oa-opendata.s3.amazonaws.com/PMC5421445.1/wanr035343.ww.pdf) are version-pinned with the two WHO documents. The MF vs LET rows on appendix PDF pages 34, 38 and 40 were read visually. The [checker](who_version.py) binds those transcriptions to the file and page headings, inverts odds ratios with swapped interval endpoints and checks them against guideline PDF page 146. It separately reads the annex footnotes and checks row totals. Numeric replay includes both absolute interval endpoints.

[Checking absolute risks and trial analysis populations in the uterine septum decision table](septum.md)
