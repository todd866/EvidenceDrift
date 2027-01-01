# How many final-visit remitters also met the three-visit rule?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FVISITCHOICE.md). Please use public evidence only.

**At least 310 of 586 final-visit remitters (52.9%) were in the repeated assessment but did not meet its remission criterion.** Four randomised depression trials used the same symptom scale and threshold. Changing when patients had to meet it changed the count substantially in every arm.

## Holding the symptom threshold fixed

After an eight-week lead-in, the trials compared adjunctive dexmecamylamine (TC-5214) with placebo alongside ongoing antidepressant treatment. The single-visit rule required a Montgomery–Åsberg Depression Rating Scale (MADRS) score of 8 or less at week 16. The repeated rule required 8 or less at weeks 12, 14 **and** 16. Both were secondary outcomes. See the [fixed-dose](https://pubmed.ncbi.nlm.nih.gov/25602163/) and [flexible-dose](https://pubmed.ncbi.nlm.nih.gov/24507016/) papers.

| Trial arms | Started | Week 16 | All three visits | Minimum classified differently among final remitters |
|---|---:|---:|---:|---:|
| All active doses | 1,308 | 394/1,276 (30.9%) | 119/1,232 (9.7%) | 199 |
| Adjunctive placebo | 643 | 192/633 (30.3%) | 58/620 (9.4%) | 111 |
| Total | 1,951 | 586/1,909 (30.7%) | 177/1,852 (9.6%) | 310 |

Counts are reconstructed from reported percentages and denominators. Each percentage admits a unique integer count under nearest-tenth rounding. Each placebo arm enters once. The combined percentages describe this programme. They do not estimate a pooled treatment effect.

Even if all 177 repeated remitters and all 99 starters outside the repeated analysis were final remitters, that would account for only 276 of 586. The remaining **310** must fall inside the repeated analysis without being counted as sustained remitters. [Lean proof](VisitChoice.lean) checks that implication assuming each analysis counts people once within the same starter population. It requires no nesting of analysis sets. The calculation also holds separately in each of 12 arms.

This is a disagreement between classifications. Someone who first improved in week 16 could remain well for years. Three low scores also cannot establish wellness between visits, restored function or recovery after treatment ends. Neither the registry counts nor the proof identifies individual trajectories or the effect of imputation.

## Did the treatment conclusion change?

In [one 4 mg twice-daily comparison](https://clinicaltrials.gov/study/NCT01197508?tab=results), the final-visit odds ratio for remission was 0.58 (95% CI 0.35–0.96, p = .034), favouring placebo. With three visits it was 0.61 (0.26–1.39, p = .239). The estimates are similar. The change in precision moves the result across .05. This is an exploratory example among multiple comparisons, without evidence of a change in the direction of effect.

## A check using actual visit histories

In the separate [breast cancer audit](TBCRC.md), 11 people had plotted quality-of-life changes. Holding patients and recorded visits fixed, nine improved at least once and two improved at every observed follow-up. Six reached a ten-point gain at least once and one did so at every observed follow-up. This threshold follows the article's description and is not assumed to define clinical recovery.

The checker counts all 67,953,600 ways to choose one observed follow-up per patient, counting tied visits separately. Only two selections yield the plotted maximum mean gain of 10.18. Choosing one visit uniformly within each person gives an expected gain of 4.16. The 6.02-point difference measures the effect of summarising the same observations differently. It is neither a p-value nor an estimate of untreated change.

## How the four trials were found

On 1 January 2027 a [ClinicalTrials.gov](https://clinicaltrials.gov/data-api/api) search returned 119 completed randomised phase 2 or 3 drug records with results, the condition phrase “Major Depressive Disorder” and MADRS or Montgomery in a primary outcome. Thirteen matched a broad duration or relapse text screen in a MADRS result title or description. The screen can miss differently worded outcomes. Four trials from one programme provided the matched rules investigated here. No field-wide prevalence follows.

[Flexible 1](https://clinicaltrials.gov/study/NCT01157078?tab=results) · [Flexible 2](https://clinicaltrials.gov/study/NCT01180400?tab=results) · [Fixed 1](https://clinicaltrials.gov/study/NCT01153347?tab=results) · [Fixed 2](https://clinicaltrials.gov/study/NCT01197508?tab=results) · [Registry and visit checker](visitchoice.py)

The live search can change. The checker identifies the four records explicitly, joins participant flow to outcomes by arm title, and uses the [previous source reader](tbcrc.py) in memory for the visit analysis. Only aggregate results are printed.
