# Can the breast cancer survival curves be reconstructed from relapse records?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRELAPSECLOCK.md). Please use public evidence only.

A [2023 nine-gene prognostic model](https://doi.org/10.1186/s12920-023-01727-0) reports overall survival. **The public distant relapse-free survival records reproduce both reported death counts and all ten displayed totals at risk** in the two taxane-anthracycline cohorts. The distinction matters because a patient can relapse and remain alive.

[The original study](https://jamanetwork.com/journals/jama/fullarticle/899864) counted distant metastasis or death from any cause, starting at diagnostic biopsy. The GEO matrices have event and time fields for that composite endpoint. We did not find a separate overall survival pair in those matrices or an explanation of a separate mortality linkage in the model paper.

## Two independent cohorts, the same pattern

| Source | All records / DRFS events | With recorded pathological response / DRFS events | Supplement N / labelled dead | Total at risk from DRFS and plot |
|---|---:|---:|---:|---|
| [GSE25055](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE25055) | 310 / 66 | 306 / 64 | 306 / 64 | 306, 127, 32, 0 |
| [GSE25065](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE25065) | 198 / 45 | 182 / 42 | 182 / 42 | 182, 157, 114, 53, 8, 1 |

The [clinical workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10666338.1/12920_2023_1727_MOESM2_ESM.xlsx) also calls 242 and 140 people alive, matching the censored counts. Censoring records the end of observation without a recorded event. It cannot establish subsequent vital status.

The [checker](relapseclock.py) reads the public metadata and workbook. It excludes missing pathological response, a reconstruction choice suggested by the discovery cohort's 57 complete responses and 249 residual cases. The paper discusses missing survival information. The DRFS fields are populated even for the 4 and 16 records excluded here. The methods give 198 for GSE25065 and 150 for GSE22226, while the workbook and validation plots use 182 and 124.

We transcribed and summed the high and low risk rows in [Figure 3F](https://pmc-oa-opendata.s3.amazonaws.com/PMC10666338.1/12920_2023_1727_Fig3_HTML.jpg) at 1,000-day intervals and [Figure S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC10666338.1/12920_2023_1727_MOESM1_ESM.docx) at 500-day intervals, both starting at zero. Using 365 or 365.25 days per year gives identical totals. Baseline counts follow from selection and the final zero adds little information. These are correlated checks, not ten independent replications.

This reconstructs the pooled risk tables, not individual outcomes, fitted risk groups or hazard ratios. Aggregate agreement cannot prove which columns were used. An endpoint dictionary and the analysis code mapping events and follow-up would resolve the issue. Without them we cannot verify the mortality interpretation or count how many events were nonfatal relapses.

## The validation results also change order

The results paragraph assigns AUCs of 0.870 and 0.753 to GSE25065 and GSE22226 respectively. Figure S3 labels the **one-year** values in the opposite order. Its 124-person GSE22226 panel gives log-rank p = 0.005, while the text reports p below 0.001 in both cohorts. Both remain below 0.05. We have not re-estimated the AUCs.

## How this surfaced

On 1 January 2027 the [NCBI PMC search](https://www.ncbi.nlm.nih.gov/pmc/) returned seven records for `"breast cancer"[ti] AND "single-cell"[ti] AND neoadjuvant[ti] AND 2020:2026[dp] AND open access[filter]`. We screened methods and results for the unit supporting the clinical inference. The endpoint check was exploratory. The narrow title filter and targeted reading cannot estimate the prevalence of pseudoreplication.

| Paper | What carries the claim |
|---|---|
| [PMC7835365](https://pmc.ncbi.nlm.nih.gov/articles/PMC7835365/) | Figure 1 compares 872 cells from three patients per response group. Separate laboratory experiments address mechanism. |
| [PMC8679836](https://pmc.ncbi.nlm.nih.gov/articles/PMC8679836/) | Serial blood collections and tumour samples. Figure 4 reports rank tests. The caption alone cannot establish how repeated patients were handled. |
| [PMC10390819](https://pmc.ncbi.nlm.nih.gov/articles/PMC10390819/) | Figure S7 groups GSE25055 with immunotherapy cohorts. Its source describes chemotherapy with endocrine treatment when indicated. The main text discusses both treatment types. |
| [PMC10666338](https://pmc.ncbi.nlm.nih.gov/articles/PMC10666338/) | Cell markers inform gene selection. Bulk patient records support the survival analysis audited above. |
| [PMC12027272](https://pmc.ncbi.nlm.nih.gov/articles/PMC12027272/) | Figure 9 maps model genes to cell populations. The seven bulk datasets include all three accessions in the preceding study. Their endpoint harmonisation needs separate verification. |
| [PMC12234831](https://pmc.ncbi.nlm.nih.gov/articles/PMC12234831/) | A responder and a non-responder supply the initial comparison. The authors acknowledge this and separately test a module in nine patients. |
| [PMC13533680](https://pmc.ncbi.nlm.nih.gov/articles/PMC13533680/) | Cell scores and predicted response groups are distinct from the survival analysis in GSE58812. |

Three papers therefore draw on GSE25055 for different questions. An evidence synthesis should track the cohort and endpoint separately from the paper count. Reusing a cohort can answer a new question without adding independent patients.
