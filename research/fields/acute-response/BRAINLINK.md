# How independent were the 241 validation tumours?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBRAINLINK.md). Please use public evidence only.

[Andugala et al. (2026), section 3.1 and Table 1](https://doi.org/10.3389/fsysb.2026.1771910) describe an independent external validation cohort. Reconstructing their groups from the specified public deposits, **181 of 241 validation tumour profiles (75.1%) already occur in the evaluation material**. The tumour definition also changes between sources. The reported external result cannot be read as a test on 241 new glioma profiles.

## Reconstruct the groups before fitting anything

We reproduced every class count in Table 1 using public labels. The authors' exact row manifest, folds and prediction files were unavailable to this audit.

| Evaluation series | Glioma entries | Meningioma entries | Control entries |
|---|---:|---:|---:|
| [GSE112264](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE112264) |50|0|0|
| [GSE113486](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE113486) |40|0|100|
| [GSE113740](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE113740) |25|0|10|
| [GSE139031](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE139031) |170|17|157|

These 569 entries have 451 distinct assay keys. We used the SH code and cell position in supplementary filenames, then checked molecular agreement. The 285 glioma entries reduce to 185 keys. In the dedicated brain series those same keys carry 170 glioma, 11 primary CNS lymphoma (PCNSL) and four meningioma labels. The four meningioma keys thus appear on **both sides** of the glioma–meningioma distinction. Their profiles agree within 0.000501 on at least 2,562 of 2,565 coordinates. This establishes conflicting annotations without adjudicating clinical diagnoses.

## Follow those profiles into validation

[GSE211692](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE211692) contains 241 records labelled intraparenchymal brain tumours and 5,643 labelled no cancer. These match the reported group sizes. The tumour category includes all 170 glioma keys and all 11 PCNSL keys above. The four meningioma keys map to a different category outside this validation subset. A missing glioma grade is not evidence of a different diagnosis.

We aligned 2,550 markers via the platform annotation. For each validation key we took its closest same-key evaluation match by number of coordinates differing by more than 0.000501. We retain up to 25 exceptions under the [earlier screen](SERUMLINKS.md).

| Validation group | Shared key | Zero exceptions | At most 25 exceptions |
|---|---:|---:|---:|
| Tumour, n=241 |181|103|181|
| Control, n=5,643 |250|135|249|

All 181 linked tumours had at most six exceptions. One control key failed the molecular check, with 2,509 discrepancies. We do not count that as a confirmed match. The units are deposited measurements. Distinct keys cannot guarantee distinct donors.

## How much of the result could reuse explain?

The logistic regression row in Table 8 without SMOTE reports 98.34% tumour recall, 99.36% control recall and 99.32% accuracy. If these are pooled percentages from one prediction per record, the rounded numbers imply 237 correct tumours and 5,607 correct controls. Even giving the model full credit on every shared key leaves **at least 56/60 correct tumours and 5,357/5,393 correct controls** on the unmatched keys. This calculation would not apply to averaged fold metrics. It does not recover AUC or validate the diagnostic labels.

The independence claim fails under this reconstruction, while the performance numbers still allow strong discrimination on the remaining records. The needed check is a comparison on new, diagnosis-confirmed specimens with assay groups separated across fitting and testing. The overlap alone does not establish intent or quantify inflation.

[Replay](braincheck.py) takes the four evaluation series matrices in table order, the GSE211692 series matrix, its [separate processed matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE211nnn/GSE211692/suppl/GSE211692_processed_data_matrix.txt.gz), then the [GPL21263 annotation](FOURCODES.md). All inputs are hash checked. The script prints aggregates only.

**Follow-up.** [Reconstructing the tumour types](HISTOLOGY.md) shows that 59 of the 60 unmatched records map to lymphomas or metastases. The 56/60 lower bound concerns the broad tumour group.
