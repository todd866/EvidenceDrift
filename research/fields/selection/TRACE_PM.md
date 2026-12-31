# Did the inconsistent Nairobi counts propagate?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FTRACE_PM.md). Please use public evidence only.

The [World Psychiatry review](https://doi.org/10.1002/wps.21129) provides an unusually traceable route from [Nairobi Table 3](https://doi.org/10.1371/journal.pmed.1002371.t003) through its [extraction workbook](https://osf.io/download/ta9p2/) to [supplement Figure SM3, page 20](https://osf.io/download/qv59a/). The [original discrepancy](NAIROBI.md) concerns numbers above a threshold. This review pooled continuous general distress at follow-up.

Workbook row 29 records **post-treatment** binary morbidity counts of 60/168 and 102/175, matching Table 3. Those are a different visit from the disputed three-month values. Row 20 records three-month group means of 8.7 and 11.0, precision entries of 7.74 and 7.80 and arm sizes 209 and 212. Treating these entries as SDs gives a standardised endpoint difference of −0.296, reproducing the figure to two decimals. The trial's 0.57 refers to improvement from baseline with the opposite sign convention. Switching sign alone cannot make an endpoint comparison and change comparison interchangeable.

| Three-month outcome | Workbook row | Reconstructed endpoint d | Figure SM3 |
|---|---:|---:|---:|
| General distress | 20 | −0.296 | −0.30 |
| Function | 21 | −0.111 | −0.11 |
| PTSD symptoms | 22 | −0.098 | −0.10 |
| Personally identified problems | 23 | −0.298 | −0.30 |

[Reconstruction](trace_pm.py) uses pooled SDs and the archived extraction values. It does not establish how well the SDs represent observed variation. Modelled means and randomised arm sizes must not be read as 421 observed follow-ups.

## A spreadsheet trap

The workbook stores 95 entries in outcome mean or precision columns as dates across six study labels. DE20 stores 8 July 2022 with a day.month display that reads 8.7. The [check](trace_pm.py) compares all 13 such Nairobi cells to the original trial. Each displayed number agrees. Date types could break automated imports. There is no evidence here that they corrupted Nairobi's pooled contribution. [Further checks](DATES.md) reconcile 15 more entries and flag a scale issue in the remaining study. A generic day/month conversion could lose decimal zeros.

## How dependent is the result on Nairobi?

The published nine-study general distress summary is −0.44 (95% interval −0.63 to −0.25). We transcribed the nine estimates and limits from SM3 and used a separate univariate random-effects model, recovering approximate standard errors from interval widths, fitting variance by restricted maximum likelihood and using normal intervals. It is a sensitivity check on rounded data, not a reproduction of the authors' multilevel analysis.

* All nine studies give −0.466 (−0.648 to −0.283).
* Omitting Nairobi gives −0.498 (−0.703 to −0.292).
* Across all nine single-study omissions, estimates span −0.525 to −0.392 and all upper interval limits remain below zero.

The Nairobi discrepancy does not explain this review's general distress result. This conclusion concerns one outcome and visit in one synthesis. It does not resolve which categorical counts are correct, prove that no other review used them, or establish a change in guidance.
