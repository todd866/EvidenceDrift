# Did the same part of the forehead replicate?

> **Working note · open for review.** AI-assisted reanalysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20vault%20replication). An independent reading of the diagrams would be especially useful.

[What does the UBE2O brow association measure?](PROFILE_BROW.md)

A genetic association can repeat in a second population and still leave us unsure which part of the head it affects. In a [cranial vault study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10654897/), **20 of 30** lead markers replicated somewhere among their discovery regions. I count **14 of 30** in the particular region where each signal was strongest in discovery. That narrower question matters for accounts of why the human brow changed.

## What repeated

The researchers studied MRI-derived outer head shape in 6,772 children and tested the associated shapes in 16,846 UK Biobank participants. Each marker had between one and twelve chances to replicate across overlapping regions. Region 1 covers the whole vault. Restricting attention to the strongest discovery association changes the question and keeps the original replication threshold. This is a retrospective comparison.

Five candidates in Table 1 show higher expression in embryonic mouse frontal bone and frontal localization under both human classification rules. Here are their human results from [Supplementary Table 1, page 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC10654897.1/41467_2023_43237_MOESM1_ESM.pdf#page=9) and [Supplementary Data 1, panels B](https://pmc-oa-opendata.s3.amazonaws.com/PMC10654897.1/41467_2023_43237_MOESM4_ESM.pdf).

| Candidate near marker | Diagram page | Strongest segment | Replicated segments |
|---|---:|---:|---|
| ALX1 rs11609649 | 26 | 5 | 5 and 11 |
| EYA4 rs296418 | 15 | 11 | 1, 3 and 10 |
| HMGA2 rs151174669 | 25 | 11 | 1 |
| SHOX2 rs7626244 | 8 | 5 | None |
| CPED1 rs1581525 | 18 | 12 | None |

ALX1 is the clearest lead here for a localized follow-up. EYA4 retains a signal in a different frontal region, segment 10. Assigning a nearby gene remains provisional. None of these measurements isolates bone projecting above the eye.

Privacy masking damaged the replication images around the forehead. Segments 5 and 11 together show 4 successes in 24 tests, compared with 50 in 84 elsewhere in the diagrams. The other regions include the whole vault. These are correlated tests. Imaging loss, age differences, discovery selection and genuine differences in effects could all contribute. Counting failures as evidence against a biological role would be premature.

## A one-test discrepancy

[The decoder](replication.py) uses the numbered tree in Figure 1a. It counts dark rings and central stars in the original embedded images, checks all 15 discovery totals against Figure 1c, and checks all 30 any-region flags against Supplementary Table 1. The [full recount](replication.txt) gives 108 discoveries and 54 stars. Multiplying the discovery counts in source sheet s2 by the replication rates in s5 and rounding to whole tests independently gives the same 15 counts. Both displays could share the same upstream data. The article reports 55 successes using a 5% false discovery rate. I cannot locate the extra success from these summaries.

If exactly one additional success was omitted, at most 15 markers repeated in their strongest region. [Lean](Replication.lean) checks that conditional arithmetic. It cannot certify image readings or exclude several offsetting differences. A table of all 108 replication probabilities would resolve more.

## What a direct bone measurement adds

A [separate CT study](https://pubmed.ncbi.nlm.nih.gov/35259542/) measured both skull and overlying tissue in 777 Han Chinese women. Of 301 previously reported facial variants mapped in Table S5, only three match a vault lead by exact identifier, and none matches the five above. Related variants can still tag the same signal.

Table S6 reports skull associations for rs12644248 with glabella to nasion distance (1.86% variance explained) and rs62051935 with glabella to cheekbone distance (1.69%). These are selected results at a screening threshold of P < 0.001. Straight distances change when either endpoint moves. They cannot isolate brow projection, much less resistance to impact.

I joined Tables S9 and S10 by facial distance across all 105 pairs of 15 landmarks. In S10, model 1 uses the 20 selected variants to predict facial measurements. Model 2 adds soft tissue thickness.

| Mean facial variance explained | Variants | With thickness |
|---|---:|---:|
| All distances | 1.78% | 4.91% |
| 14 involving glabella | 2.23% | 5.32% |
| Glabella to nasion alone | 0.69% | 10.13% |

Dropping each landmark and its 14 distances in turn leaves the first mean between 1.59% and 1.93% and the second between 4.30% and 5.16%. These ranges describe sensitivity to endpoint choice. The same women contribute many distances. S9 measures a different quantity, contribution to the correlation between facial and skull measurements. Its corresponding glabella to nasion figures are 0.69% and 13.24%. Neither analysis estimates total heritability or performance in a new population.

A larger sample could sharpen these associations while leaving the historical question open. A coastal economy favouring lower skeletal mass, changes in chewing loads, correlated facial growth and selection for surviving blows could produce overlapping surface changes. To distinguish them, measure the bony arch, midline, sinus, local thickness and total skeletal mass separately. Compare impact and chewing loads on the same geometry. Reconstruct conflict and access to productive habitats from independent evidence. These genetic data cannot identify a community's political arrangements.

## Reproduce

From this directory with curl, uv and Lean installed, run the following. The script downloads two public supplements and the [CT workbook](https://ars.els-cdn.com/content/image/1-s2.0-S1673852722000728-mmc1.xlsx) into temporary storage and checks SHA-256 hashes. The s2 and s5 cross-check above was separate. No participant records are required.

```sh
uv run --python 3.13 --with numpy==2.6.0 --with pymupdf==1.28.2 --with openpyxl==3.1.5 python replication.py > recount.tmp && diff -u replication.txt recount.tmp
lean +leanprover/lean4:v4.36.0 Replication.lean
```
