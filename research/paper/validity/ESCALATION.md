# When does a poor early response justify a change?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FESCALATION.md). Please use public evidence only.

A practical test of a treatment decision appears in [A BETTER FIT](https://pmc.ncbi.nlm.nih.gov/articles/PMC12092266/). Everyone began with behavioural treatment. After four weeks, people who had lost less than 2% of their initial weight faced a new choice. The trial randomised 76 of these early nonresponders to continue behavioural treatment with either phentermine or placebo, 38 per arm. This creates a comparison at the same decision point, which our case report search could not supply. It tests escalation within care, without requiring a clinician to violate a guideline.

The [abstract](https://pubmed.ncbi.nlm.nih.gov/40055520/) describes 147 completing the run-in. The [registry](https://clinicaltrials.gov/study/NCT03779048?tab=results) lists 147 enrolled and 134 with a week-zero weight. The article's results and flow diagram describe 131 entering phase two, including 55 early responders and the 76 randomised participants. Use the population relevant to the question. Adding the three group sizes in the first registry table would count the randomised subset again.

## What randomisation resolves

At 24 weeks after randomisation the estimated weight loss was 5.9% with medication and 2.8% with placebo. The difference was 3.1 percentage points (95% interval 1.1–5.1), reproduced by subtraction of the reported arm means. The interval was read from the source, not re-estimated. In [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12092266/) mean systolic blood pressure rose 6.6 mmHg in the medication arm and fell 0.7 mmHg with placebo. The paper discusses missing vital signs. A rule optimised for short-term weight loss cannot supply a net clinical judgment without a way to value other outcomes and their uncertainty.

Hold the phase-two composition fixed at 76/131 early nonresponders. Under consistent interventions, no spillovers and an unchanged course for early responders, the estimated gain from adding medication only for nonresponders versus adding it for nobody is **1.80 percentage points of additional mean weight loss** (scaled interval 0.64–2.96). This uses placebo as the no-active-addition comparator. It does not estimate a different clinic's responder mix or include those who never entered phase two.

## What remains unidentified

Compare selective addition with giving the drug to everyone. The two policies now differ only for the 55 early responders, whose drug effect was not randomised here. If their mean benefit were one percentage point, universal addition would gain another 0.42 points overall. If their mean effect were minus one point, selective treatment would win by the same amount. These are algebraic witnesses, not clinical estimates. Neither alters the observed comparison. Comparing treated nonresponders directly with untreated early responders confounds treatment with early response. Even randomising both broad groups would not by itself establish that 2% was the best possible cutoff.

[Lean](Escalation.lean) proves the identification of selective versus no addition from the observed stratum totals, constructs opposite rankings of universal versus selective addition with the same observed inputs, and gives the condition for selective addition to be weakly best of these three policies. The proof uses unrestricted integer totals on a common scale, with higher values preferred. It assumes the stratum quantities as inputs. It does not prove those causal or measurement assumptions, a patient's response or a prescribing recommendation. [Recalculation](escalation.py) and Lean 4.36.0 output.

## Why the first field misses the decision

Among the [264 results postings](POSTED.md), 77 had a multigroup estimate with both interval limits somewhere in a primary table, versus 73 in the first primary table. We checked all four exceptions. These are table-level checks on the structured record. The number of abstract matches that would change if every primary outcome were screened remains unknown.

| Trial | What the first table covers | First interval-bearing primary table |
|---|---|---|
| [INSPIRE](https://clinicaltrials.gov/study/NCT02609386?tab=results) | Participants with an event | 2 of 2, time to event. The [linked interim article](https://pubmed.ncbi.nlm.nih.gov/32738599/) focuses on immune infiltration. |
| [KEYNOTE-355](https://clinicaltrials.gov/study/NCT02819518?tab=results) | Adverse events in part one | 3 of 8, progression-free survival. The [later article](https://pubmed.ncbi.nlm.nih.gov/35857659/) reports overall survival HR 0.73 in the CPS ≥10 subgroup versus 0.89 in the total population. The latter was not formally tested. |
| [Nilotinib in Parkinson disease](https://clinicaltrials.gov/study/NCT03205488?tab=results) | Tolerability | 2 of 2, safety. The [paper](https://pubmed.ncbi.nlm.nih.gov/33315105/) distinguishes the two. |
| [A BETTER FIT](https://clinicaltrials.gov/study/NCT03779048?tab=results) | Weight loss before allocation | 6 of 6, randomised phase-two weight loss. |

A registry reader needs to distinguish the phase, eligible population and decision time even when the first and last tables name the same physical measurement.
