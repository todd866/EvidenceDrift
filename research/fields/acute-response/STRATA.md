# What disappeared when two trials became one row?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSTRATA.md). Please use public evidence only.

**Correction to the unit of analysis.** The [mirtazapine review, analysis 2.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4158430/) has twelve SSRI comparisons as printed. At least one contains two distinct randomisations. Previous calculations refer to review rows. The 98.6% sponsorship figure describes participants assigned the review's row-level risk labels. It does not count independently appraised protocols. The earlier paired bounds still apply to the printed margins.

## Two protocols, one report

[IQWiG A05-20C v1.1, PDF pp. 120, 146](https://www.iqwig.de/download/a05-20c_abschlussbericht_1-1_bupropion_mirtazapin_und_reboxetin_bei_depressionen.pdf#page=146) identifies parallel double-blind trials, with a joint sample-size calculation for noninferiority on change in HAMD and a common report ([PDF p. 646](https://www.iqwig.de/download/a05-20c_abschlussbericht_1-1_bupropion_mirtazapin_und_reboxetin_bei_depressionen.pdf#page=646)). Binary response was secondary. [Table 92, PDF p. 314](https://www.iqwig.de/download/a05-20c_abschlussbericht_1-1_bupropion_mirtazapin_und_reboxetin_bei_depressionen.pdf#page=314) supplies responders.

| Protocol | Randomised M / F | Analysed M / F | Responders M / F | Response odds ratio using randomised N |
|---|---:|---:|---:|---:|
| 22532, Western Europe | 104 / 105 | 101 / 104 | 61 / 70 | 0.71 |
| 9902, Japan | 101 / 102 | 98 / 99 | 71 / 57 | 1.87 |
| Sum | 205 / 207 | 199 / 203 | 132 / 127 | 1.14 |

M denotes mirtazapine and F fluvoxamine. All four summed counts match the [forest row](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1faf/13500183/c75f5e533cde/nCD006528-CMP-002-02.webp). The [fluvoxamine review, analysis 5.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4171125/) also reports one comparison with 412 participants and the reciprocal estimate 0.88. This is reuse across reviews, with no evidence here of duplicate patients within one review.

[IQWiG already discussed the heterogeneity](https://www.iqwig.de/download/a05-20c_abschlussbericht_1-1_bupropion_mirtazapin_und_reboxetin_bei_depressionen.pdf#page=382). Baseline severity differed. Two protocols cannot isolate a population effect. The common report found no significant region-by-treatment interaction on continuous HAMD change.

## Consequence across all SSRI comparisons

[Recalculation](split.py) keeps the review's randomised denominators and all response counts, treating those outside the analysed set as nonresponders. Only the last review row changes. [Lean](Split.lean) checks the sums and a counterexample showing that the same aggregate can conceal opposing or concordant directions.

| Analysis | Combined row | Separate trials |
|---|---|---|
| Reconstructed random effects, OR (95% CI) | 1.186 (1.008–1.395) | 1.198 (0.990–1.449) |
| Two-sided p | .0400 | .0628 |
| Q (df) | 10.06 (11) | 15.59 (12) |
| Paule–Mandel, normal CI | 1.008–1.395 | 0.984–1.468 |
| Paule–Mandel, HKSJ t interval | 0.996–1.411 | 0.963–1.501 |
| Fixed Mantel–Haenszel CI | 1.013–1.399 | 1.013–1.399 |

Retaining the trial boundaries increases estimated heterogeneity and widens the random-effects interval. The point estimate moves slightly further towards mirtazapine. This challenges how confidently one can claim an acute advantage. No change to clinical guidance established. Separate two-week counts remain unverified.

## A distinct denominator discrepancy

For protocol 003-900, [IQWiG, PDF pp. 147, 159 and 314](https://www.iqwig.de/download/a05-20c_abschlussbericht_1-1_bupropion_mirtazapin_und_reboxetin_bei_depressionen.pdf#page=147) gives 124 randomised to mirtazapine and 126 to sertraline, with 61 and 63 responses in analysis sets of 119 and 124. The mirtazapine review agrees on allocations. The [sertraline review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4163971/) gives the reverse allocation. Its [failure plot](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/baaf/4163971/df5c0df366ec/emss-57594-t0023.jpg) reports 61/124 failures on sertraline and 65/126 on mirtazapine. Subtracting from those denominators recovers exactly the same response counts. Using the IQWiG allocation shifts the two-study OR from 0.944 to 0.971. Both intervals include one.

[IQWiG Table 97](https://www.iqwig.de/download/a05-20c_abschlussbericht_1-1_bupropion_mirtazapin_und_reboxetin_bei_depressionen.pdf#page=330) also reports declining average social functioning in both arms despite falling symptom scores (PDF p. 327). Check scoring against the underlying report before interpretation. Group means cannot establish paired deterioration among responders.

Working note. Independent review pending.
