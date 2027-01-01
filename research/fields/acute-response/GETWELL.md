# Can 22 controls have more total scatter than all 32?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FGETWELL.md). Please use public evidence only.

Two [Metapsy](https://docs.metapsy.org/databases/depression-psyctr/) study labels point to reports of [GetWell, NCT02801513](https://clinicaltrials.gov/study/NCT02801513). The registry records 74 participants. Both database entries use 38 and 36 randomized and 36 and 32 at the endpoint. The papers describe different analysis populations.

| Report version checked | Mindfulness / resting controls | Post-treatment control BDI-II mean (SD) |
|---|---:|---:|
| [Clinical manuscript, Table 1](https://kclpure.kcl.ac.uk/ws/portalfiles/portal/80069851/Brief_training_in_mindfulness_WINNEBECK_Publishedonline12October2017_GREEN_AAM_CC_BY_NC_ND_.pdf) | 36 / 32 completers | 19.2 (6.1) |
| [EEG report, Tables 4–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5709439/) | 24 / 22 with usable recordings | 19.4 (9.0) |

The EEG analysis required enough task errors to estimate error-related negativity. Its depression interaction test has 44 residual degrees of freedom, consistent with 46 people in two groups. The clinical manuscript gives 66. Both name the same registration. The clinical manuscript describes the parallel EEG assessments.

**Version limit.** The [EEG correction](https://link.springer.com/article/10.3758/s13415-018-00675-y) adds affiliations. The clinical article has a [2022 corrigendum](https://pubmed.ncbi.nlm.nih.gov/36435149/). I could verify its bibliographic record only. It may address this discrepancy. The comparison applies to the archived manuscript and the values still present in the pinned database. Whether the current journal text resolves this is open.

## What the summaries permit

For raw scores on the same occasion, total squared deviations from the full mean equal the subgroup's squared deviations from its own mean, plus its size times the squared shift in means, plus the remaining participants' squared deviations from the full mean. The last two terms cannot be negative.

Allowing rounding to one decimal, the subgroup needs at least 21 × 8.95² = 1,682.1525 units of squared deviation. The full group allows at most 31 × 6.15² = 1,172.4975. Even allowing a divisor of 32 for the larger group leaves too little. A full sample SD of at least 7.366 would be required. Conversely at most 15 controls with that much dispersion could fit the full group's reported sample SD.

[Lean check](GetWell.lean) verifies the numerical incompatibility given the scatter decomposition, with squares in hundredths of a point squared. It assumes nesting, the same measurement occasion, scoring, data handling and unweighted raw SDs. Different records, transformations, a corrected table or a transcription problem could break the premises. The arithmetic cannot identify which value to replace.

## What survives into the database

In [24.0.2](https://github.com/metapsy-project/data-depression-psyctr/tree/24.0.2), Fissler 2016 cites the 2017 EEG paper and uses its Table 5 scores. Winnebeck 2017 uses the clinical manuscript's Table 1 scores. Recomputing from each row reproduces both standardized differences and standard errors to twelve decimals.

| Input | Hedges’ g favouring mindfulness | Nominal SE |
|---|---:|---:|
| EEG summaries with 36 / 32 as stored | 1.175 | .263 |
| EEG summaries with 24 / 22 | 1.166 | .320 |
| Clinical summaries as stored | 1.540 | .277 |

The first row carries 47.5% more inverse variance than the second. Using the subset size alone leaves a selected subgroup and unresolved dispersion conflict. Neither should be pooled as an independent replication of the clinical trial. No particular published synthesis is shown here to have used both.

## How we found it

The [correction scan](correction_links.py) starts from 480 study labels across 900 rows. We searched Europe PMC by title terms and year, with author searches and DOI checks, then pinned 439 candidate PubMed IDs in first-appearance order. The checker rechecks normalized title coverage and surname against PubMed. The two surname warnings reflect abbreviated labels for compound surnames in the source references. Forty-one labels remain unresolved.

PubMed returned 13 ErratumIn links for 12 of 439 matched records. This is a count of indexed links. It cannot estimate the prevalence of wrong outcomes. For example, the [postpartum trial notice](https://jamanetwork.com/journals/jamapsychiatry/fullarticle/2784699) concerns delivery preferences, [another notice](https://jamanetwork.com/journals/jamapsychiatry/fullarticle/2762979) concerns disclosures and contributions, and [the Lebanon notice](LEBANON.md) changes the outcome table. The scan does not establish that every notice was acted on or ignored. Live indexing may change.

[Source and effect checks](getwell.py) use Python with curl and PyMuPDF. The public trial reports and [Metapsy ODC-By release](https://doi.org/10.5281/zenodo.7254845) are hash-pinned. The registry and PubMed are queried live. The nominal variance formula is 1/n₁ + 1/n₂ + d²/(2N), using the uncorrected pooled-SD difference d and combined N.
