# Two validation tables contain the same 248 breast cancer records

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FILCOHORT.md). Please use public evidence only.

The [supplementary legends](https://pmc-oa-opendata.s3.amazonaws.com/PMC9705306.1/41598_2022_25059_MOESM1_ESM.docx) of a [2022 Scientific Reports interleukin model](https://doi.org/10.1038/s41598-022-25059-8) assign Table S6 to GSE25065 and S7 to GSE21653. **Both workbooks contain GSE21653.** The survival plots, however, show evidence of two distinct analyses.

## What matches

[Table S6](https://pmc-oa-opendata.s3.amazonaws.com/PMC9705306.1/41598_2022_25059_MOESM11_ESM.xlsx) and [Table S7](https://pmc-oa-opendata.s3.amazonaws.com/PMC9705306.1/41598_2022_25059_MOESM12_ESM.xlsx) contain the same 248 sample accessions in the same order. All status and group labels agree. The largest time difference is under 4 × 10⁻⁹ years and the largest score difference under 5 × 10⁻¹⁰. These are consistent with rounding. All 248 accessions are in [GSE21653](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE21653) and none are in [GSE25065](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE25065).

The results describe overall survival across the validation groups. Two different kinds of follow-up appear in [Figure 2 on PDF page 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC9705306.1/PMC9705306.1.pdf#page=6).

* **Panel C, GSE21653.** All 248 status values and times match the source disease-free survival fields after converting months to years. S7 reproduces all ten risk counts and the log-rank result (p = 0.0000457, printed below 0.0001).
* **Panel B, GSE25065.** The two groups start at 129 and 69. Their pooled counts at years 0, 2, 4, 6 and 8 match distant relapse-free survival follow-up (198, 148, 68, 6, 0). All 45 downward steps across both curves match the ordered composite event times within 0.030 days under the calibration below. The [source study](https://jamanetwork.com/journals/jama/fullarticle/899864) counts distant metastasis or death.

The [aggregate checker](ilcohort.py) reads hash-pinned files with PyMuPDF 2.3, openpyxl, NumPy and SciPy. It reads the PDF line segments directly. The panel B curves begin 0.832 PDF points from the printed zero tick, equivalent to about 16.2 days. We used the common curve start as zero and the printed 0-to-8 tick separation for scale. The tiny residual describes agreement after that shared offset, not clinical timing precision. No individual step was shifted separately.

A duplicated upload could explain the tables. The figures do not support counting the two analyses as duplicates. The missing GSE25065 scores prevent direct verification of group membership and p = 0.016 from S6. The data support recurrence-related outcomes. They cannot establish which patients died or when. The useful corrections would be a replacement S6 and explicit event definitions for each validation panel.

## Where the finding came from

We followed up all 46 articles flagged by the [archived 200-paper screen](ICAMSPLIT.md). We read matched passages and checked selected methods, figures and tables. We looked for separate mortality ascertainment in the text, including linkage, death registry and follow-up descriptions. We found no clear independent death linkage for the two series in the passages checked. This does not exclude additional information outside the reviewed material.

| Code | Papers | Meaning |
|---|---:|---|
| P | 12 | Explicit overall survival attribution, including grouped claims and table headings. Requires verification. |
| R | 16 | A recurrence, disease-free or metastasis endpoint is indicated. These endpoints need not be interchangeable. |
| N | 12 | The passage uses the series for another purpose or separates its analysis from OS. |
| M | 3 | Mixed labels across text and graphics, or a vital-status label without a clear endpoint. |
| U | 3 | Could not assign an endpoint reliably. |

This is one exploratory review of keyword hits, not an error rate. The other 154 open-access papers were not adjudicated. P records are leads even when the language is unambiguous. Repeated use of the same participants also means the papers are statistically dependent. Here 25055 and 25065 abbreviate GSE25055 and GSE25065. OS means overall survival and DRFS means distant relapse-free survival.

| PMC | Code | Basis for decision |
|---|---|---|
| [13817136](https://pmc.ncbi.nlm.nih.gov/articles/PMC13817136/) | P | Fig 6C–H groups 25065 with other cohorts under overall survival. |
| [13734259](https://pmc.ncbi.nlm.nih.gov/articles/PMC13734259/) | N | Response model uses both series. Other endpoints appear in a separate analysis. |
| [13601616](https://pmc.ncbi.nlm.nih.gov/articles/PMC13601616/) | N | KAT8 uses 25065 for pathological response. Survival uses GEPIA. |
| [13558723](https://pmc.ncbi.nlm.nih.gov/articles/PMC13558723/) | N | MYC and EPHB4 expression correlations in 25055. |
| [13452108](https://pmc.ncbi.nlm.nih.gov/articles/PMC13452108/) | R | CXCL14 table assigns DRFS to 25055 and OS to another dataset. |
| [13264094](https://pmc.ncbi.nlm.nih.gov/articles/PMC13264094/) | N | Derivation rows are pCR/RD. The OS row names GSE103091. |
| [13229660](https://pmc.ncbi.nlm.nih.gov/articles/PMC13229660/) | M | Fig 2D labels 25055 RFS while 2F caption says OS and 2B uses alive/dead. |
| [13121808](https://pmc.ncbi.nlm.nih.gov/articles/PMC13121808/) | N | Fig 4C uses 25065 for response, separate from the survival panels. |
| [13095739](https://pmc.ncbi.nlm.nih.gov/articles/PMC13095739/) | R | Combined GEO validation including 25065 reports DFS. |
| [12839064](https://pmc.ncbi.nlm.nih.gov/articles/PMC12839064/) | R | PIK3CA Fig S1B reports recurrence-free survival in 25055. |
| [12816081](https://pmc.ncbi.nlm.nih.gov/articles/PMC12816081/) | R | Prognostic table specifies 25055 RFS. |
| [12751829](https://pmc.ncbi.nlm.nih.gov/articles/PMC12751829/) | P | Fig 7B FLNC axis and legend label 25055 overall survival. |
| [12709816](https://pmc.ncbi.nlm.nih.gov/articles/PMC12709816/) | U | Review row lists multiple sources and DFS/OS together. |
| [12592366](https://pmc.ncbi.nlm.nih.gov/articles/PMC12592366/) | P | Fig 5E caption assigns OS to both series alongside GSE22226. |
| [12282736](https://pmc.ncbi.nlm.nih.gov/articles/PMC12282736/) | R | Fig 9D–E axes explicitly label both DRFS. |
| [12283511](https://pmc.ncbi.nlm.nih.gov/articles/PMC12283511/) | R | Fig 6H labels 25065 relapse-free. OS follows in panel I. |
| [12229025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12229025/) | R | FRMD8 panel J assigns both to metastasis-free survival. |
| [12130730](https://pmc.ncbi.nlm.nih.gov/articles/PMC12130730/) | P | Fig 1H describes 25055 ICAM1 groups as OS. |
| [12034199](https://pmc.ncbi.nlm.nih.gov/articles/PMC12034199/) | N | 25065 provides pCR versus non-pCR gene screening. |
| [11754264](https://pmc.ncbi.nlm.nih.gov/articles/PMC11754264/) | P | Five-cohort OS claim includes 25055 and describes immunotherapy. Source treatment also needs checking. |
| [11756422](https://pmc.ncbi.nlm.nih.gov/articles/PMC11756422/) | R | Fig 3G assigns 25055 to relapse-free survival, distinct from F. |
| [11727790](https://pmc.ncbi.nlm.nih.gov/articles/PMC11727790/) | P | Methods say all listed bulk cohorts have OS, including both series. No specific plot inferred. |
| [11616228](https://pmc.ncbi.nlm.nih.gov/articles/PMC11616228/) | N | 25065 is used for response. OS is in METABRIC and TCGA. |
| [11145138](https://pmc.ncbi.nlm.nih.gov/articles/PMC11145138/) | N | CTSS response panel B is separate from the survival panel. |
| [11018633](https://pmc.ncbi.nlm.nih.gov/articles/PMC11018633/) | N | Both series supply pathological response training data. |
| [10958228](https://pmc.ncbi.nlm.nih.gov/articles/PMC10958228/) | R | Dataset inventory lists recurrence and RFS in the relevant rows. |
| [10835298](https://pmc.ncbi.nlm.nih.gov/articles/PMC10835298/) | M | ATF4 caption says OS for 25055. Plotted panel G says relapse-free. |
| [10830889](https://pmc.ncbi.nlm.nih.gov/articles/PMC10830889/) | U | NatD methods list three datasets near OS without a clear endpoint map. |
| [10777569](https://pmc.ncbi.nlm.nih.gov/articles/PMC10777569/) | P | Fig 6A text assigns OS to the chemotherapy series. Caption lists 25056 where the results list 25065. |
| [10666338](https://pmc.ncbi.nlm.nih.gov/articles/PMC10666338/) | P | Fig 3F and validation results use OS. See the linked risk-table reconstruction. |
| [10074103](https://pmc.ncbi.nlm.nih.gov/articles/PMC10074103/) | N | Fig 5 chemotherapy comparison and subsequent survival panels have separate sources. |
| [9705306](https://pmc.ncbi.nlm.nih.gov/articles/PMC9705306/) | P | Fig 2 validation paragraph and ROC labels use OS. See the file checks below. |
| [9633300](https://pmc.ncbi.nlm.nih.gov/articles/PMC9633300/) | P | ICAM1 Fig 3D calls 25055 overall survival. See the linked four-group analysis. |
| [9366134](https://pmc.ncbi.nlm.nih.gov/articles/PMC9366134/) | R | Fig 3G and H specify DRFS for both series despite broad OS/DFS prose. |
| [8913497](https://pmc.ncbi.nlm.nih.gov/articles/PMC8913497/) | N | Doxorubicin response in 25055 and 25065. OS and FFI analysis discusses TCGA and METABRIC. |
| [8487479](https://pmc.ncbi.nlm.nih.gov/articles/PMC8487479/) | M | Fig 3D calls 25065 outcomes alive/dead. Panel B labels only survival. Event mapping unresolved. |
| [8408988](https://pmc.ncbi.nlm.nih.gov/articles/PMC8408988/) | R | Panel C identifies 25065 DRFS. |
| [8343771](https://pmc.ncbi.nlm.nih.gov/articles/PMC8343771/) | U | Vital status language for 25055 alongside RFS and OS from Kaplan-Meier Plotter. |
| [7338551](https://pmc.ncbi.nlm.nih.gov/articles/PMC7338551/) | N | TRPS1 chemotherapy resistance in 25055, OS from Kaplan-Meier Plotter. |
| [6547724](https://pmc.ncbi.nlm.nih.gov/articles/PMC6547724/) | R | PICH Fig S1E–F uses distant metastasis-free survival. |
| [6492458](https://pmc.ncbi.nlm.nih.gov/articles/PMC6492458/) | R | Hub gene Fig 4A–C uses RFS. OS is described for GSE42568. |
| [6082578](https://pmc.ncbi.nlm.nih.gov/articles/PMC6082578/) | R | Methods explicitly separate 25055 RFS from GSE21653 OS. |
| [5501792](https://pmc.ncbi.nlm.nih.gov/articles/PMC5501792/) | R | Both labelled DRFS with 66 and 45 events. |
| [4666837](https://pmc.ncbi.nlm.nih.gov/articles/PMC4666837/) | P | BAX results explicitly associate 25065 with overall survival, Fig 6G. |
| [4404582](https://pmc.ncbi.nlm.nih.gov/articles/PMC4404582/) | R | Text identifies DRFS in the pooled 508 records. |
| [4201705](https://pmc.ncbi.nlm.nih.gov/articles/PMC4201705/) | P | CSNK1A1 table includes both under an OS heading. |

Related reconstructions cover the [nine-gene model](RELAPSECLOCK.md) and the [ICAM1 subtype comparison](ICAMSPLIT.md).
