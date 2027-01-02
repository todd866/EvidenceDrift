# How many new gliomas were in the validation set?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHISTOLOGY.md). Please use public evidence only.

**At most one of the 60 unmatched tumour records appears to be a glioma.** The other 59 match 31 primary central nervous system lymphomas and 28 brain metastases. This changes the interpretation of our [earlier recall bound](BRAINLINK.md). Correctly detecting at least 56 of those 60 tumours gives no guarantee that the model detected a previously unseen glioma.

[Andugala et al. (2026), section 3.1 and Table 1](https://doi.org/10.3389/fsysb.2026.1771910) describe 241 validation samples as glioma. The [GSE211692 source design](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE211692) explicitly includes lymphoma and metastatic disease in its 241 intraparenchymal tumours. These are distinct diseases. We checked which profiles from each category also appear in the reconstructed evaluation material.

| Source annotation | Matching evaluation key | No matching evaluation key | Total |
|---|---:|---:|---:|
| Glioma |170|0|170|
| Primary CNS lymphoma |11|31|42|
| Brain metastasis |0|28|28|
| Glioma grade recorded, no brain-series match |0|1|1|
| Total |181|60|241|

## Recover the diagnoses without relying on filenames

For every validation tumour we searched all 580 profiles in [GSE139031](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE139031), comparing 2,550 shared markers. We counted absolute differences above 0.000501, allowing up to 25 per match. For 240 queries exactly one profile qualified. The worst accepted match differed on nine coordinates. The closest runner-up differed on 921. Each selected profile also carried the same assay key. The remaining query differed on at least 2,547 coordinates from every candidate.

All 170 glioma matches and the unlinked record have a glioma grade in GSE211692. The 70 lymphoma and metastasis matches do not. The table uses the dedicated brain series annotations, with no clinical adjudication. The label on the remaining record is inferred from the grade field. A new key does not establish a new donor.

## Hold predictions fixed and change the question

Assume the logistic regression row of Table 8 without SMOTE reports one pooled prediction per record on the reconstructed cohort. The reported recalls imply 237 tumour hits out of 241 and 5,607 control hits out of 5,643. Thus 273 samples were called positive, including 36 controls.

* For detecting the broad tumour group, precision is 237/273 or **86.81%**, as reported.
* For identifying glioma specifically, count the grade-only record as glioma and keep all 5,884 records. At most 171 calls can be correct and at least 167 must be correct because there are only four tumour misses. Precision lies between **61.17% and 62.64%**.

This is a conditional reinterpretation of the same calls. It is not an estimate of clinical predictive value in a screening population. The calculation need not apply to averages across models or folds. A referral for any intracranial malignancy could still be valuable, but this comparison cannot establish glioma-specific performance on new patients.

Two allocations fit exactly the same aggregate recall. Give the model all 181 reused hits. It can hit 56 of the other 59 non-gliomas and miss the single remaining candidate glioma, or hit 55 of the 59 and detect that candidate. In either case it reaches 237. The published aggregate cannot distinguish those outcomes.

[Lean 4.36](Histology.lean) verifies the count bounds and both witnesses conditional on these totals. [Python replay](histology.py) uses the seven [inputs in the earlier audit](BRAINLINK.md) in the same order. It verifies hashes, reconstructs Table 1, searches all 139,780 profile pairs and checks Table 8 rounding. Original prediction logs and a row manifest would allow direct verification of the paper's allocation. No inference about intent follows.
