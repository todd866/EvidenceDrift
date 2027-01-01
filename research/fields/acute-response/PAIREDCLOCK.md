# How much does changing the survival endpoint change a breast cancer risk estimate?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPAIREDCLOCK.md). Please use public evidence only.

At five years the same 76-gene classification separated two groups by **22.9 percentage points for distant metastasis-free survival events and 14.4 points for death**. At ten years those gaps were 16.3 and 15.4 points. By then we could no longer establish which gap was larger without assumptions about missing follow-up.

We asked this after finding [relapse records under mortality labels](ILCOHORT.md). Here we used a separate cohort with both outcomes. [Desmedt et al.](https://pubmed.ncbi.nlm.nih.gov/17545524/) explicitly distinguish distant metastasis and death and report time dependence. Our contribution is a paired check of what remains identifiable when the endpoint changes. We found no endpoint substitution by the TRANSBIG authors.

## Follow the same people on different clocks

[TRANSBIG](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE7390) supplied 198 node-negative, systemically untreated cases. We kept the deposited Veridex categories fixed without refitting or selecting cutoffs. Each entry below is a Kaplan–Meier estimate of the probability of the indicated event. The gap subtracts Good from Poor.

| Event field | Poor (143), 5 y | Good (55), 5 y | Gap, 5 y | Gap, 10 y |
|---|---:|---:|---:|---:|
| Relapse-free survival (RFS) | 36.0% | 9.2% | 26.8 pp | 17.5 pp |
| Distant metastasis-free survival (DMFS) | 24.7% | 1.8% | 22.9 pp | 16.3 pp |
| Time to distant metastasis (TDM) | 24.0% | 1.8% | 22.2 pp | 21.3 pp |
| Death (OS) | 16.2% | 1.9% | 14.4 pp | 15.4 pp |

We calculated gaps before rounding. The TDM and OS estimates reproduce the source's rounded five-year survival percentages. We used the recorded event indicators as given. In particular, the TDM calculation follows Kaplan–Meier censoring conventions and does not estimate cumulative incidence accounting for competing death.

Of 36 DMFS events by day 1,826, 24 coincided with a death by that horizon. The other **12 people were followed alive beyond it**, all in the Poor group. Of 56 RFS events, 31 were followed alive beyond the horizon and one person's five-year vital status was unresolved. These counts describe recorded transitions. They do not imply that relapse is a minor outcome.

Resampling patients within profile, keeping every person's endpoints together, gave a five-year DMFS-minus-OS gap difference of 8.50 points (paired bootstrap 2.5th–97.5th percentiles 4.16 to 13.48). At day 3,652 it was 0.88 points (−4.34 to 5.13). These 5,000 resamples describe sampling variability under the empirical distribution. Kaplan–Meier estimation assumes non-informative censoring within profile. The Good group had just one observed death by five years.

## What follows without a censoring model?

At five years 6 Poor and 2 Good records are unresolved on both clocks. Poor has 35 recorded DMFS events and 23 deaths. Good has one of each. Allow every unknown to go either way, even allowing logically inconsistent pairs as an outer bound. The difference between the two risk gaps across these 198 people must lie between **+0.56 and +16.22 points**. Even the least favourable completion leaves the DMFS separation larger.

If death by five years must also count as a DMFS event, each unresolved pair can contribute zero or one extra event relative to death. The tighter bounds are 12/143 − 2/55 and 18/143 − 0/55, or **+4.76 to +12.59 points**. These are bounds on the realised cohort, not confidence intervals for future patients.

That changes a decision based on a fixed threshold. For any threshold above 29/143 and at most 35/143 (roughly 20.28% to 24.48%), the Poor group's five-year mortality fraction stays below the threshold and its DMFS event fraction reaches it, however follow-up resolves. This is an illustrative group-level rule. No treatment benefit or appropriate intervention threshold can be inferred from these untreated patients.

At ten years four Poor patients and no Good patients are known to have a DMFS event and remain alive beyond the horizon. With 15 and 10 doubly censored records respectively, assigning only four additional event-without-death outcomes to Good can flip the sign. These ten-year completions are compatible with the recorded follow-up. One further Good record with a DMFS event and unresolved vital status can be completed as a death in either example.

[Lean 4.37.1](PairedClock.lean) checks the count inequalities, threshold implication and opposite-sign examples conditional on the inputs. It does not check the clinical coding, the estimator or the transfer of these bounds to other cohorts.

## A second cohort

In [GSE42568](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE42568), 104 tumour records have both endpoints. We excluded 17 records missing both. At five years 10 of 41 RFS events had documented follow-up alive past the horizon, two had unresolved vital status and 29 had died. Estimated RFS event risk was 40.2% versus 29.2% mortality, a difference of 11.05 points (paired bootstrap 5.26 to 17.40). This checks the endpoint distinction only. It does not validate the Veridex score or the DMFS result.

The [aggregate checker](pairedclock.py) takes the [TRANSBIG matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE7nnn/GSE7390/matrix/GSE7390_series_matrix.txt.gz) and [second matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE42nnn/GSE42568/matrix/GSE42568_series_matrix.txt.gz) in that order. It pins both hashes, verifies the inputs used in Lean and compares each original Kaplan–Meier calculation with SciPy.
