# Was the first return to hospital compulsory?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FENRICH_ORDER.md). Please use public evidence only.

The [published protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC7478470/) lists the legal status of the **first** psychiatric readmission at 12 months as a secondary outcome. It lists total admissions and time to first return separately. [Trial Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776565/) and [NIHR Table 8, printed p. 24](https://openaccess.city.ac.uk/id/eprint/31899/1/3044414.pdf) give separate counts of voluntary and compulsory admissions across the year. I did not locate the first-return breakdown in either report or the trial supplement. The signed analysis plan and any amendments remain unverified.

The adjusted rate ratios for annual counts are 1.07 (0.77–1.48) for voluntary admissions and 0.88 (0.64–1.22) for involuntary admissions. Neither establishes a shift between types. The second 0.88 here concerns a different outcome from the [mediation estimate](ENRICH_ESTIMAND.md). Among readmitted participants the median total stay was 61 days with peer support and 57 with usual care. Restricting to people who returned can select different populations after randomisation.

## What the reported summaries discard

A person who asks to return and later experiences compulsory admission can have exactly the same annual counts, first return date and total stay as someone whose admissions occur in the opposite order. Legal status itself cannot establish perceived coercion or why help was sought.

[Lean](EnrichOrder.lean) checks the collision and an exact bound for completely classified histories. If A people have only compulsory returns and B have both kinds, every integer from A through A+B is attainable as the number whose first return was compulsory. Only the order for those B people has to change. Neither A nor B is given by the reported medians.

[Python](enrich_order.py) constructs two hypothetical datasets. Both reproduce the published primary event totals, availability counts and quartiles among readmitted people for total, voluntary and involuntary counts, time to first return and total hospital days. The illustrative mix is as follows.

| Arm | Voluntary once | Compulsory once | Once each | Voluntary twice | No return |
|---|---:|---:|---:|---:|---:|
| Peer support |22|50|28|36|151|
| Usual care |50|50|46|0|145|

Only the order within the third column of counts varies. Denominators include everyone with known primary outcome. A person without readmission has no compulsory first return.

| Synthetic ordering | Peer support | Usual care | Difference |
|---|---:|---:|---:|
| Voluntary first for mixed peer histories, compulsory first for mixed controls |50/287|96/291|−15.57 percentage points|
| Reverse |78/287|50/291|+10.00 percentage points|

These differences are illustrative witnesses, not estimates or bounds for ENRICH. The construction places missing type records among non-returners and does not reproduce the adjusted models, full survival curves or actual missingness pattern. The general order argument holds for any mixed history. Swapping its labels leaves each person's counts, times and covariates unchanged, hence also any fitted model using only those quantities. The actual number of mixed histories is unknown.

## What to retain

Report first readmission by randomised arm as no return, voluntary first, compulsory first or status unknown, with deaths and incomplete follow-up accounted for. Preserve episode order and legal-status changes within a stay. Distinguish status on entry from later detention. A patient account of choice, safety and alternatives is a separate record. A protocol-to-results graph should keep episode order, legal classification, observation window and denominator as distinct fields.

[Admission labels and perceived choice in a Karachi inpatient sample](KARACHI_COERCION.md)
