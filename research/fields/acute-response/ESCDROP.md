# The dropout rule does not reproduce the published robustness checks

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FESCDROP.md). Please use public evidence only.

The [2023 escitalopram review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10675869/) reports two sensitivity analyses to show that the acute response advantage over other SSRIs survives excluding trials with high dropout. **Both printed results reproduce from the supplementary plots. Neither trial list follows from applying the stated rule to Table 1 and Figure 2 alone.** The difference changes whether both random-effects intervals exclude equal risk.

| Exclude trials with over 20% dropout in | Published supplement | Apply the rule to Figure 2 | Same replay, Figure 2 fixed-effect method |
|---|---|---|---|
| Both arms | 7 trials, 1,893 people · 0.814 (0.685–0.968) | 10 trials, 2,811 people · 0.872 (0.758–1.003) | 0.867 (0.789–0.953) |
| Either arm | 4 trials, 1,062 people · 0.711 (0.515–0.983) | 7 trials, 1,842 people · 0.823 (0.660–1.027) | 0.819 (0.713–0.941) |

These are risk ratios for failure to respond with 95% intervals. Lower values favour escitalopram throughout. Under the supplement's random-effects method the two-sided p-values move from .020 to .055 and from .039 to .085. This limits the claim of robustness. It does not reverse the estimated direction or invalidate the [primary analysis](ESC4111.md).

## What changed besides dropout?

Starting with the 14 trials in [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10675869/figure/Fig2/), we compared each printed dropout fraction with 1/5 before rounding. We checked the retained rows against [Additional file 1, S12 and S13](https://pmc-oa-opendata.s3.amazonaws.com/PMC10675869.1/12888_2023_5382_MOESM1_ESM.doc).

- **S12 omits Baldwin, Alexopoulos and Ventura.** Baldwin (15/166 and 14/159) and Ventura (19/107 and 15/108) pass both rules. Alexopoulos (28/136 and 25/138) exceeds 20% in one arm only, so passes S12.
- **S13 omits Baldwin, Ventura and Mao.** Mao (15/123 and 17/117) appears in S12 and passes the stricter rule too. Every remaining S13 comparator is citalopram. A result presented for other SSRIs has narrowed to one drug.
- **Ou 2011 changes twice.** Table 1 reports 83/115 and 87/117 responders. Their complements are the 32/115 and 30/117 failures in Figure 2. S12 instead uses 56/64 and 57/64. S13 uses 56/115 and 57/117. Table 1 lists zero dropouts in both arms. We found no explanation in the sensitivity methods for changing these counts.

Restoring Ou alone leaves both published subsets below one at the upper limit (0.950 and 0.989). Adding only the omitted rows while keeping the supplement's Ou counts gives upper limits of 0.9996 and 1.0163. Both changes together give the middle column above. These checks distinguish the effect of changing trial membership from changing the event counts.

Table 1 also assigns Kasper's fluoxetine arm 47/182 withdrawals despite listing 164 participants. That fraction appears in Colonna's citalopram arm. [NICE B1](https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871) row 311 and [the Lancet workbook](https://doi.org/10.17632/83rthbp8ys.2) row 333 both give 42/164. Both fractions exceed 20%, so this ambiguity does not change the filter. Omitting Kasper altogether gives 0.868 (0.732–1.030) for the first replay.

## What did a later clinical review say?

The [2026 review](https://doi.org/10.65801/pcp.3553) cites Yin et al. for fewer adverse-event withdrawals against newer antidepressants. Yin's S11 instead measures people experiencing any treatment-emergent adverse event, with RR 0.97 (0.93–1.01). Experiencing an event and stopping treatment because of it are distinct outcomes. We could not verify the claimed pooled withdrawal comparison in the cited results.

The same narrative cites [Cochrane 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC4164382/) for lower discontinuation against fluoxetine, paroxetine, citalopram and fluvoxamine. Comparison 7 has point estimates below one for the first three but all intervals include one. Its fourth SSRI is sertraline, with OR 1.24 (0.78–1.97). Neither Comparison 7 nor the adverse-effect withdrawal table (Comparison 9) contains a fluvoxamine row.

This is a finding about citation support. We found no evidence in this check that a guideline adopted the disputed figures or that first-line recommendations depend on them. The 2026 review is a narrative review.

The [reconstruction](escdrop.py) uses the [pinned Figure 2 rows and pooling functions](esc4111.py). It reads withdrawal fractions from the XML, checks the manually transcribed supplementary subsets and Ou values against event totals, participant totals, pooled effects, limits and Q, then reruns each change separately. Dropout rates are taken as printed even where study duration differs from the acute response window. An additional eligibility rule or a different time-specific dropout dataset could change the replay. The review's extraction sheet would help resolve this.
