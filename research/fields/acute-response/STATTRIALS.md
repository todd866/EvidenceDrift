# Whose survival did the statin trials measure?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSTATTRIALS.md). Please use public evidence only.

A [Christmas Day image investigation](STATGEL.md) led us through a [citation](STATCONTROL.md) to a [survival review](STATPOOL.md). The gel contributes no patients to the review. We checked the randomised evidence independently and found a different problem. **One row combines the size of a randomised trial with survival medians for a group selected after treatment began.**

## The missing treatment decision

[Hus et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3168480/) randomised 91 people with myeloma. Later, some received high-dose treatment with a stem cell transplant.

| Subsequent course | Lovastatin arm | Control |
|---|---:|---:|
| Assigned | 49 | 42 |
| Transplanted | 18 (36.7%) | 4 (9.5%) |
| Remaining without transplant | 31 | 38 |
| Median overall survival without transplant, months | 49 | 39.5 |
| Median including the transplant pathway, months (Figure 2a) | 47.5 | 36.5 |

[Farooqi et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6301687/) give 49/42 alongside 49 and 39.5 months. The first pair describes everyone assigned. The second describes 69 people. A reader cannot recover the distinction from that row.

If response or fitness influences who gets a transplant, restricting both groups to those who went without can select different prognoses. The effect of assignment with subsequent care available, the effect under a policy of no transplant, and the observed contrast among people who went without are three separate questions. The last contrast alone cannot identify either causal effect. Even perfect measurement of survival leaves this problem.

The review estimated the Hus hazard ratio from a curve. The primary paper's Figure 2a includes the transplant pathway. **The mismatched medians do not establish that the pooled hazard ratio used the wrong patients.** Dropping the row entirely leaves the overall inference intact.

## Ten trials versus three

The [2023 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10473877/) includes Han, Kim and Lee in its overall survival forest plot (418 participants by 2018 arm counts). All three point estimates agree with the 2018 forest plot. The fourth trial outside the 2018 curve reconstruction set was [LUNGSTAR](https://pubmed.ncbi.nlm.nih.gov/28240967/), with 846 participants and both limited and extensive disease. The other six were El-Hamamsy, Lim, Hong, Hus, Konings and Kawata. The 2018 authors digitised survival curves for those six (references 16–21). None appears in the later overall survival pool.

The later review restricts cancer types by screening practice and disease stage. Its introduction cites Kawata. The overlap is consistent with differences in eligibility and availability of hazard ratios. We cannot assign individual exclusion reasons from the overlap.

| Random-effects reconstruction | Death hazard ratio (95% CI) |
|---|---:|
| Three shared trials, 2023 bounds | 0.954 (0.764–1.191) |
| Ten trials, 2018 Table 1 | 0.938 (0.851–1.035) |
| Ten trials, 2018 Figure 2 approximation | 0.940 (0.850–1.039) |
| Figure approximation excluding Hus | 0.946 (0.853–1.048) |
| Four outside the curve reconstruction set | 0.994 (0.884–1.118) |
| Six reconstructed from curves | 0.829 (0.674–1.021) |

These are sensitivity analyses of overlapping sets. Cancer type, treatment and size vary across sets. The split cannot isolate a digitisation effect. None establishes a survival benefit or rules out benefits in specific populations.

## Three checks on the published numbers

* The ten Table 1 arm totals are 846, 68, 50, 269, 244, 114, 91, 106, 30 and 83. They sum to **1,901**. The abstract and results say **1,881**. The 22 transplants alone cannot reconcile a gap of 20. We lack a trial-by-trial accounting of the analysis population.
* Lee and El-Hamamsy change from 0.97 and 0.95 in Table 1 to 1.03 and 1.05 in [Figure 2](https://doi.org/10.1371/journal.pone.0209486.g002). These look like reciprocals. [Lee's original Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC5654166/) give 1.03 for death. We used the plotted points and reciprocated the table interval bounds for these two rows because the plot clips digits. This recovers the reported pooled 0.94 (0.85–1.04) and approximately 1.7% heterogeneity versus 1.8% reported.
* Lee pairs death and progression hazard ratios with p values of 0.466 and 0.898. The corresponding two-sided log-Wald approximations from their intervals are 0.919 and 0.208. The same paragraph separately gives survival comparisons of 0.930 and 0.240. The interval check warrants clarification of which tests the authors used.

The [checker](stattrials.py) pins the source files, parses the table and uses the [same log-scale DerSimonian–Laird calculation](statpool.py) throughout. Figure readings are manual. We did not re-digitise patient survival curves or reconstruct individual records.
