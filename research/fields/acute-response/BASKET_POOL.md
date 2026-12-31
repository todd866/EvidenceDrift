# Does the hospitalisation conclusion depend on which count we use?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBASKET_POOL.md). Please use public evidence only.

The [Cochrane review, Analysis 1.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11363221/#CD009788-fig-0002) reports a risk ratio of 1.18 (95% CI 0.55–2.50), with very low certainty. Neither [Welcome Basket registry count](BASKET_RETURN.md) changes the qualitative conclusion in the reconstruction below. The figures are sensitive to which patients and events enter the analysis.

| Welcome Basket full versus usual | Short term, three trials | Overall, four trials |
|---|---:|---:|
| Inferred 4/31 versus 2/27 |1.12 (0.23–5.38)|1.18 (0.55–2.50)|
| Registry outcome 5/41 versus 3/44 |1.20 (0.28–5.06)|1.20 (0.57–2.51)|
| Registry inpatient safety 13/41 versus 11/44 |1.20 (0.41–3.54)|1.15 (0.67–1.96)|
| Omit trial |0.58 (0.02–19.41)|1.06–1.07 (0.41–2.79)|

Overall intervals show the outer envelope across compatible long-term rows. All include one. These are sensitivity analyses, not corrected estimates. Safety ascertainment may differ and no variant establishes equivalence.

## How the reconstruction could fail

The available plot thumbnail was unreadable. I did not verify the review's original arm cells. The [study descriptions and bias assessments](https://pmc.ncbi.nlm.nih.gov/articles/PMC11363221/) motivate 18/17 observed after two and three losses from 20/20, then 23/23 with no losses. The remaining 58 of 139 match [registry six-month completion](https://clinicaltrials.gov/study/NCT02946255?tab=results) of 31/27 after excluding the brief arm as the review did. Questionnaire completion need not determine hospital records. The review's 77% availability statement does not match 58/87 (67%).

[Python](basket_pool.py) enumerates integer event pairs at those denominators. It excludes double-zero and double-all cases, adds 0.5 to all cells in a trial with a zero cell and uses the [RevMan](https://documentation.cochrane.org/revman-kb/files/210600101/210600103/1/1654774257333/Statistical_methods_in_revman.pdf) Mantel–Haenszel centre for Q with DerSimonian–Laird random effects. Only the event pairs (10,4), (0,5), (4,2) match the short-term RR, both confidence limits and 63% heterogeneity at printed precision. Both review-row counts also happen to equal the registry outcome percentages multiplied by the smaller denominators and rounded. That coincidence does not reveal the extraction method.

For the long trial we vary both denominators summing to 323 within the original 241/250 allocations. We retain 313 tables matching the long-term RR 0.97 (0.83–1.13), overall interval, overall RR and 54% heterogeneity. All are carried through the substitutions.

**Failed cross-check.** For emergency attendance (Analysis 1.7), the same 18/17 and 31/27 add to 93. No integer event pair combination reproduces RR 0.88 (0.37–2.11) and zero displayed heterogeneity under the inverse-variance random model implemented here. This limits confidence in transferring denominators across outcomes. A legible plot or review data export is needed to determine the actual inputs.

[Lean](BasketPool.lean) checks a different question. If the inferred subset nests inside the registry and definitions match, the hospital outcome requires one additional affected person per arm among those outside the subset. The safety count requires nine per arm, including nine of ten omitted full-programme participants. Both are arithmetically possible separately. Neither resolves the discrepancy between registry sections.

[Emergency care follow-up using the primary pilot table](BASKET_ED.md)
