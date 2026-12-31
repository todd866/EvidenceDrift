# Who was still well six weeks later?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPRIME_PATHS.md). Please use public evidence only.

Giving clinicians a genetic test report changed antidepressant prescribing in [PRIME Care](https://pmc.ncbi.nlm.nih.gov/articles/PMC9277497/). The estimated proportion prescribed a drug classified as having no drug–gene interaction rose from 25.7% to 59.3%. The trial found a smaller improvement in depression remission across visits, an adjusted 2.8 percentage points (95% CI 0.6 to 5.1). At week 24 alone the difference was 1.5 points (−2.4 to 5.3).

Both groups underwent testing. Usual care could start immediately and received results after 24 weeks. Guided clinicians were asked to wait for results to discuss with patients. This comparison tests the workflow of releasing the report early. It cannot separate the proprietary ranking from the timing and discussion of results. [PETRUSHKA](PETRUSHKA.md) faces a related problem.

## What the trial counted

The [trial PDF, flow diagram and Table 4](https://www.genomes2people.org/wp-content/uploads/2022/07/20220712_G2V_JAMA_Oslin_PGxMajorDepressiveDisorder.pdf) give the following counts of participants with PHQ-9 scores of 5 or lower.

| Randomised arm | Week 4 | 8 | 12 | 18 | 24 | Total remission visits |
|---|---:|---:|---:|---:|---:|---:|
| Guided (966) | 86 | 121 | 131 | 119 | 130 | 587 |
| Usual care (978) | 72 | 95 | 92 | 105 | 126 | 490 |

That is **10.66 extra documented remission visits per 100 randomised participants** over five scheduled assessments. People can contribute repeatedly. Visits are unequally spaced, so this cannot be read as days well. There were 788 and 759 unobserved slots respectively. If none of the missing guided slots were positive, 105 additional positive control slots would erase the raw advantage. This one-sided stress test concerns a hypothetical complete record. It leaves the documented count and the trial's adjusted analysis intact.

## A different meaning of persistence

[Hain et al.](https://doi.org/10.3389/fphar.2025.1658616) studied first remission in 1,764 participants after applying visit and censoring rules. The adjusted hazard ratio was 1.27 (95% CI 1.05–1.53), or 1.24 (1.03–1.49) without the visit-date restriction. The authors found no detectable change in the hazard ratio over time (p = .931). They explicitly acknowledge that later relapses fall outside this analysis. Eight authors disclosed employment by Myriad Genetics.

[GeneSight's account](https://genesight.com/blog/prime-tte-post-hoc/) describes a 27% advantage in reaching remission at any given time. The hazard comparison concerns people still at risk of a **first** event. After a first remission, a patient can relapse without that changing their contribution to the first-event result. A stable hazard ratio need not mean the same patients stayed well, or that 27% more patients were well at six months.

## How little would have to change?

Define success as documented remission at **both** weeks 18 and 24 per randomised participant. Missing either visit fails the documentation criterion. Even two positive visits cannot establish uninterrupted recovery.

| Synthetic history | Guided at both visits | Usual at both visits | Difference |
|---|---:|---:|---:|
| A | 70 | 65 | +0.60 points |
| B | 65 | 70 | −0.43 points |

Moving five week-24 remission labels in each arm between people who had remitted before flips the result. Both examples preserve each synthetic person's attendance, all binary response outcomes, remission through week 18 and time of first remission. They also match every reported visit count used above. First remission counts in these examples are (86,80,65,30,11) and (72,80,65,30,21). They are constructed, not estimated. Neither example fits the actual survival curve or reconstructs participant records. Holding dates, baseline covariates and censoring fixed across these examples would leave a first-event analysis unchanged.

The guided arm wins this comparison if its fraction of week-18 remitters also documented in remission at week 24 exceeds **87.15% of the corresponding usual-care fraction** (rounded threshold, positive control fraction). This follows from comparing 119 times the guided fraction divided by 966 with 105 times the control fraction divided by 978. That conditional fraction includes follow-up availability. It is descriptive because week-18 remission occurs after randomisation.

Using just the original visit margins gives a sharp difference range of −10.74 to +12.32 percentage points. Additional linked observations could narrow it. The simplest useful publication would be two three-by-three tables crossing remission, nonremission and missing at weeks 18 and 24, one per arm. No individual records are needed.

## Checks

[Lean](PrimePaths.lean) proves the overlap condition, comparison threshold and tipping count. If P people previously remitted, B remitted at week 18, L at week 24 and F first remitted at week 24, the overlap runs from max(0, L−F+B−P) to min(B, L−F) before any further attendance constraints. [Python](prime_paths.py) checks the linked PDF hash and printed margins and constructs feasible histories for every whole-number overlap from 0 to 119 and 0 to 105. Check with Lean 4.36.0 and `python3 prime_paths.py PATH_TO_TRIAL_PDF` with Poppler installed.
