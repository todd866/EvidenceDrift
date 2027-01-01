# How many VIVRE remitters missed the trial's symptom threshold?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FVIVREREMIT.md). Please use public evidence only.

At least **29 of the 96** vortioxetine patients counted as remitters in the [abstract](https://pubmed.ncbi.nlm.nih.gov/37227402/) had an observed depression score above the remission cutoff in the [trial registry](https://clinicaltrials.gov/study/NCT04448431). That lower bound allows the two week 8 assessments to cover different people.

## Two answers from the same trial

The [supplement, Table 3](https://www.psychiatrist.com/wp-content/uploads/2023/05/23m14780-SM.pdf#page=4) reports these observed cases. Differences are unadjusted vortioxetine minus desvenlafaxine percentages. The p values come from the authors' models.

| Week 8 remission rule | Vortioxetine | Desvenlafaxine | Difference | Nominal p |
|---|---:|---:|---:|---:|
| Global clinical severity (CGI-S ≤ 2) | 96/295 | 71/286 | +7.72 points | .034 |
| Depression symptoms (MADRS ≤ 10) | 53/295 | 58/286 | −2.31 points | .485 |

The [paper](https://www.psychiatrist.com/read-pdf/47173) describes the first result as symptomatic and functional remission. The authors explain that the clinician's global rating incorporates functioning. It is a single judgement. Qualification did not require crossing separate symptom and functioning thresholds. The second result is inconclusive. The primary finding of noninferiority on **mean** MADRS change is a separate claim.

The registry version submitted 11 February 2022 lists MADRS remission and change in CGI-S. [Lundbeck's study report synopsis, pp. 2, 5–6](https://www.lundbeck.com/content/dam/lundbeck-com/masters/global-site/pdf/study-synopses/18498A%20-%20Integrated%20CSR%20-%20Synopsis%20-%20Redacted.pdf) lists the same endpoints and explicitly discusses the CGI-S cutoff and both results in August 2022, before journal publication. It calls the CGI-S result nominal. The registry snapshot and synopsis do not establish when the threshold was chosen. The main article acknowledges the MADRS result. The abstract foregrounds the more favourable definition.

## What the counts force

In the full analysis set of 309 vortioxetine patients, at most 53 global remitters could also meet symptom remission. At most 14 could lack a week 8 symptom score. That leaves at least 96 − 53 − 14 = **29** measured above the cutoff. For desvenlafaxine the corresponding minimum is 71 − 58 − 7 = **6**. If both observed samples coincide within each arm, the bounds rise to 43 and 13. The report does not give the cross-tabulation needed to count the actual disagreements.

## Could missing results erase the discrepancy?

Include everyone randomized, even those never treated. Assign every missing global result against vortioxetine and every missing symptom result in its favour. The smallest possible global advantage is 96/312 − 78/293. The largest possible symptom advantage is 70/312 − 58/293. Even then, the difference between those two treatment contrasts is **1,378/91,416, or 1.51 percentage points**.

| Population | Arm sizes | Smallest gap | Largest gap |
|---|---:|---:|---:|
| Full analysis | 309 and 293 | 2.56 | 16.40 |
| All treated | 310 and 293 | 2.21 | 16.66 |
| All randomized | 312 and 293 | 1.51 | 17.18 |

These are finite-sample bounds on percentage-point differences, not confidence intervals. The symptom contrast can change sign. The ordering of the two contrasts survives every binary completion. That does not establish a population-level interaction or tell us which judgement better describes recovery.

[Lean proof](VivreRemit.lean) checks the counting argument and all three lower inequalities under the stated count constraints. [Source and enumeration check](vivreremit.py) verifies the two PDF hashes, reads the supplement and registry, and enumerates 20,736 combinations of missing success counts for the randomized population. Page 6 of the synopsis was read visually. See also [what the trial measured about work](VIVREWORK.md).
