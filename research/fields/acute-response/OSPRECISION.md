# Can a registry give a cancer trial nearly four times its statistical weight?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOSPRECISION.md). Please use public evidence only.

The BRIGHTER trial compared paclitaxel with and without napabucasin in 714 patients with advanced gastric or gastroesophageal junction cancer. The [registry, first outcome](https://clinicaltrials.gov/study/NCT02178956?tab=results) and the [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9433958/) agree on the treatment hazard ratio (1.01), medians (6.93 and 7.36 months) and P value (0.8596). They disagree on the upper limit.

| BRIGHTER overall survival | 95% CI | Minimum deaths implied after rounding |
|---|---|---:|
| ClinicalTrials.gov | 0.86–1.02 | 1,869 |
| Final paper | 0.86–1.20 | 522 |

The final analysis reports **565 deaths**. The [2018 conference summary](https://www.esdo.eu/fileadmin/default/esdo/Slide_Deck/ASCO_June_2018_english.pdf#page=12) also gives 1.20. A digit transposition is plausible. Both intervals include one. Neither changes the trial's null conclusion.

An extractor that keeps the point estimate and infers the standard error from the full log interval would assign **3.81 times the inverse-variance weight** using the registry limits. That is a ratio of unnormalised fixed-effect weights, calculated as [log(1.20/0.86) / log(1.02/0.86)]². We have no evidence a published synthesis actually did this.

## What else triggered the screen?

The [registry API](https://clinicaltrials.gov/data-api/api) returned 1,610 records for cancer, phase III, results posted and overall survival. We found 1,150 hazard-ratio analyses under titles containing the phrase “overall survival”. We excluded 119 without the specified two-sided 95% interval, five with unusable limits and 15 without a suitable pair of groups or participant unit. This left **1,011 comparisons from 684 records**. They include repeated analyses and subgroups.

Five intervals initially implied more events than listed participants. Three cleared after permitting rounding (NCT00976911, NCT00281918 and NCT03829462). That left BRIGHTER and one instructive false alarm.

[ATALANTE-1](https://clinicaltrials.gov/study/NCT02654587?tab=results) lists 80 and 38 participants under the secondary-resistance outcome. Its second analysis explicitly describes a broader population. The [trial report](https://www.annalsofoncology.org/article/S0923-7534%2821%2904430-6/fulltext) places HR 0.86 (0.62–1.19) in all 219 participants. The required minimum of 140 is compatible with 219. A join on outcome and group IDs alone silently assigns the wrong population.

## A separate test for intervals that are too wide or asymmetric

We also checked whether HR² could equal the product of the two limits after allowing all three values to round. **25 comparisons in 17 records** failed this symmetry check, including BRIGHTER. This exploratory check was added after seeing the BRIGHTER discrepancy. Asymmetric methods can legitimately fail it. We have not adjudicated all 25.

The largest absolute log discrepancy was [CheckMate 577, second outcome](https://clinicaltrials.gov/study/NCT02743494?tab=results). Its stratified Cox entry gives HR 0.85 (95% CI **0.070**–1.03). The log midpoint would imply HR 0.269. Holding HR and the upper endpoint fixed gives a lower endpoint of 0.701. [ASCO](https://www.asco.org/abstracts-presentations/243683) reports the same HR, P value and corresponding rounded medians, with **95.87%** limits 0.70–1.04. The different confidence level matters. The agreement supports a decimal error without establishing an exact replacement interval.

## Scope and reproduction

Under the [single-event Cox information bound](TAREBOUNDS.md), each death contributes at most ¼ unit of treatment information. For an ordinary model-based log-Wald interval with limits L and U, the minimum death count is the ceiling of (4z / log(U/L))². We round z down to 1.9599, widen each limit by half its last displayed unit and allow every participant to die. Other estimators, non-Wald intervals, suppressed trailing zeros and population mismatches complicate interpretation. We did not verify every model. The counts describe screening flags, not a prevalence of bad trials.

[Checker](osprecision.py) uses ClinicalTrials.gov v2.0.5, data timestamp 2026-12-29T10:00:05, retrieved 2 January 2027 Perth time. The directory argument holds the aggregate API pages. The --fetch option requests a current snapshot and --review prints all symmetry candidates. Future registry edits can change the output. SHA-256 of sorted comparison tuples was 5ff08598584de255dcb70051a757bcd7da6f03dd32b052d94805298c88d37bec and of sorted symmetry flags was 70cc862ebc3d23d1b326d450d96a84eb27aafdcb6474f1ca61f9b16a743f0496.
