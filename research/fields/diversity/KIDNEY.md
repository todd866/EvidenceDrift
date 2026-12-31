# Does the genome tell us where people needed water?

> **Working reconstruction · open for review.** AI-assisted reanalysis of published aggregate tables. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Water%20and%20gene%20sets).

[What part of the face does the ancient marker predict?](CREST.md)

A crew leaving an estuary must decide how much fresh water to take. A hunting party heading inland must decide whether to risk the distance to the next spring. A family turned away by the people who control that spring has a third problem. All three might benefit from needing less water. They could also benefit from better containers, trusted hosts or a reliable guide.

That makes the genetic question unusually interesting. Even a demonstrable improvement in water conservation could have helped people move between habitats. **The strongest evidence here concerns human water use. The genetic route to that physiology and the habitat that rewarded it are much less certain.**

## What the measurements actually connect

[Water turnover measured with isotopes](https://pubmed.ncbi.nlm.nih.gov/33675699/) was 30–50% lower in humans than in other apes after adjustment for energy expenditure, activity, body composition and climate. The study compared five human populations with apes in zoos and rainforest sanctuaries. Whole-body turnover includes several routes of water loss and gain. This comparison cannot assign the difference to the kidneys or date it.

A [southern African ancient genome study](https://www.nature.com/articles/s41586-025-09811-4) proposes rapid changes in kidney function, possibly improving water retention. It draws on protein-changing variants for which the sampled archaic genomes carry the ancestral state. The particular kidney comparison uses variants scored as fixed across the investigated modern human samples, including ancient southern Africans. This makes them candidates for a shared human history. There is no frequency difference between coast and interior in that selection rule from which to infer where the advantage arose. Observing only one allele in a sample also leaves room for variation elsewhere.

## How many independent clues?

I checked [Supplementary Data 10–14](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM3_ESM.xlsx) against [Supplementary Information §3.12.1, pp. 50–52](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM1_ESM.pdf#page=50).

* **Thirteen of the fifteen displayed biological process terms** in file 12 describe development of the kidney or related structures. All thirteen match exactly the same three genes, DCHS1, GREB1L and KIF26B. They are different descriptions of related developmental processes. Counting their names gives a misleading impression of replication.
* The broader reading in the paper links fourteen terms and seven genes to the kidney. The four additional genes, SCAP, SHANK2, SLC6A4 and ADSL, appear together in the term for response to a nutrient. The supplement discusses kidney functions for each. This is a plausible biological extension beyond the thirteen explicitly renal terms. Applying a comparable search for other organ functions could yield other interpretations.
* All fifteen rows in the kidney table have a reported false discovery rate value of **1**. The same holds for all 45 displayed rows in the three companion tables. None clears a 5% threshold after the reported multiple-testing adjustment. A value of 1 in that column does not mean certainty that the biological idea is false.

| Workbook list | Variant rows | Effective gene list in the test | Different sets of matching genes in 15 rows | Genes across those sets |
|---|---:|---:|---:|---:|
| Fixed in the ancient southern African sample | 490 | 375 | 9 | 21 |
| Also fixed across the comparison samples | 88 | 71 | 3 | 9 |
| Frequency difference above 0.5 | 52 | 42 | 9 | 15 |
| Frequency difference above 0.9 | 11 | 8 | 6 | 5 |

The workbook marks 88 distinct positions across 79 gene IDs for the second row. All 88 show frequency one in all three printed frequency columns. The supplement says 87 variants across 79 genes. For the first row I count 421 distinct numeric gene IDs where the article describes 420 genes. I could not resolve these count differences. The calculations use the displayed test inputs, which can include fewer genes after annotation and filtering.

## How sensitive is the kidney result?

The strongest explicitly renal term contains 67 genes. Drawing 71 genes from an effective background of 16,798 would give about 0.283 matches on average under uniform sampling. Three matches yield a nominal upper-tail probability of 0.002856. The small probability is reproducible and worth explaining. It addresses a single term before accounting for the search across terms.

I removed one of the three shared genes from the query while leaving the reference catalogue and terms fixed. Every renal term loses one match at once. I repeated this with two removed. These are sensitivity checks, with no suggestion that any gene should be discarded.

| Shared genes retained | Range of nominal probabilities over the 13 terms | Below 0.05 |
|---|---:|---:|
| 3 | 0.00286–0.00972 | 13 |
| 2 | 0.03180–0.06989 | 6 |
| 1 | 0.24143–0.34910 | 0 |

The underlying question is whether these particular changes altered water balance in a direction that improved survival or reproduction. A role for the gene in forming an organ does not supply that direction. A uniform draw from annotated genes also leaves open how gene length, mutation opportunities, sequence coverage and functional constraints affected entry into the variant list.

## Water access, facial development and rival histories

One of the four additional genes offers an instructive comparison. In a separate [ADSL experiment, Figure 3](https://doi.org/10.1073/pnas.2508540122), female mice carrying two human-like amino acid residues made more early visits to a water source under restricted access. The researchers did not see the same difference in males. Early access to a drinking station and conserving water in the body are different outcomes. Neither the competition experiment nor the enrichment table tells us how ancient people organised access to a spring.

The same standard matters for the face. File 13 has three neural crest terms with exactly the same three matching genes, BMP4, LAMA5 and SEMA5B. The table supplies no measurements of [brow projection](../face/REPLICATION.md), no direction of effect on facial shape and no comparison of impact exposure. I would give these developmental leads the same exploratory status as the kidney and ultraviolet-response leads.

For the Cape around 100,000 years ago, I would reconstruct repeated journeys between fresh water, marine food and inland prey. The [distribution of possible water sources](../ecology/BYPASS.md) and [evidence of inland springs](../ecology/SPRINGS.md) give reasons to take both the coast and interior seriously. A household that could negotiate another night's stay might cross the same dry stretch as one carrying more water. Greater physiological endurance could expand the value of either strategy. The genetic summaries cannot tell us which households moved, which learned to travel by sea, or who could refuse them a landing.

## Reproduce the audit

Run `sh replay_kidney.sh` here with curl, uv and Lean via elan. The [runner](replay_kidney.sh) downloads and checks the published workbook or reads it from `GENOME_BOOK`. [Python](kidney.py) searches candidate effective list sizes from one through the number of variant rows. For each size n and term size K it infers the nearest integer background N from the printed expectation nK/N, then checks every displayed expectation and exact hypergeometric tail within 10⁻¹⁰. Each sheet gives one compatible pair in this search. The inferred background is 16,797 for file 11 and 16,798 for the others. All 60 nominal probabilities agree within 5 × 10⁻¹³. I read the adjusted values directly. The full set of tested terms would be needed to reproduce that adjustment.

[Output](kidney.txt) · [Enumeration and complement tests](test_kidney.py) · [Lean checks of the strongest renal tail and two deletion thresholds](Kidney.lean). The arithmetic is conditional on the reconstructed inputs. It cannot verify gene function or natural selection.
