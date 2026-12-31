# A registry check that passed and a paper that did not

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FDUALITY.md). Please use public evidence only.

Of 187 primary comparative intervals, 123 from 56 trials allowed an unambiguous comparison between two common screening rules. In 66 analyses the two-sided 95% interval excluded the reference and p was below 0.05. In 56 the interval included it and p was above 0.05. One gave opposite decisions. **One of the two controls selected for agreement also contained a discrepancy when checked against the paper.** Agreement between fields in one source is a weak test of fidelity to another.

The [plan](DUALITY_PLAN.md) preceded the discrepancy search and followed earlier checks on these same records. We excluded 41 other confidence levels, 20 without p and three boundary cases. Trial counts overlap. A first parser missed the plural wording of a stratified Cox model. Applying the planned unit reference to that field added one concordance without changing either control. This is an audit of printed summaries, with no independent access to original measurements.

## Knee pain, a control selected for agreement

The [12-month trial report](https://pmc.ncbi.nlm.nih.gov/articles/PMC10953019/) specifies unpaired t tests for between-group scores. The abstract, results and Table 4 report KOOS-Pain means of 78 and 77.8 at 12 months. The abstract and results give p = 0.69. Tables 2 and 4 supply group sizes and standard deviations. The current [registry](https://clinicaltrials.gov/study/NCT04351087?tab=results) gives the same p with different means and a six-month label.

| Source | Platelet-rich plasma, n = 23 | Microfragmented adipose tissue, n = 26 | Recomputed difference (95% interval) | Two-sided p |
|---|---:|---:|---:|---:|
| Paper, 12 months | 78 ± 17.9 | 77.8 ± 19.3 | 0.20 (−10.54 to 10.94) | 0.9703 |
| Registry, labelled six months | 79.95 ± 17.86 | 77.78 ± 19.33 | 2.17 (−8.57 to 12.91) | 0.6863 |

These calculations use a pooled t test. Welch gives 0.9701 and 0.6849. Even allowing 78 to have been rounded to the nearest whole point, the largest absolute gap compatible with ordinary rounding is 0.75. Combining that gap with the smallest compatible standard errors and a lighter-tailed normal distribution gives a conservative lower bound above 0.887 for either two-sided t-test p. Rounding cannot produce 0.69.

The registry prints limits −8.57 and 12.92, within 0.01 of the pooled calculation. Table 4 at **six** months gives 85.5 and 82.2. A [separate six-month report](https://pubmed.ncbi.nlm.nih.gov/36147791/) describes 58 patients and gives 80.38 and 81.61. Transferring estimates across follow-up populations cannot resolve the inconsistency. The evidence does not determine which mean, time label or analysis generated the reported p.

Neither calculation rejects equality. Can the study establish equivalence? Using the registry's nine-point clinically important difference as a hypothetical symmetric margin, the 90% pooled intervals are −8.76 to 9.16 for the paper and −6.79 to 11.13 for the registry. Neither lies wholly inside ±9. This sensitivity uses rounded inputs. Nine points as a planning difference does not establish a prespecified equivalence margin. The observed 12-month sample includes 49 of 71 randomised participants.

## Tic severity, the discordant analysis

The [ecopipam registry](https://clinicaltrials.gov/study/NCT02102698?tab=results) pairs ANOVA p < 0.05 with a mean difference of +0.2045 and 95% limits −5.4871 and +1.2139. Its group changes are −5.6 and −3.4. The [publication](https://pubmed.ncbi.nlm.nih.gov/30192018/) gives a day-30 difference of −3.2 (−6.1 to −0.3), p = 0.033. Earlier [retrieval review](DOMAINS.md) correctly linked the endpoint. That match alone did not verify the numbers.

The registry interval has midpoint −2.1366. If it is symmetric around a t estimate with 38 degrees of freedom, its implied two-sided p is 0.20452, which rounds to the field labelled mean difference. This is a post hoc clue. We do not know the degrees of freedom or whether the test and interval address identical contrasts. This is a crossover trial. Marginal standard deviations cannot recover within-person covariance, period effects or model adjustments. The paper's negative estimate remains compatible with the reported direction of change in the two registry groups.

## PTSD, the second control

For combination therapy versus placebo, [registry analysis 1](https://clinicaltrials.gov/study/NCT03033069?tab=results) agrees with [Table 16 in the sponsor briefing hosted by FDA](https://www.fda.gov/media/187618/download#page=67) on −5.99, limits −9.79 to −2.19 and p = 0.0021. The registry labels week 12 and the briefing week 10. The [article abstract](https://pubmed.ncbi.nlm.nih.gov/40009045/) highlights −5.08 at week 10 against sertraline, a different comparator. The numbers corroborate one contrast while the timing labels need reconciliation.

## Boundary cases

* [Hearing handicap](https://clinicaltrials.gov/study/NCT02122458?tab=results) gives p = 0.05 with limits −8.66 to 9.56 and describes a rank transformation. The printed precision cannot distinguish which side of the threshold the unrounded value occupies.
* [Infusion set failure](https://clinicaltrials.gov/study/NCT03433677?tab=results) gives a median contrast and both limits of 0.00 with a signed-rank p of 0.375. Rounded medians cannot reproduce signed ranks.
* [Severe sleep behaviour episodes](https://clinicaltrials.gov/study/NCT04006925?tab=results) gives a change contrast of −1.0, limits −3.5 to 0.0 and Mann–Whitney p of 0.09. The upper limit touches the reference.

[Screen](duality.py) · Counts and source IDs · [Recalculations](contrasts.py) · Output · [Tests](test_duality.py)

## Independent model reading

Gemini 4 Neon received the [registry summaries, abstracts and selected knee article passages](duality_review.py) in fresh sessions, without the threshold classifications, calculations or review. It obtained p ≈ 0.97 and 0.69 for the two sets of knee means and independently identified 0.2045 as a possible misplaced p-value in the tic study. It also used an unpaired approximation for the crossover data. We do not rely on that approximation. This second AI reading shares data sources and cannot replace independent clinical adjudication. Its input digests were 63cd5abbe7b9bf7c5cf3d2abba7b07f24ac6df05e4d50333eb9bcb2d17d1560b and c0d9ec65c768a39a8347b531e8ed40ee95034f544a7a7362d41bf9765446beea, respectively. The [knee XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10953019/fullTextXML) hash is checked in the reader.
