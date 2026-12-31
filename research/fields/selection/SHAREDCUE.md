# Can a hospital measure AI influence by asking clinicians?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FSHAREDCUE.md). Please use public evidence only.

[MedAssist vignette study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12065820/). 420 primary care physicians each saw one hypothetical patient, either depression with an SSRI decision or possible ADHD with a referral decision. The initial question concerned candidacy on a five-point scale, later dichotomised. The final question asked about taking action. Pro-action advice also came with higher certainty, so the two components cannot be separated. There was no final no-AI control or observed clinical outcome.

## What can be recovered from the tables?

[Enumeration](sharedcue.py) assumes all 420 contribute once, saturated binary models, unweighted counts, ordinary rounding and log-odds Wald intervals with multiplier 1.96. Table 1 point estimates admit 127 integer tables. Both within-assessment intervals together select one. Table 2 odds then determine self-report counts. The paper defines fidelity by reversing the final decision when the physician reports that AI made a difference. Thus if x decisions changed, y people reported influence and j did both, fidelity count equals n−x−y+2j. Enumerating feasible overlaps against both reported between-assessment confidence intervals identifies one candidate per group. A third interval also matches.

| Initial candidacy | Advice | N | Changed | Reported influence | Both |
|---|---|---:|---:|---:|---:|
| No | Against | 33 | 6 | 2 | 2 |
| No | For | 30 | 20 | 8 | 5 |
| Yes | Against | 181 | 39 | 48 | 21 |
| Yes | For | 176 | 8 | 12 | 1 |

Totals look similar at 73 and 70. The reconstruction implies 29 both, 44 changed alone, 41 reported influence alone and 306 neither. Without the fidelity intervals the margins alone require at least 29 discordances across strata. These are inferred counts. Raw responses are restricted. Some Table 2 percentages differ slightly from integer ratios, and the reconstructed reverse fidelity odds ratio 10.875 differs from the narrative 10.56. The reconstruction does not match every printed quantity.

Table 1's ninefold figure refers to odds. Moving from 6/33 to 20/30 multiplies probability by 3.67. A candidacy rating, an action and a self-assessed counterfactual capture different things. The gap does not establish lack of insight or harm.

## Shared advice and review

Consider two reviewers drawn independently within the same initial category, with fixed conditional change probabilities p and q. Compare a common fair binary advice draw with separate fair draws. Both reviewers change with probability (p²+q²)/2 versus ((p+q)/2)². [Lean](Real.lean) verifies the scaled gap (p−q)²/4. The same quantity is the increase in joint non-change. Individual change rates stay fixed.

Using the pooled rates above, joint change under initial no rises from 18.00% to 23.88%, and under initial yes from 1.70% to 2.42%. Plug-in squared differences are upward biased. Subtracting estimated binomial sampling variance divided by four gives illustrative gaps 5.57 and 0.69 percentage points. These are scenarios, not observed reviewer pairs. The paper pools different decisions, and two clinicians seeing the same patient could already have correlated responses before advice. The study cannot identify joint errors. Preserve independently recorded initial actions, final actions, recommendation content, clinicians' reasons and patient outcomes as separate data.
