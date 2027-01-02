# Which prostate cancers fell by more than half?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FEAU26.md). Please use public evidence only.

The [European Association of Urology’s March 2026 prostate cancer guideline, page 26](https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-EANM-ESTRO-ESUR-ISUP-SIOG-Guidelines-on-Prostate-Cancer-2026_2026-06-26-075609_mnhn.pdf#page=26) says the MRI pathway “omitted more than half of csPCa”. The [diagnostic evaluation chapter](https://uroweb.org/guidelines/prostate-cancer/chapter/diagnostic-evaluation) uses csPCa for clinically significant prostate cancer. **The cited trial reports that reduction for clinically insignificant diagnoses.**

Reference 174 on page 178 is the [four-year GÖTEBORG-2 report](https://doi.org/10.1056/NEJMoa2406050). Relative risks compare detection under MRI-targeted and systematic screening strategies.

| Trial outcome | Relative risk | 95% interval | Point estimate of relative reduction |
|---|---:|---:|---:|
| Clinically insignificant, grade group 1 | 0.43 | 0.32–0.57 | 57% |
| Clinically significant, grade group 2 or higher | 0.84 | 0.66–1.07 | 16% |

The difference changes the meaning of the risk communicated to readers. These are detection rates under screening policies. They do not measure the fraction of all underlying cancers missed. A wording error is sufficient to explain the discrepancy. We have no evidence that the recommendation or clinical outcomes changed because of it.

## Two denominator discrepancies in Table 5.5

On [page 40](https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-EANM-ESTRO-ESUR-ISUP-SIOG-Guidelines-on-Prostate-Cancer-2026_2026-06-26-075609_mnhn.pdf#page=40), the PI-RADS 4–5 intermediate-low PSA density cell prints 54% alongside 144/286. That fraction is 50.35%. The four denominators in the row add to 1,124 against a stated 1,106. The column total independently implies **268**. The [source table](https://pmc-oa-opendata.s3.amazonaws.com/PMC7894174.1/BJU-127-175-g002.jpg) in [Schoots and Padhani](https://doi.org/10.1111/bju.15277) gives 144/268, consistent with 54%. The source and guideline also both give 678 in the low-density header while the component counts add to 674, as in the bottom row. Correcting the denominators preserves the displayed risk categories.

## How many patients change decisions?

The matrix retains enough detail to reconstruct a comparison that whole-pathway sensitivity hides. Apply the three policies from Table 1 of [Rajendran et al.](https://doi.org/10.1093/bjr/tqad027), reference 384, to both published matrices. All three refer PI-RADS 4–5. MRI alone also refers all PI-RADS 3. The lower threshold adds the highest-density PI-RADS 1–2 group and removes the lowest-density PI-RADS 3 group. The higher threshold refers only the highest-density group among PI-RADS 3 and none below 3. These are the study’s rules. The guideline allows clinical discretion.

| Cohort and policy | Biopsies deferred | Significant cancers selected, overall | Selected within PI-RADS 1–3 |
|---|---:|---:|---:|
| Compiled, MRI | 839 | 728/776 | 41/89 |
| Compiled, lower | 845 | 737/776 | 50/89 |
| Compiled, higher | 1,042 | 702/776 | 15/89 |
| Validation, MRI | 1,113 | 589/623 | 36/70 |
| Validation, lower | 1,119 | 590/623 | 37/70 |
| Validation, higher | 1,292 | 562/623 | 9/70 |

In the validation cohort the lower threshold appears to save six biopsies and select one additional significant cancer. It actually switches eligibility for **146 men**. It adds 70 with nine recorded significant cancers and removes 76 with eight. In the compiled matrix the same six net biopsies saved conceal 68 added and 74 removed, with 12 significant cancers gained and three lost.

Verification is uneven. Of 2,055 validation participants, 897 with PI-RADS 1–3 did not undergo biopsy and were classified negative after a median 33 months of follow-up. That is 68% of the 1,319 men in the branch where these strategies differ. The counts describe recorded outcomes. They do not establish that every unbiopsied man was free of significant disease. The compiled table covers 2,199 records in its four-density layout. No cohorts were pooled here.

[Replay](eaureplay.py) pins the official PDF, primary matrix image and validation XML, checks the live trial abstract by PMID, and reconciles the counts. The source image is manually transcribed. The [branch sensitivity proof](BIOPSYGATE.md) explains the distinction between overall and conditional sensitivity. The [US guideline example](PATHWAY15.md) concerns a different trial report and a different error.
