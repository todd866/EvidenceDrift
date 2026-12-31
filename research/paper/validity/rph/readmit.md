# What changes when the comparison cohort changes?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Freadmit.md). Please use public evidence only.

A [prospective fracture cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC5025484/) attributes better outcomes to orthogeriatric co-management. The paper acknowledges the absence of a concurrent control. Its Table 1 says 256, while 130 hip and 135 other fractures give 265, consistent with the abstract. That looks like a digit transposition. The consequential choice is who represents usual care.

Among the Austrian residents with hip fractures, 44 of 130 died within a year. Keep these cases fixed. Two comparison groups cited in the same discussion give different answers to a conventional two-sided Fisher test.

| External comparison | One-year deaths | Crude odds ratio | p |
|---|---:|---:|---:|
| [US long-term residents](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/1881930) | 24,883/52,914 | 0.576 | .0027 |
| [Canadian ambulatory residents](https://doi.org/10.1111/j.1532-5415.2012.04033.x) | 27/60 | 0.625 | .150 |

The point estimates are similar. The significance label changes largely because the second comparator is small. The Canadian denominator includes ten withdrawals, following the reported proportion. The US count uses those with a year of follow-up available. Case mix, eligibility, time and care systems differ. Neither comparison randomised care. These are sensitivity calculations, not reproductions of the authors' exact procedure. A result crossing .05 cannot establish comparator manipulation or disprove a benefit.

## How the cases were found

Separate from the [citation audit](transfer.md), we queried [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/search) with `(TITLE_ABS:trauma OR TITLE_ABS:injured) AND TITLE_ABS:readmission* AND (TITLE_ABS:"trauma center" OR TITLE_ABS:"trauma centre") AND OPEN_ACCESS:Y`. The frozen list contains all 82 results returned. We obtained 81 XML articles from the PMC open data bucket. PMC11007754 was unavailable on the attempted paths. Reference 13 was checked separately.

The [parser](readmit.py) checks a labelled total against two group counts in the same header. It also checks three adjacent count columns when at least four positive rows add and at least 75% agree. This deliberately misses tables with pervasive errors. It drops superscript notes to avoid reading 40 followed by footnote 1 as 401 in [this trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC13549551/).

* Nine papers yielded 14 header checks. One failed, the Austrian study above.
* Fifteen yielded 259 body checks, of which eight differed across five papers. Eighteen unique papers supported either test. The remainder are unassessed.
* The CSV records table/total/group/group/residual for headers, table/body row/total/group/group/residual for body flags and table/zero-based start/checked/exact for coverage. The residual is groups minus total. The pipeline screens structure. Human inspection determines whether groups should add.

| Paper | What the archived table says | Interpretation |
|---|---|---|
| [Pelvic fracture](https://pmc.ncbi.nlm.nih.gov/articles/PMC6862845/) | Table 1, 198 surviving inpatient care versus 44 + 153 | One unexplained case. |
| [Hip fracture and delirium](https://pmc.ncbi.nlm.nih.gov/articles/PMC10274512/) | Table 2, 37 care home discharges versus 10 + 28 | Substituting 27 for 28 would reconcile both the row and the non-delirium column. |
| [ICU discharge](https://pmc.ncbi.nlm.nih.gov/articles/PMC11366269/) | Table 1, morning, evening and night short by 80, 94 and 38 | Non-readmitted cells sum to 4,866 against 5,078. Pearson p = .342 as printed or .346 if each total minus readmissions supplies the other cell. Neither reproduces .25. Both retain the same significance classification. |
| [Wrist fixation](https://pmc.ncbi.nlm.nih.gov/articles/PMC7110736/) | Table 2, 63 plates versus 13 + 51 | 64/88 reproduces 72.7%. A likely total-cell error. |
| [ED discharge](https://pmc.ncbi.nlm.nih.gov/articles/PMC3673816/) | Table 1, 99 discharges versus 26 + 72 and 144 admissions versus 86 + 57 | The [provider association](transfer.md) survives either allocation. |

These are selected reporting discrepancies. The search, XML availability, table layout and agreement filter prevent extrapolation to the field. The screen cannot measure the frequency of incorrect clinical conclusions.
