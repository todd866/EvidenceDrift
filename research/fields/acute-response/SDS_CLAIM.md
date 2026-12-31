# How often did a symptom result carry over to disability?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSDS_CLAIM.md). Please use public evidence only.

In 35 major-depression trial records we could match 59 reported treatment comparisons across two scales. **Of 26 comparisons with a symptom p value below .05, seven (27%) did not cross that threshold on disability.** The only comparison crossing for disability alone favoured placebo.

The distinction matters when a summary of a trial moves from "depression scores improved" to "people functioned better". These counts measure what the reported tests support at a common threshold. They cannot distinguish no benefit from an imprecisely measured benefit.

## Matched tests

We used the [42-record registry sample](SDS_REGISTRY.md) and matched the same pair of arm titles at the same reported time on the Montgomery–Åsberg Depression Rating Scale (MADRS) and Sheehan Disability Scale (SDS). The sample includes adjunctive drugs and active comparators. Each dose comparison enters once. When individual domains were analysed separately we took the SDS total test. This matters in [NCT01000805](https://clinicaltrials.gov/study/NCT01000805?tab=results), where the work item gives .112 and the total .019.

| Comparison set | Both | Symptoms only | Disability only | Neither |
|---|---:|---:|---:|---:|
| All 59 | 19 | 7 | 1 | 32 |
| Excluding two records with arm-link problems | 18 | 6 | 0 | 32 |
| One comparison per record only | 8 | 2 | 0 | 9 |
| Same reported N by arm | 9 | 3 | 1 | 6 |
| Different N in at least one arm | 10 | 4 | 0 | 26 |
| Both 95% intervals available, using exclusion of zero | 18 | 7 | 1 | 31 |

Each row after the first is a separate check. Some trials share a placebo arm across doses. Counting each record once and asking whether *any* test on each scale crossed gives 15 both, four symptoms alone, zero disability alone and 16 neither. Different doses can produce the two crossings.

## The eight discordant comparisons

All eight compare the named treatment with placebo, including placebo added to background treatment where applicable.

| Trial | Treatment | MADRS p | SDS p |
|---|---|---:|---:|
| [00105196](https://clinicaltrials.gov/study/NCT00105196?tab=results) | Aripiprazole | <.001 | .075 |
| [00969709](https://clinicaltrials.gov/study/NCT00969709?tab=results) | Levomilnacipran ER 40 mg | .0186 | .1687 |
| [01153009](https://clinicaltrials.gov/study/NCT01153009?tab=results) | Vortioxetine 20 mg | .023 | .427 |
| [01153009](https://clinicaltrials.gov/study/NCT01153009?tab=results) | Duloxetine 60 mg | <.001 | .078 |
| [01469377](https://clinicaltrials.gov/study/NCT01469377?tab=results) | Cariprazine 2–4.5 mg | .0114 | .1140 |
| [01727726](https://clinicaltrials.gov/study/NCT01727726?tab=results) | Brexpiprazole | .0078 | .1334 |
| [01727726](https://clinicaltrials.gov/study/NCT01727726?tab=results) | Quetiapine XR | .6642 | .0237 |
| [02196506](https://clinicaltrials.gov/study/NCT02196506?tab=results) | Brexpiprazole | .0074 | .3331 |

In Delphinus the disability changes were −0.32 on quetiapine and −0.74 on placebo. Both improved on average. The difference of +0.42 (95% CI +0.06 to +0.78) favours placebo. A classifier that checks only the p value would lose the direction. We used the [European comparison mapping](SDS_PAIRS.md) for brexpiprazole and the [trial report](https://pmc.ncbi.nlm.nih.gov/articles/PMC4047313/) for the incomplete MADRS arm link in NCT01034462.

## How much could the missing tests matter?

Six records supplied 12 MADRS tests without matching SDS tests. Only two crossed .05, both in [NCT00876343](https://clinicaltrials.gov/study/NCT00876343?tab=results). One further record supplied neither. These are missing comparisons in the selected registry outcomes, even though disability scores were reported.

If each of the 12 had one corresponding disability test, **7–9 of 28 symptom crossings (25–32%)** would lack a disability crossing under every completion. But the disability-only count could range from one to eleven. The apparent predominance of symptom-only results could reverse. No reason for nonreporting is inferred.

This is a descriptive audit of the posted p values. The studies use different multiplicity procedures and statistical plans. [NCT00905424](https://clinicaltrials.gov/study/NCT00905424?tab=results) explicitly used .10, so both its tests cross the planned cutoff and neither crosses .05. Selecting on primary MADRS itself favours symptom-focused studies. Different significance calls do not test whether treatment effects differ. See the [paired analysis](EP_SCALE.md) for why the scale and covariance matter.

[Python](sds_claim.py) checks the registry cohort digest and matches tests from the same input as the [extractor](sds_registry.py). The live registry may change. [Lean](SdsClaim.lean) checks the missing-test bounds conditional on the extracted counts. These are trial-level summaries. They do not show which individuals regained their ability to work.
