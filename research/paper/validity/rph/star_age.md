# What happened to the 14-point claim?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fstar_age.md). Please use public evidence only.

The [2021 Indian consensus guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC8656313/) cites the [2017 STAR conference abstract](https://txfertility.com/wp-content/uploads/2019/10/Global-multicenter-randomized-controlled-trial-comparing-single-embryo-transfer-with-embryo-selected-by-preimplantation-genetic-screening-using-next-generation-sequencing-versus-morphologic-assessment.pdf) at reference 15. Its STAR sentence reports a significant 14% gain in ongoing pregnancy at ages 35–40. The figure is an **absolute difference per transfer**. The sentence omits the denominator and the abstract's post hoc qualification. The abstract gives p=.0349, consistent with the guideline's p<.035.

By 2021 the [2019 trial report](https://pubmed.ncbi.nlm.nih.gov/31551155/) also gave the randomised comparison. The [2024 ASRM opinion](https://www.asrm.org/practice-guidance/practice-committee-documents/the-use-of-preimplantation-genetic-testing-for-aneuploidy-a-committee-opinion-2024/) preserves both denominators and the post hoc qualification. [Illumina](https://www.illumina.com/content/dam/illumina-marketing/documents/clinical/rgh/star-one-pager-web.pdf) and [Vitrolife](https://www.vitrolife.com/globalassets/support-documents/scientific-summaries/scientific-summary_the-star-trial_june-2019.pdf) summaries show similar 14% wording alongside the overall null result. These earlier summaries reflect preliminary reporting. Similarity alone cannot establish a copying path or commercial influence. These are selected examples, not a frequency estimate.

| Age and analysis | Testing | Morphology | Difference in points |
|---|---:|---:|---:|
| 35–40, per transfer | 62/122 | 54/145 | +13.58 |
| 35–40, per randomised patient | 62/151 | 55/154 | +5.35 |
| 25–34, per transfer | 75/152 | 89/168 | −3.63 |
| 25–34, per randomised patient | 76/179 | 89/177 | −7.82 |

The older group reached transfer at rates of 80.8% and 94.2%. The randomised comparison includes an additional control event. The trial reports p=.35 for the older randomised comparison. The difference between the two age effects deserves its own test. Using independent binomial variances for an unadjusted risk-difference interaction gives 17.21 points per transfer (two-sided Wald p=.037) and 13.17 points per randomised patient (p=.086). Both analyses are exploratory. The threshold crossing does not establish that the two interactions differ. Only the randomised comparison retains the original allocation groups.

## What can be recovered?

The first row is printed. Subtract it from the overall transfer counts for the third row. The [full report](https://d4z821dl16yci.cloudfront.net/pdf/Munne-2019-FS-STAR-CRT.pdf) gives age-specific intention-to-treat rates rounded to one decimal place. Assume disjoint exhaustive age groups, conventional rounding, and retention of each per-transfer success in its original group. [Lean](StarAge.lean) proves uniqueness of the reconstructed randomised cells under those assumptions. The tested arm's age denominators also occur independently in the embryo results. The reconstructed cells are aggregate deductions, not observed individual records.

Among older patients who would transfer either way, [empirical bounds](selection.md) run from **+0.20 to +33.62 points**. The lower endpoint is only 35/17,429. In a hypothetical sample with one more control success among transfers, it becomes −116/17,429, or −0.67 points. This sensitivity changes the observed transfer margin. It is not a correction to the trial. Sampling error alone makes a sign claim precarious.

[Source checks and analysis](star_age.py) pin the trial PDF and consensus XML, verify numeric passages and follow the guideline's citation to its year. Interpretation of wording and the other documents was checked separately. This trace establishes loss of qualifications in a guideline sentence. Whether it changed an actual recommendation or treatment remains unknown.

[What happens when the recommendation starts at 36?](cutoff.md) compares the actual guidance and tests the age boundary.
