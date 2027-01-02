# How many independent ovarian cancer samples were in the validation sets?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSERUMLINKS.md). Please use public evidence only.

The two external series used by [Hamidi et al. (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10445490/) contain 40 and 25 ovarian entries. **All 25 in the smaller series have the same GEO sample accessions as entries in the larger one.** The 65 entries therefore represent 40 distinct accessions. Their expression profiles agree too.

The discovery series has different accessions. Comparing actual measurements links 33 of those 40 to its 320 ovarian carcinoma profiles. Six others link to samples outside that 320. Only one has no match in the entire discovery series under the screen below.

## Three series, two different checks

| Series | Role in the audit | Profiles |
|---|---|---:|
| [GSE106817](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE106817) | A, discovery | 4,046 |
| [GSE113486](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE113486) | B, external | 972 |
| [GSE113740](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE113740) | C, external | 1,817 |

B and C share **329 sample accessions** overall. A shares zero accessions with either. To detect reuse under new accessions we aligned all 2,565 probe IDs and compared processed values without using diagnoses or sample names. Strict matches differ by at most 0.000501 on every probe, allowing for three-decimal rounding. The wider screen allows up to 25 exceptions. No retained match had more than nine. Matches were one-to-one in A versus B and A versus C. We only compared B and C expression values for the ovarian subset. Across A and B all 135 wider matches also agree on the short sample code in the GEO title. These are links between deposited profiles, not an identification of individual donors.

| A category matching a B ovarian entry | Strict | Wider |
|---|---:|---:|
| Ovarian Cancer | 24 | 33 |
| Borderline Ovarian Tumor | 4 | 4 |
| OV_others | 1 | 2 |
| Unmatched | 11 | 1 |

All 25 C ovarian entries directly match B under the strict rule. In A, the wider screen places 20 of these in ovarian carcinoma, four in borderline and one in OV_others. Thus changing the accession can hide reuse, while changing the label can change the diagnostic target.

## Implications for the published comparisons

[Hamidi et al. (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8656459/) and the 2023 study describe a discovery cohort of 320 cancers and 2,759 controls and an independent validation series of 40 cancers and 52 controls in B. The 2023 paper adds C. **The ovarian overlap alone undermines independence.** It does not establish which records entered each fitted model.

B contains 100 non-cancer controls, 52 labelled female. If those are the 52 selected, 31 strictly match discovery controls and 44 match under the wider rule. Under that reconstruction, 55/92 profiles match the stated discovery classes strictly and 77/92 with the wider rule. Of 2,080 case–control rankings underlying an empirical AUC, just 7 × 8 = 56 would then involve two profiles outside those discovery classes. Pair rankings share samples. The papers' exact control selections need confirmation.

A sensitivity check on the ten individual markers in the 2021 Table 2 gives AUCs of 0.923–1.000 in B with these controls, versus the paper's minimum of 0.957. Removing the wider matches to the discovery classes leaves AUCs of 0.964–1.000 in the tiny 7-by-8 comparison. Six of these seven positives belong to different categories in A. This high ranking in a small mixed group cannot establish independent carcinoma performance. The difference from the published minimum also leaves our choice of controls uncertain.

## Replay a published decision rule

[Hong et al. (2022), Tables 2 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9378834/#T2) give a 13-pair classifier. Applying the published majority vote to B reproduces **39/40 positive ovarian calls and 100/100 negative controls**. On A's 29 benign ovarian samples the same rule returns **29/29 positive**. It also calls 63/66 borderline samples positive. The 13-pair rule was designed to distinguish ovarian cases from non-cancer references. This additional evaluation asks a different question about people with masses. Sample collection, storage and batch differences could affect these calls. A was split internally for development and testing, so overlap with A does not establish individual training membership for this rule.

The paper's ovarian-versus-other-cancers rule (Table 5) uses all 320 ovarian cases for development. We reproduced the 17 individual pair frequencies in both development classes within rounding tolerance. A strict majority of nine votes gives 33/40 validation detections as published. It gives 254/320 development detections versus 85% reported. Counting equal measurements as positive votes reproduces the published development sensitivity (272/320) and AUC (0.9581). This convention gives 783/859 specificity (91.15%) and leaves all the ovarian validation counts below unchanged. The choice of 40 bladder controls among 392 was random and remains unknown. The 440 other controls give 382 negative calls under strict voting or 373 with positive ties. The respective arithmetic bounds on specificity are 382–422 or 373–413 negatives out of 480. The published 85.62% falls inside these bounds.

| Table 5 replay in B | Detected |
|---|---:|
| Matches A's carcinoma class, wider rule | 30/33 |
| Remaining ovarian entries | 3/7 |
| Of those seven, borderline in A | 2/4 |
| Of those seven, OV_others in A | 0/2 |
| Of those seven, unmatched in A | 1/1 |

The 3/7 result cannot estimate a leakage penalty. Removing matches changes case composition at the same time. There is no adequate fresh carcinoma cohort here to estimate external sensitivity.

## Reproduction and limits

[Checker](serumlinks.py) accepts the frozen [A](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE106nnn/GSE106817/matrix/GSE106817_series_matrix.txt.gz), [B](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE113nnn/GSE113486/matrix/GSE113486_series_matrix.txt.gz) and [C](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE113nnn/GSE113740/matrix/GSE113740_series_matrix.txt.gz) compressed matrices, [Hong XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC9378834.1/PMC9378834.1.xml) and [GPL21263 annotation](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL21263&targ=self&form=text&view=full) in that order. SHA-256 checks pin the inputs. Tested with NumPy 2.6.0 and SciPy 1.18.1. The search uses 26 disjoint four-probe blocks. With at most 25 exceptions at least one block must match. Every candidate is checked on every coordinate. The default implementation counts strictly lower expression of the first marker as a positive vote. Equal values give no positive vote. Vote-score AUCs printed by the checker count ties as half. The ten single-marker orientations follow the published Table 2 directions. A future annotation update can break the file checksum.

Overlap in this research collection has been discussed in [prior work on breast cancer](https://pmc.ncbi.nlm.nih.gov/articles/PMC10959809/). Sharing samples across public studies is legitimate. An independent validation claim requires a separate check across the actual development and validation records. No intent, clinical harm or loss of performance due solely to overlap is inferred.

Related [comparator experiment](SERUMSPLIT.md).
