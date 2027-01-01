# Forty withdrawals, two different allocations

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHMAT_EXITS.md). Please use public evidence only.

In a 353-person duloxetine trial, the [GRISELDA workbook](https://doi.org/10.17632/83rthbp8ys.2) records ten side-effect withdrawals in each arm. The [FDA clinical review, table C-1.F.1](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2004/021427_s000_Cymbalta_Medr_P2.pdf#page=17) gives the same total of 40 but a different split. This reverses two small numerical comparisons and hardly moves the pooled estimate.

## HMAT B, eight-week acute period

| Daily treatment | Randomised | All exits, both sources | Side-effect exits, workbook rows 252–255 | FDA adverse-event exits |
|---|---:|---:|---:|---:|
| Duloxetine 40 mg | 86 | 31 | 10 | 10 |
| Duloxetine 80 mg | 91 | 38 | 10 | 14 |
| Placebo | 89 | 37 | 10 | 8 |
| Paroxetine 20 mg | 87 | 38 | 10 | 8 |

The [sponsor summary, page 4](https://benmeg.com/archives/rxarchives.org/duloxetine%20%28Cymbalta%29/4091b_online.pdf#page=4) reports 40 in total. The [FDA statistical review, table 7](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2004/021427_s000_Cymbalta_Statr.pdf#page=23) also gives the arm percentages. [IQWiG, table 44](https://www.iqwig.de/download/a05-20a_abschlussbericht_snri_bei_patienten_mit_depressionen_v1-1.pdf#page=237) gives 14, 8 and 8 for the three arms it includes. These are separate documents describing the same trial. The equal split is consistent with dividing an aggregate by four. We have no record of how these cells were produced.

Using the FDA split, the 80 mg minus placebo difference changes from −0.25 to +6.40 percentage points. Against paroxetine it changes from −0.51 to +6.19. Neither comparison excludes chance by a two-sided Fisher test (p = .256 and .258 with the FDA counts). The [earlier remission-label issue](CUTOFF_CHECK.md) concerned HMAT A, a separate study.

## How often did the sources agree?

We manually matched 13 duloxetine studies in [IQWiG table 44, printed pages 178–179](https://www.iqwig.de/download/a05-20a_abschlussbericht_snri_bei_patienten_mit_depressionen_v1-1.pdf#page=237) to 35 workbook arms by trial, drug, dose where available and randomised count. We used the acute Nierenberg entry rather than counting its extension again. We did not match Brannan or Brecht, or include the separate relapse-prevention trial. Study suffixes differ between sources for Detke, so denominators matter.

* **24 agreed.** Three further HMAQ B cells are missing in the workbook. IQWiG marks those counts as calculated.
* **Four numerical conflicts have corroborating evidence.** Three are in HMAT B above. The fourth is the placebo arm in HMBH B. The [sponsor, page 3](https://benmeg.com/archives/rxarchives.org/uploads/2/4/4/6/24466638/4689b_online.pdf#page=3) gives 16/128 against 6/139, matching IQWiG and the [FDA percentages](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2004/021427_s000_Cymbalta_Statr.pdf#page=31). Workbook rows 258–259 give 16/128 against 4/139. The two-sided Fisher p-value moves from .0042 to .0240. Both are below .05.
* **Four more are explained by an endpoint choice.** In HMAY B the [sponsor disposition table](https://benmeg.com/archives/rxarchives.org/uploads/2/4/4/6/24466638/4298b_online.pdf#page=10) separates six adverse-event withdrawals from eight participants classified as having completed the acute phase with an adverse event. The workbook matches the six. The [safety table](https://benmeg.com/archives/rxarchives.org/uploads/2/4/4/6/24466638/4298b_online.pdf#page=25) counts 14 and matches IQWiG arm by arm. The six in this comparison are acute-phase counts. The continuation phase has a separate total of six.

## Does it change the wider result?

We retained the same 20 workbook studies with numeric duloxetine and placebo counts, combined duloxetine doses within each study and counted each placebo arm once. Values above one indicate higher odds of adverse-event withdrawal on duloxetine.

| Input | Direct Mantel–Haenszel odds ratio | Equal-study mean excess, pp |
|---|---:|---:|
| Workbook | 2.043 | 4.52 |
| Substitute HMAT B and HMBH B counts | 2.080 | 4.68 |
| Also use the broader HMAY B safety definition | 2.080 | 4.73 |

The two count changes push in opposite directions. This direct sensitivity analysis does not reconstruct the original network model, establish which files its analysts used or estimate an error rate for psychiatry. It shows why a check that reconciles only trial totals will miss an allocation problem.

[Executable comparison](hmatexits.py) verifies hashes, checks source passages and prints the manual crosswalk and estimates. The FDA scans were inspected visually. The code uses a manual transcription of that table. No patient-level records are involved.
