# The remission rule changed. Did the patients counted as remitted change?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FESCORIGIN.md). Please use public evidence only.

Of 24 trial rows in [Yin et al. (2023)](https://doi.org/10.1186/s12888-023-05382-8), 21 have exactly the same four cells as [Cipriani et al. (2009)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4164382/). They account for 6,336 of 7,487 plotted participant entries (84.6%). Every overlapping row matches. The reviews describe different rules for deciding who recovered enough to count as a remitter.

| Scale | 2009 written rule | 2023 written rule | Score that changes category |
|---|---:|---:|---:|
| HAM-D 17 | ≤7 | <7 | 7 |
| Longer HAM-D | ≤8 | <8 | 8 |
| MADRS | ≤12 | <12 | 12 |
| CGI severity | 1 or 2 | <2 | 2 |

The same trial can legitimately appear in successive reviews. No participant has been shown to be counted twice within either pool. The problem is whether a reader can rely on the later definition. A wording error alone could explain it. Identical counts cannot distinguish that from reclassification with nobody at the boundary, or other offsetting changes.

## Where the 24 rows came from

Compare original [analysis 4.1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/68fc/4164382/aa2cbe0c61c4/emss-57800-t0023.jpg) with [Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10675869/figure/Fig4/), and [4.2 first page](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/68fc/4164382/631fa7347ce9/emss-57800-t0025.jpg) and [second page](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/68fc/4164382/83e1baa2ef95/emss-57800-t0026.jpg) with [Figure S6](https://pmc-oa-opendata.s3.amazonaws.com/PMC10675869.1/12888_2023_5382_MOESM1_ESM.doc).

* Other SSRIs account for 13 matches in 14 rows. Ou is new. Its exact remission threshold remains unresolved here.
* Newer drugs account for eight matches in ten rows. Cochrane identifies HAM-D 17 for both Clayton trials, Khan, Nierenberg, Wade and Bielski. Its Montgomery trial note explicitly includes a MADRS score of 12. SCT-MD-35 had its binary result estimated from continuous scores. These are extraction records. They do not independently verify each original trial's cutoff.
* Both additions to the newer-drug group have a source that includes HAM-D 17 scores of 7. See [Corruble and the boundary sensitivity](ESCSEVEN.md) and the Soares registry below.

## Do estimated counts explain the favourable result?

Cochrane identifies four SSRI rows present in both plots as imputed from continuous outcomes (Alexopoulos, Burke, Kennedy and SCT-MD-02), plus SCT-MD-35 in the other pool. Together these five rows represent 1,391 plotted entries. The later counts have this provenance even if the reviewers independently obtained them elsewhere.

| Failure to remit, escitalopram over comparator | As printed, RR (95% CI) | Omit those rows |
|---|---:|---:|
| Other SSRIs, random effects | 0.893 (0.805–0.991) | 0.837 (0.724–0.967) |
| Newer drugs, fixed effect | 0.959 (0.907–1.015) | 0.955 (0.899–1.015) |

Omission strengthens the first contrast. Neither conclusion crosses the conventional threshold. This tests dependence on the rows, without repairing their definitions. Cochrane's [34.1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/68fc/4164382/2b6aefc0fc99/emss-57800-t0098.jpg) also changes Yevtushenko's counts and [34.2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/68fc/4164382/cf8621d5a77a/emss-57800-t0099.jpg) additionally drops Wade despite listing it among HAM-D studies. Holding Yevtushenko fixed and also removing Wade gives 0.962 (0.902–1.026) for newer drugs.

## Soares has two different populations

The [trial registry, outcomes 2 and 3](https://clinicaltrials.gov/study/NCT00406640?tab=results) lists 595 starters but 461 analysed for these endpoints. Eligibility includes baseline HAM-D 17 of at least 18, dosing and a follow-up measurement. The review uses starter denominators. The percentages in the registry each permit one integer count under ordinary rounding. Escitalopram appears first.

| Eight-week outcome | Review | Registry reconstruction |
|---|---:|---:|
| Failure to respond | 81/299 vs 107/296 | 63/237 vs 80/224 |
| Failure to remit | 155/299 vs 185/296 | 123/237 vs 139/224 |

These are different populations. The aggregate reports cannot determine what happened to the other 134 people or exclude a separate analysis. The [trial abstract](https://pubmed.ncbi.nlm.nih.gov/20539246/) gives continuous symptom change as the primary acute endpoint. The registry reports adjusted response p = 0.077 and remission p = 0.0054. Even using the registry denominators, an unadjusted failure-to-respond RR gives 0.744 (0.565–0.980). Changing the population alone does not reconcile the adjusted and unadjusted tests.

Substituting the registry reconstruction moves the newer-drug pooled response failure RR from 0.897 to 0.901 and remission failure RR from 0.959 to 0.966. Omitting Soares gives 0.920 (0.850–0.995) and 0.989 (0.930–1.051), respectively.

[Calculation and source hashes](escorigin.py) compare manual plot readings, verify source text and reconstruct the published methods. A synthesis system should preserve the cutoff operator, analysis population, observed or imputed status and source of each row. The question left open is how many patients would actually change categories under one common rule.
