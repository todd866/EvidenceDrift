# What survives when people leave a fluoxetine trial?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPROTOCOL62.md). Please use public evidence only.

In FDA Protocol 62, the apparent advantage of 60 mg over placebo was **1.51 Hamilton points** when the last available score was carried forward and **3.92 points** among those measured at week six. At 20 mg the estimates were much closer. Meanwhile, every allocation of the nine people excluded from the moderate group leaves at least 12 percentage points more early exits on 60 mg than on 20 mg.

## Where the people went

The [FDA statistical review, PDF p. 83](https://digitalcollections.ohsu.edu/record/3293/files/fdadrug_22.pdf#page=83) accounts for 910 enrolments. Of these, 164 received no randomisation number. The sponsor stratified 746 into 381 with mild and 365 with moderate depression. Nine from each stratum missed visit three and were excluded from both safety and efficacy analyses. This yields the 372 and 356 in [tables 1 and 2](https://digitalcollections.ohsu.edu/record/3293/files/fdadrug_22.pdf#page=87). The latter 356 are the denominator in both matching NICE records. The FDA called scores above 19 moderate. The following results concern that stratum only.

| Fixed dose | Left early | Adverse experience involved | Carried-forward improvement (n) | Six-week observed improvement (n) |
|---|---:|---:|---:|---:|
| 20 mg | 38/100 | 8/100 | 9.78 (97) | 13.47 (62) |
| 40 mg | 41/103 | 12/103 | 9.58 (97) | 12.57 (61) |
| 60 mg | 58/105 | 30/105 | 7.20 (103) | 13.11 (46) |
| Placebo | 21/48 | 6/48 | 5.69 (48) | 9.19 (27) |

Sources are FDA [table 4](https://digitalcollections.ohsu.edu/record/3293/files/fdadrug_22.pdf#page=90), [table 17](https://digitalcollections.ohsu.edu/record/3293/files/fdadrug_22.pdf#page=105) and [table 23](https://digitalcollections.ohsu.edu/record/3293/files/fdadrug_22.pdf#page=111). Improvements are reductions in Hamilton totals expressed as positive numbers. Table 4 distinguishes adverse experiences alone from those combined with lack of efficacy. We include both. Table 2 gives 11 at 40 mg where table 4 gives 11 alone plus one joint exit.

## Three different questions

* **Who stayed?** The all-cause dropout gap between 60 and 20 mg is 17.2 percentage points. Allocate the nine excluded people to any arms and allow either outcome for each. The gap ranges from 12.1 to 20.8 points. For exits involving adverse experiences the analogous range is 13.0 to 26.2 points. These are sensitivity bounds for missing records, without sampling uncertainty.
* **How much did symptoms change?** The 20 mg advantage over 60 mg is 2.58 points carried forward and 0.36 among those measured at week six. If the weekly observations are nested within the endpoint sample and the means are simple averages, raising the other 57 high-dose outcomes by an average of 4.66 points of improvement relative to their carried values would erase the 2.58-point gap, holding the 20 mg estimate fixed. This is a tipping point. The actual missing outcomes are unknown. The [FDA reviewer](https://digitalcollections.ohsu.edu/record/3293/files/fdadrug_22.pdf#page=122) discussed differential early withdrawal and uncertainty about dosing.
* **What disappears when doses are pooled?** The 60 mg and 20 mg groups have 27 and eight adverse-only exits, respectively, but 12 and 20 exits for lack of efficacy alone. Counting every exit alike obscures the opposing patterns. Leaving early also limits the time available to leave for another reason. These counts cannot isolate biological mechanisms.

## The same safety data enter two NICE plots

[Our first reconstruction](FLUOTRACE.md) found identical all-cause totals under Study 62b (FDA) and Wernicke 1987 in figure 405. The FDA scan independently matches all four denominators and all four exit counts. [B1](https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871) rows 595 and 652 also match on three of four adverse counts. The 60 mg figures are 30 and 32. The reason for that difference remains unresolved. This is strong evidence of overlapping reports. We have no participant linkage or explicit protocol identifier from the Wernicke paper.

[NICE figure 404, subgroup 76.5.3](https://www.nice.org.uk/guidance/ng222/evidence/b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873#page=125) includes both 50/308 and 52/308 against 6/48 for discontinuation due to side effects. The 22 plotted fluoxetine comparisons give a random-effects risk ratio of **1.40 (95% CI 1.11–1.76)**. Counting the pair once gives **1.41 (1.09–1.81)** using FDA table 4, **1.41 (1.09–1.81)** using table 2 or **1.41 (1.10–1.82)** using the Wernicke row. The excess persists under all three choices. This reconstruction makes no claim about the guideline's network model or a preferred dose.

[Calculation](protocol62.py) uses the [earlier checker](fluotrace.py) and adds the pinned FDA PDF. The source tables and plot were read manually. The code checks the trial arithmetic, both workbook entries, pooled totals, estimate, interval and Q before running sensitivity analyses.
