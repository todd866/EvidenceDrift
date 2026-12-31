# When does changing the evidence source change the estimated benefit?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FCOVERAGE.md). Please use public evidence only.

For four antidepressants the journal synthesis gave a larger average benefit than the FDA synthesis under broad dose criteria. Most of the difference disappeared when we compared the same twelve trials, even before changing any dose-specific effects. One drug programme accounted for much of the coverage difference. Its journal coverage also separated early dose-finding trials from later efficacy trials.

This is a reanalysis of the [published review](https://doi.org/10.1371/journal.pmed.1003886) and [S7 workbook](https://doi.org/10.1371/journal.pmed.1003886.s018). We use the authors' trial extractions. The original comparison reproduced the authors' pooled estimates. They had already identified publication differences by drug. We ask how unusual the coverage contrast looks under different assumptions about which trials could reasonably exchange places. The [plan](COVERAGE_PLAN.md) followed inspection of the original results. The dose-conditioned analysis below was added after seeing the first enumerations.

## Hold the numbers fixed and change which trials are visible

The broad criteria retained 29 of the review's 30 trials. The FDA pool gave Hedges' g of 0.2434, with positive values favouring the drug. Retaining only the 24 with journal counterparts increased it to 0.2727. We kept each FDA estimate and its standard error unchanged and re-estimated heterogeneity in each subset. The actual journal pool gave 0.2918 from 23 entries because one article combined two trials. The total gap of 0.0484 includes the coverage shift of 0.0293 and a further 0.0191 associated with pooling, weights and reported estimates. This decomposition depends on the sequence of substitutions.

| Drug | Trials represented | FDA, all | FDA, represented | Journals |
|---|---:|---:|---:|---:|
| Desvenlafaxine | 8/9 | 0.242 | 0.254 | 0.306 |
| Levomilnacipran | 5/5 | 0.302 | 0.302 | 0.293 |
| Vilazodone | 2/6 | 0.158 | 0.284 | 0.284 |
| Vortioxetine | 9/9 | 0.281 | 0.281 | 0.292 |

Removing vilazodone reduced the coverage shift to 0.0057. The total difference remained 0.0269. Omitting each of the other drugs in turn left coverage shifts from 0.0354 to 0.0442. The direction reversed for the comparison of sources within levomilnacipran. These separate placebo comparisons cannot rank treatments for a patient.

## Is the difference unusual?

| Subsets of FDA estimates | At least the observed increase | Mean shift | Range |
|---|---:|---:|---:|
| Any 24 of 29 | 1,004 / 118,755 | 0.00004 | −0.0513 to +0.0437 |
| Same number for each drug | 3 / 135 | 0.01442 | −0.0017 to +0.0301 |
| Same number for each drug and narrow-dose eligibility | 3 / 7 | 0.02622 | +0.0201 to +0.0301 |

These are exact counts for specified reference sets. They have no automatic interpretation as probabilities of publication bias. The third row fixes inclusion of both later vilazodone studies. The only remaining choice is which of seven desvenlafaxine trials outside the narrow criteria to omit. All seven selections increase the pooled estimate. Conditioning this tightly can also remove the selection process of interest.

Under equal trial weights the overall increase was 0.0337. Shifting only the drug shares while preserving each drug's full mean accounted for 0.0164, and the remaining within-drug change for 0.0172. Fixed inverse variance weighting gave a shift of 0.0238. For a descriptive uncertainty check we drew 20,000 trial resamples within drug, keeping each trial's observed journal status with it. The middle 95% of random-effects shifts was 0.0101 to 0.0540. In 1,728 samples a drug disappeared entirely from the represented subset. The resampling describes sensitivity to the extracted trials with their observed publication patterns. It cannot recover patient-level uncertainty or unseen programmes.

## What the dose rule selects

The [FDA summary review, Tables 2–4](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2011/022567Orig1s000SumR.pdf#page=9) identifies vilazodone 245–248 as phase II dose-finding trials. Studies 04 and 07 were phase III efficacy trials. The first four are absent from the journal pool and outside the narrow rule. The last two are present under both rules. No within-phase comparison can disentangle those features for this drug.

| Common 12 trial identifiers | FDA | Journals | Difference |
|---|---:|---:|---:|
| Broad estimates on those identifiers | 0.3164 | 0.3189 | +0.0025 |
| Narrow estimates | 0.3294 | 0.3313 | +0.0020 |

Five inputs changed in each source in the second row. The identity of the trials already explains why these two pooled estimates converge under this order of restriction. It does not establish that the restrictive question is preferable. A review of approved dosing and a review of unsuccessful development attempts have different targets.

A separate extraction check found a concrete failure of representation. The workbook stores trial 247's dose in cells C18 and E17 of the first two sheets as Excel serial 44336 formatted as a date, 20 May 2021. FDA Table 2 gives a flexible **5–20 mg/day** range. We verified the underlying XML and date format. We used sheet membership for eligibility and never parsed this cell into a dose. The stored date does not alter the reproduced effects. A new pipeline deriving eligibility directly from this field would need to reconcile it with the source.

This four-drug check does not measure the clinical consequences of [sponsor enrichment](SELECTION.md) in a different registry sample. It demonstrates that changing retrieval can move an effect estimate and that a reasonable change to the clinical question can nearly eliminate that gap.

[Enumeration](coverage_shift.py) · All weighting and omission checks · [Scalar reference test](test_coverage_shift.py) · [Dose checks](dose_check.py) · Output
