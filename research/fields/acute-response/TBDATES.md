# Did the breast cancer questionnaires describe the same day?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTBDATES.md). Please use public evidence only.

**Four of ten people improved on all three measures together even when we required both forms to carry the same date.** The more detailed picture depends on how we pair visits. Of 39 follow-ups with improvement on one measure and deterioration on another, 25 survived the date check.

[Strange Models on 27 December 2026](https://strangemodels.com/five-cancer-papers/) flagged a survival question in [TBCRC049](https://doi.org/10.1038/s43018-026-01120-7). This is a separate check of our [reconstruction of joint outcomes](TBSTATE.md). The paper reports separate best changes. We asked how much a reader could infer about the patient's condition at one time. The Methods describe quality of life every other cycle and symptoms every cycle.

## Follow each spreadsheet formula

In the [public archive](https://pmc-oa-opendata.s3.amazonaws.com/PMC13035468.1/43018_2026_1120_MOESM3_ESM.zip), workbook 5A has 124 rows with five numeric answers. Of these, 122 have dates and 122 feed the quality-of-life table. Only 120 belong to both sets. Selecting dated rows alone would introduce two substitutions. Expanding shared Excel formulas and recomputing every referenced sum reproduces **all 122 totals**, each from a distinct row. The workbook alone does not explain the two unused rows.

Using the full record key and cycle label, 99 totals link to symptom forms in 5B. In 81 pairs the dates agree, 14 differ and four lack at least one date. In eight of the 14 disagreements the quality-of-life date occurs on another symptom form for that person. Dates can repeat, so we did not reassign forms. Different dates can legitimately fall within a single cycle.

## Which conclusions depend on timing?

Exclude one incomplete symptom form. Require cycle 1 and follow-up. All ten eligible people retain their baseline and at least one follow-up under either rule. Higher LASA, fewer symptoms by summed severity and less interference count as improvement. Any strict change counts.

| Quantity | Same cycle | Also same date | Range across all subsets of uncertain visits |
|---|---:|---:|---:|
| Follow-ups | 71 | 53 | 53–71 |
| Improved on all three, visits | 20 | 19 | 19–20 |
| Improved on all three at least once, people | 4 | 4 | 4 |
| All three personal follow-up bests together, people | 2 | 2 | 2–3 |
| Mixed improvement and deterioration, visits | 39 | 25 | 25–39 |
| Distinct undominated follow-up states summed over people | 26 | 21 | 20–28 |

The last two columns show why checking only two extreme inclusion rules can miss sensitivity. Dropping a visit can expose a previously dominated state. A state is dominated when another follow-up for that person is at least as good on every measure and better on at least one. With selective inclusion we can get **more** undominated states than with all visits, or **fewer** than with the strict rule.

The [checker](tbdates.py) imports the [original extraction](tbstate.py). It holds 53 follow-ups fixed and enumerates every subset of the other 18 within each person. Summing individual minima and maxima gives exact bounds for each count across 262,144 inclusion patterns because selections are independent across people. Different bounds may require different selections. These are sensitivity bounds, not probabilities. They allow exclusion only, without relabelling cycles or filling in missing visits.

Even a shared date cannot guarantee identical recall periods. The four people with improvement tell us little about duration, clinical importance or what would have happened without treatment in this single-arm study.
