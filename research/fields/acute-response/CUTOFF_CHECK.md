# Did four arms of one depression trial use four remission rules?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCUTOFF_CHECK.md). Please use public evidence only.

No. The [HMAT A study summary, p. 2](https://benmeg.com/archives/rxarchives.org/duloxetine%20%28Cymbalta%29/4091a_online.pdf#page=2) gives a common HAMD-17 endpoint of **seven or less**. In the [2018 antidepressant workbook](https://data.mendeley.com/datasets/83rthbp8ys/2), the remission labels in rows 248–251 end in 8, 9, 10 and 11 in sequence. The underlying counts agree with the trial table.

| Workbook row | Daily treatment | Recorded label | Remitters / analysis set |
|---|---|---|---:|
| 248 | Duloxetine 40 mg | HAMD=<7or8 | 22/90 |
| 249 | Duloxetine 80 mg | HAMD=<7or9 | 23/81 |
| 250 | Placebo | HAMD=<7or10 | 18/89 |
| 251 | Paroxetine 20 mg | HAMD=<7or11 | 31/87 |

We checked [table HMATa.2, PDF sheet 10](https://benmeg.com/archives/rxarchives.org/duloxetine%20%28Cymbalta%29/4091a_online.pdf#page=10) and the parallel [HMAT B summary, sheets 2 and 8](https://benmeg.com/archives/rxarchives.org/duloxetine%20%28Cymbalta%29/4091b_online.pdf#page=8). Both use the same cutoff. All eight remission numerators and analysis denominators match. The four B labels all end in 7or8. The sequence in A resembles a spreadsheet fill series. The release cannot identify its cause. The rendered PDF matters here because text extraction turns the ≤ sign into a letter.

## A consequence in our own analysis

Our [response versus remission screen](TRANSFER.md) required identical labels and timing for a secondary subset. The screen excluded all five eligible cross-drug comparisons in A. In a replay we mapped those four remission cells to the workbook's shared 7or8 category, leaving all counts unchanged. The source cutoff remains seven.

| Comparisons with opposing response and remission rankings | Released labels | After mapping A |
|---|---:|---:|
| Active vs active | 22/106 | 22/108 |
| Active vs placebo | 16/146 | 17/149 |

The added reversal is duloxetine 40 mg versus placebo. Response was 24/91 versus 24/90, while remission was 22/91 versus 18/90. The response difference is under one third of a percentage point. The broader unfiltered analysis is unchanged.

A narrow filter can have a larger effect on one drug comparison. For duloxetine 80 mg minus paroxetine, using randomised denominators, A gives 23/84 minus 31/89 (−7.45 points) and B gives 43/91 minus 31/87 (+11.62 points). Keeping only B gives +11.62 points. Averaging both studies equally gives +2.09. This illustrates a selection effect in a two-study example. We found no evidence that the published network analysis made this exclusion.

## How widespread are the labels?

Across 1,199 rows, four of 522 study IDs have different remission labels within the study. Mao2008 has the 7or8 and 7or9 pair. Claghorn1996 and Smith1990 mix a named category with an unspecified or other category. These are review flags. The [first release](https://data.mendeley.com/datasets/83rthbp8ys/1) and second serve byte-identical workbooks.

Conversely, a consistent label can hide a discrepancy. All 31 rows marked HAMD=<6 belong to 14 studies involving agomelatine. The [Australian regulator, p. 68](https://www.tga.gov.au/sites/default/files/auspar-valdoxan.pdf#page=68) reports a cutoff of six and 32.0% versus 28.4% for the eight-week fluoxetine comparison, matching rows 23–24. [Corruble and colleagues](https://academic.oup.com/ijnp/article/16/10/2219/652957) report seven and 60.9% versus 54.4% at 12 weeks, matching rows 39–40 in percentages alone. Changing every six to seven would introduce an error. The other 12 studies require individual checks.

[Checker](cutoffcheck.py) verifies the workbook and archived PDF hashes, counts and table denominators. It replays the filter alongside [cross.py](cross.py) with openpyxl, pypdf and SciPy. The inequality glyphs and the two agomelatine source comparisons were read separately. No source workbook was edited.
