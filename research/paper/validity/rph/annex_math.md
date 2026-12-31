# The right arithmetic can amplify a reversed comparison

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fannex_math.md). Please use public evidence only.

In the [2025 ovarian stimulation evidence summary, table 21a, p.22](https://www.eshre.eu/-/media/sitecore-files/Guidelines/COS/2025/2025_Annex-6_Summary-of-findings-tables_.pdf#page=22), the anticipated risk of ovarian hyperstimulation syndrome (OHSS) with letrozole is 849 per thousand. The no-letrozole column gives 417. The procedure that converts an odds ratio into an absolute risk reproduces this result.

[Evidence tables, p.54](https://www.eshre.eu/-/media/sitecore-files/Guidelines/COS/2025/2025_Annex-8_Evidence-tables_.pdf#page=54) identify the arms. Controls had nine mild cases and one moderate case. Two mild cases occurred in the letrozole arm. The [trial abstract](https://pubmed.ncbi.nlm.nih.gov/31563697/) reports the lower incidence with letrozole.

| Quantity | Value |
|---|---:|
| Control events | 10/24 (417 per thousand) |
| Letrozole events | 2/24 (83 per thousand) |
| Odds ratio, control relative to letrozole | (10 × 22)/(14 × 2) = 7.857 |
| Odds ratio, letrozole relative to control | 7/55 = 0.127 |
| Printed projection using control baseline and control-relative odds | 417 × 7.86 × 1000 / (583 + 417 × 7.86) = 848.99 per thousand |

The table appears to apply the effect in the wrong direction. Applying the reciprocal to the exact baseline returns 2/24. The interval for the published ratio is very wide (1.49–41.30). This is a small pilot, mostly mild events. The 849 is a modelled display, never an observed event rate. We have no evidence this altered care. The live-birth row also warrants review because 375 per thousand under no letrozole matches 9/24 in the intervention arm, versus 8/24 in controls.

[Lean](AnnexProjection.lean) verifies both exact transformations, the rounded printed projection and the cross-product inequality. The source assignments are empirical inputs. Gemini reproduced the counts and odds direction from the evidence table. Its separate summary excerpt cut off before the numerical OHSS row, so its reading does not independently verify the displayed projection. We checked the rendered page and text. Annex 8 SHA256 1fc4b3dccca71a5847395d772b1d438f3dc739fc188285d180843c9c2bab5ced.

## Audit denominator and negative controls

The [extraction](annex_math.py) covers 67 numerical odds ratios and 19 risk ratios on pages 1–44 of the [pinned document](annex_zero.py). The 95 unavailable relative effects are a separate screen. For each numerical row we read both absolute risks and the bounds on the modelled risk and relative effect. Treating printed input numbers as exact gives discrepancies exceeding half a case per thousand for 56 of 258 cells in 37 rows.

Allow each input to vary by half its last printed unit. Invert the OR or RR conversion at the extreme allowed output and ratio values for each of the three cells. Intersect those baseline intervals with each other and the printed baseline interval. **All 86 rows survive** this necessary compatibility test. It cannot establish what rounding convention was used or whether the original effect was correctly estimated. Numeric ledger.

[Selection rule](annex_math_plan.md) frozen at 8b743aa after viewing the numbers and the earlier page 12 case. All 18 numerical rows with ratio intervals excluding one were followed. In the source ledger, 11 point in the same direction as the source, two reverse it (pages 12 and 22), and five lack a sufficiently specific independent match. These counts are conditional on the selected rows and source access. Alignment covers direction only. For example, page 44 uses a generic OHSS label where the dopamine agonist review restricts severity.

[Page 39's hCG comparison](https://www.cochrane.org/evidence/CD009154_luteal-phase-support-assisted-reproduction) agrees with the fixed-effect estimate, 1.76 (1.08–2.86). The review also reports 1.67 (0.90–3.12) with random effects. On page 35 the progesterone route result needs further reconciliation. The review abstract reports 2309 participants and an interval including one. The table prints 2039 and an interval excluding one. An alternative model, subgroup or transcription difference requires checking before assigning an error.

For ingestion the unit of verification is the ordered treatment pair, event, severity, denominator, horizon and model together. Arithmetic alone would pass both known reversals.

[Source follow-up on Figures 4A and 4B](ivf_cycles.md) resolves the clomiphene row and distinguishes repeated events from individual risk.
