# An impossible standard deviation in four NICE plots

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRECINICE.md). Please use public evidence only.

The archived [NICE Appendix 19c, page 154](https://www.nice.org.uk/guidance/ng222/evidence/full-guidance-appendix-19c-pdf-8777998552#page=154) lists 136 escitalopram patients in Khan 2007 with mean change −18 and **SD 94**. Pages 171, 185 and 198 reuse the same entry. The printed standardized effect of −0.03 is consistent with using 94 in the calculation. These are four appearances of one problem. We did not find this value in the [current Khan extraction](KHAN_CHECK.md).

## What is impossible?

The [MADRS](https://www.apa.org/depression-guideline/montgomery-asberg-scale.pdf) has ten items scored 0–6. Changes therefore lie between −60 and 60. With 136 paired observations the sum of squared changes cannot exceed 136 × 3600. Subtracting 136 times the squared mean can only reduce that sum. Dividing by 135 and taking the square root gives an upper bound of 60.222 for the sample SD. Even a value rounded to 94 is impossible as an ordinary sample SD of these changes.

[Lean 4.34.1 proof](MadrsSpread.lean) checks the raw sum bound and the strict comparison with the squared lower rounding threshold 93.5 for every such list of integer pairs. The centring identity and the interpretation of the source as an ordinary sample SD are external to that proof. Across pages 144–198 the [script](recinice.py) parsed 177 pairs of continuous summaries, counting repeated plots. The next largest SD was 11.05.

[Japanese regulatory dossier, page 44, table 2.7.6.8.21-4](https://www.pmda.go.jp/drugs/2011/P201100076/79000500_22300AMX00517_K136_1.pdf#page=44) gives the same group sizes and mean changes with standard errors of 0.8 and 0.9. If 0.8 is a conventional standard error rounded to one decimal, the implied SD lies around 8.75–9.91. A lost decimal point is plausible. The original unrounded SD is unknown.

| Standardized mean difference (95% interval) | Printed inputs | Illustrative SD 9.4 |
|---|---:|---:|
| Escitalopram versus duloxetine, two trials, p. 171 | +0.029 (−0.109 to +0.167) | −0.063 (−0.326 to +0.200) |
| Escitalopram versus other antidepressants, 19 comparisons, p. 154 | −0.070 (−0.125 to −0.015) | −0.079 (−0.134 to −0.024) |

Negative favours escitalopram. The script reproduces the printed pooled results and Q with Hedges' g, inverse-variance weighting and the plots' respective random and fixed effects. The two-trial estimate changes sign across the substitution, with both intervals spanning zero. Its Q increases from 0.34 to 3.22. The larger analysis moves little. There is no demonstration of a changed recommendation.

## Did the earlier sample-size pattern recur?

We screened all 11 placebo and 20 active comparisons in the first subgroups on pages 144 and 151 against [NICE B1](https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871). The manual crosswalk uses study labels, aliases, comparator and arm sizes before comparing events. Seven did not align because of absent comparators, multiple doses or different totals. Montgomery 2002 to Montgomery 2004 is a tentative match by drug pair and arm sizes. Removing it leaves 16 exact agreements in 23.

Of 24 matched contrasts from 20 workbook rows, 16 agreed in both arms after complementing nonresponse. Eight differed across six rows. None of the 24 current event pairs matched any pair of continuous sample sizes in the corresponding archived plots (146–147 or 153–154), even allowing matches to unrelated trials within those plots. This narrow test found no repeat of [Versiani](VERSIANI.md).

## The same trial can enter different reviews differently

Earlier pages 127 and 168 give these response counts after complementing nonresponse and putting escitalopram first.

| Trial | Duloxetine review | Escitalopram review |
|---|---|---|
| Khan | 61/140 vs 52/138 | 92/140 vs 63/138 |
| Nierenberg | 112/274 vs 117/273 | 109/274 vs 113/273 |
| Wade | 69/143 vs 62/151 | 115/144 vs 112/151 |

Khan's first pair exactly matches the Hamilton counts in [GRISELDA](https://doi.org/10.17632/83rthbp8ys.2). This supplies an earlier occurrence of the counts left unresolved in our Khan audit. It does not establish how either review obtained them. [Appendix 17c, pages 140–144 and 166–168](https://www.nice.org.uk/guidance/ng222/evidence/full-guidance-appendix-17c-pdf-243833301#page=140) lists multiple scales. The two reviews also use different continuous outcomes for Khan on pages 126 and 154. Scale, follow-up and missing-data rules must be reconciled before calling a difference an error or pooling repeated reports.
