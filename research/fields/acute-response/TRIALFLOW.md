# How many women entered the trial behind both prevention claims?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTRIALFLOW.md). Please use public evidence only.

One insomnia trial supplies both drug comparisons highlighted in [a 2026 postpartum depression review](https://pubmed.ncbi.nlm.nih.gov/42528340/). The same study received a **high** attrition risk judgement in a Cochrane insomnia review and a **low** missing-outcome risk judgement in the postpartum review. The published record explains why this deserves another look.

## Three denominators

| Stage | Count | Evidence |
|---|---:|---|
| Recruited at Kermanshah University of Medical Sciences, Iran | 67 | [Trial, Subjects](https://www.sciencedirect.com/science/article/pii/S0165178113004770) |
| Eligible | 61 | [Trial, Results](https://doi.org/10.1016/j.psychres.2013.08.017) describes six losses to follow-up, two per arm, and one additional control participant hospitalised with postpartum psychosis at two weeks |
| Analysed | 54 | [Cochrane study entry, printed pp. 45–46](https://scispace.com/pdf/antidepressants-for-insomnia-in-adults-59g6ct2azf.pdf#page=47) records seven withdrawals and 18 trazodone, 19 diphenhydramine and 17 placebo participants |

The [trial abstract](https://pubmed.ncbi.nlm.nih.gov/23993464/) calls 54 randomly assigned. [Everitt et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6494576/) label 67 randomised in their participant field but use 7/61 in their attrition assessment. Adding the reported exclusions back to each arm yields 20, 21 and 20. This supports 61 as the working allocation denominator. The accessible primary text establishes eligibility at 61. An allocation log or complete flow diagram would resolve the label.

[Mishra et al., Tables 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13429777/#T2) correctly reproduce the three analysis counts in Table 1. Both tables assign the study to the USA despite the trial site in Iran. Table 2 row 40 gives low risk in every domain. Across the 57 rows, 56 receive low risk for missing outcome data and one receives some concerns. Overall, 45 receive low risk, 11 some concerns and one high risk. Rows count reports and need not represent independent trials.

Cochrane examined insomnia and explicitly cited exclusions and lack of intention-to-treat analysis. The later review used RoB 2 for a different outcome. Those judgements can differ legitimately. The question for a depression outcome is especially specific. How was the loss of a participant with a serious postpartum psychiatric event handled? Psychosis cannot simply be coded as depression. Nor can the direction of bias be inferred from that exclusion alone.

## How far could the symptom contrast move?

For each arm let δ be the unobserved group's mean score minus the analysed group's mean score at the same visit. Restoring the missing observations moves the arm mean by its missing fraction times δ. Assuming the reconstructed counts apply at that visit, the change in drug minus placebo is

* trazodone, (2/20)δT − (3/20)δP
* diphenhydramine, (2/21)δD − (3/20)δP

If each absolute δ is at most five score points, the respective maximum absolute shifts are **1.25 and 1.23 raw points**. Five is illustrative. A higher missing placebo mean alone would strengthen a lower-is-better drug contrast. Higher missing drug means work the other way. These bounds do not apply directly to standardized effects or their credible intervals. They cannot resolve [the separate printed sign discrepancy](BAYESFLAGS.md).

## What travelled through the citations?

The [Europe PMC citation query](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/23993464/citations?pageSize=1000&format=json) returned 75 records on 1 January 2027. Of 74 MED records, 40 had PMC identifiers and 25 yielded XML on the routes tried. All 25 contained the reference and 24 had an explicit body pointer to it. This convenience sample supports tracing examples, not estimating prevalence.

* [A sleep review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9169489/) describes symptom improvement against placebo. [A pharmacotherapy review, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6424603/) preserves the two and six week assessments.
* [A paper on third-trimester sleep, discussion around reference 29](https://pmc.ncbi.nlm.nih.gov/articles/PMC4280053/) describes significantly reduced incidence. The available trial abstract reports symptom changes. Verifying an incidence claim requires a case definition, time at risk and arm-level events. I could not verify those from the accessible primary text.
* [A study of umbilical cord tissue, references 49–50](https://pmc.ncbi.nlm.nih.gov/articles/PMC10070803/) pairs the insomnia trial with a headache trial in a statement about pregnancy safety. Neither symptom efficacy nor a small exposed group resolves rare harms. The paper itself limits the claim by dose.

For an evidence graph, retain separate fields for recruitment, eligibility, allocation and outcome-specific analysis. Preserve who made each risk judgement and the outcome it addresses. Otherwise an AI can retrieve a genuine citation, a plausible count and a published quality label while losing the very exclusion that needs scrutiny.

[Replay code](trialflow.py) lists the fixed PMC subset, checks reference pointers and table counts, and calculates the conditional bounds. Trial and Cochrane inputs were manually read. The citation examples are manually interpreted. No patient records or imputed outcomes are included.
