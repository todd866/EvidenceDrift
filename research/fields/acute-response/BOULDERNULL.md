# How often does the apparent trade-off survive shuffling therapy labels?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBOULDERNULL.md). Please use public evidence only.

**About one time in three, shuffled data produced a result at least as striking as ours.** The [original comparison](BOULDERCHOICE.md) found that the model with stronger shrinkage (penalty 10 versus 1) forecast depression scores more accurately yet chose treatments with worse estimated outcomes in 66 of 100 partitions. We can reproduce that count. It offers little evidence that improving prediction actually harmed treatment choice in this trial.

| Assignment of therapy labels | Median count out of 100 | At least 66 for the original pair | At least 66 for any ordered pair |
|---|---:|---:|---:|
| Shuffle across all observed outcomes | 51 | 168/499 (33.7%) | 223/499 (44.7%) |
| Shuffle within five-point baseline MADRS bands | 49 | 171/499 (34.3%) | 226/499 (45.3%) |

Each shuffle kept each person's baseline symptoms and ten-week depression score together. We reassigned the 72 bouldering psychotherapy and 68 group CBT labels among those with observed outcomes, holding counts fixed within each shuffle group. We refit all four models on the same 100 five-fold partitions of 156 participants, excluding 16 missing outcomes from fitting and scoring. The [code](bouldernull.py) first checks every observed prediction error and adjusted policy estimate against the earlier implementation to absolute tolerance 1e-8.

Why can the count get so high? A chance association between a symptom profile and a therapy label survives across overlapping training sets. Repartitioning does not give us a new trial. The last column also allows the analyst to choose among 12 directions of comparison after seeing the results. It illustrates the extra room for selection within this particular set of models.

The [trial](https://doi.org/10.1111/bjc.12347) used three arms and balanced assignments by minimization. The [two-arm deposit](https://doi.org/10.5281/zenodo.5645184) cannot reconstruct the allocation sequence, site, wave and sex balancing. The five-point bands are our sensitivity check. Neither scheme yields an exact trial p-value. Shuffling can also remove an overall treatment effect, so this does not isolate individual variation in benefit.

This checks our exploratory analysis. It does not overturn the original trial's comparison of therapies. A stronger test would freeze both rules before evaluating their decisions on independent randomized patients.
