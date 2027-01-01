# How many remitters meet the quality-of-life benchmark?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMIRTGRID.md). Please use public evidence only.

In [Sjögren et al. (2026)](https://doi.org/10.1192/bjo.2026.12002), at least half of 228 symptom remitters reach the paper's quality-of-life benchmark. Under the benchmark in the cited STAR*D paper, **at most 108 of 228 (47.4%)** do. The reported median and distinct marks in [Figure 1, PDF page 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC13276756.1/PMC13276756.1.pdf#page=3) give these bounds without assigning a patient count to the darkness of a dot.

The authors pooled six active-comparator trials from the mirtazapine programme. They excluded 15 of 918 people who had no quality-of-life report. Of the remaining 903, 228 met the Hamilton depression remission criterion of 7 or less. The analysis used last observation carried forward and median imputation for missing items in the score. The figure combines treatments.

## Which definition changed?

The paper uses one standard deviation below the community mean, 78.3 − 11.3 = 67. Its reference 21, [IsHak et al., Table II](https://pmc.ncbi.nlm.nih.gov/articles/PMC4140511/), uses 90% of the same mean, 70.47. Both are possible conventions. They classify some of the same observations differently.

For the first 14 Q-LES-Q items, Sjögren et al. subtract 14 from the raw total and multiply by 100/56. The older paper gives this formula in Table I but describes division by the maximum in its prose. We keep the 2026 transformation fixed and vary only the benchmark. This isolates the effect of the cutoff without assuming how the older analysis was coded.

| Raw total | Transformed score | Distinct plotted positions among remitters |
|---|---:|---:|
| 52 | 67.86 | 5 |
| 53 | 69.64 | 6 |

These 11 positions alone establish at least **11 changes of classification (4.8 percentage points)** if the figure represents the stated observations. Overlapping points could conceal more. Fractional imputed scores could also fall in the interval.

The reported median of 67.9 means at least 114 observations reach 67, and at least 114 are at or below the median. Six distinct positions at 69.64 are above that median and below 70.47. That leaves at most 228 − 114 − 6 = 108 at or above 70.47. The two bounds are separate limits. Subtracting them would understate the minimum number that switch.

## A second boundary within the same figure

The methods assign Hamilton score 14 to mild depression. The results and figure legend assign it to moderate depression. At least 22 distinct quality-of-life positions occur at 14. The choice therefore affects real observations. It does not change the remission group or the overall correlation between continuous scores. The text alone cannot establish which grouping was used in every calculation.

## Why the treatment comparison matters

The authors report a strong pooled association between clinician symptoms and patient-rated quality of life (r = −0.73). In the five trials comparing mirtazapine with SSRIs or an SNRI, the full Hamilton scale favoured mirtazapine by 1.17 points (p = .0442). The six-item scale showed a difference of 0.102 (p = .840), and the quality-of-life difference was −0.112 (p = .891). The authors themselves discuss sleep and appetite contributions. Those symptoms may matter to patients. The results do not establish equivalence or a statistically significant difference between treatment effects on the different scales.

The association asks whether people with fewer symptoms generally report better lives. The treatment comparison asks whether choosing one medicine over another improves those outcomes. A strong answer to the first cannot settle the second.

## How to check the figure

[Code and source hashes](mirtgrid.py) check the PDF axes and require both a curved marker core and a wider outline near each score position. Multiple paths at one position count once. A 0.41 PDF-point tolerance accommodates clipping by lines and shading. A 0.50 tolerance returns the same counts. Tightening to 0.20 leaves 10 switches and 19 positions at Hamilton 14, with the stricter benchmark still admitting at most 109 remitters. The checks use published graphics and summaries. Individual trial records, treatment assignments for these points and the exact number changing category are unavailable here.
