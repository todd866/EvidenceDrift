# A stable estimate for a missing comparison

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FOUTCOME_REUSE.md). Please use public evidence only.

Working note, 29 December 2026 UTC. [Review](https://doi.org/10.3389/fonc.2026.1845660), PDF pages 3 and 11–12, Tables 1 and 4. See the [first audit](REPEATED_ONCOLOGY.md) for version, hash and repeated trial populations. The review grades the biomarker result as moderate certainty. Its definition calls for response by PD-L1 status. What does the plot actually identify?

## The same counts acquire another meaning

All 32 rows of Figure 6 match an earlier row by printed study label, year, events and total. Of 36 earlier entries, the exceptions are Fig 2 row 10, Fig 3 row 11 and Fig 5 rows 1 and 3. Reusing a study across questions can be appropriate. The plot supplies no within-study contrast by marker status, no threshold per row and no treatment-by-marker table. It includes both copies of the 882-person trial and both copies of the 361-person trial. Some studies select on marker status. That cannot turn their pooled fraction into a test of differential treatment response.

[Replay](oncology_crosswalk.py) matches all 68 weights and all five totals, Q and I² values, including the zero floor. Removing nine rows whose populations exceed the cited cohorts barely moves the numbers.

| Figure | Printed rows | Pooled % from counts | After exclusions % |
|---|---:|---:|---:|
| 2 | 13 | 15.69 | 15.38 |
| 3 | 12 | 17.51 | 17.94 |
| 4 | 5 | 17.85 | 17.28 |
| 5 | 6 | 21.34 | 20.55 |
| 6 | 32 | 17.14 | 16.48 |

Figure 6 loses 1,329 participant slots and 25.0% of displayed weight. Stability under deletion tells us little about the meaning of the estimated quantity. Unresolved rows and repeated populations remain. These are sensitivity checks, never corrected effects.

## Source checks

We compared Figures 2–5 to the overall randomised, enrolled or analysed cohort in the specific cited report. An endpoint subset can be smaller. Nine of 25 comparable entries exceed even this reference size. All nine recur in Figure 6. Gemini read source abstracts without review counts. GPT checked the joins, plots and abstracts and inspected full text for both numerator conflicts. No human check or completed blind adjudication. This targeted sample cannot estimate prevalence.

| Figure.row | Reference and source | Plotted | Review Table 1 N | Source N |
|---|---|---:|---:|---:|
| 2.1 | [14](https://pubmed.ncbi.nlm.nih.gov/36265101/) | 40/200 | 151 | 151 |
| 3.6 | [24](https://pubmed.ncbi.nlm.nih.gov/32758163/) | 24/156 | 150 | 46 |
| 3.7 | [25](https://pubmed.ncbi.nlm.nih.gov/37879241/) | 30/180 | 180 | 59 |
| 3.9 | [27](https://pubmed.ncbi.nlm.nih.gov/41716388/) | 48/240 | 300 | 105 |
| 3.10 | [28](https://pubmed.ncbi.nlm.nih.gov/36039457/) | 13/85 | 85 | 32 |
| 3.12 | [30](https://pubmed.ncbi.nlm.nih.gov/38440229/) | 23/150 | 160 | 77 |
| 4.3 | [31](https://pmc.ncbi.nlm.nih.gov/articles/PMC11303650/) | 24/120 | 110 | 21 |
| 5.2 | [20](https://pmc.ncbi.nlm.nih.gov/articles/PMC12639439/) | 22/78 | 50 | 15 |
| 5.4 | [37](https://pubmed.ncbi.nlm.nih.gov/38457288/) | 30/120 | 88 | 48 |

Ref 31 Table 1 includes 21 people across several cancers, only five with the target histology. Ref 20 Tables 1–2 report 15 and three clinical benefit successes. Its adverse event Table 3 has an inconsistent header of 30, with 15 recorded as 100%. Neither header explains 78. Recurrent episodes could exceed patient counts, but the review defines patient proportions. A different cohort, unit or report would need a documented mapping.

Eleven rows remain outside the source comparison. Two pairs have indistinguishable labels (17/18, 22/29), two conference reports lacked indexed abstracts in this pass (33, 41), two totals were unclear (34, 42), and three had competing populations (35 treated vs evaluable, 38 safety phase, 40 expansion cohort). Separately, 18 of 30 unambiguous numeric Table 1 entries differ from plotted denominators in either direction. This screen alone would miss refs 25 and 28. In Figure 3 ten of twelve numerators fall within half an event of 15% or 20% of N. Those rates were chosen after inspection. No inferential test or attribution follows.

## What the trial actually retains

[KEYNOTE-048 results](https://pmc.ncbi.nlm.nih.gov/articles/PMC9902012/) report complete and partial responses by arm and score. [Arm sizes](https://www.annalsofoncology.org/article/S0923-7534%2822%2902634-5/fulltext) also appear in the later follow-up. Use the concurrent 278 controls for the combination comparison. Keep the earlier report's outcome counts throughout.

| Population | Pembrolizumab + chemotherapy | Cetuximab + chemotherapy | Difference, percentage points |
|---|---:|---:|---:|
| Concurrent comparison | 102/281 | 101/278 | −0.03 |
| CPS ≥20 | 55/126 | 42/110 | +5.47 |
| Remainder by subtraction | 47/155 | 59/168 | −4.80 |

The descriptive interaction is +10.27 points with an approximate independent-binomial 95% interval of −5.92 to +26.45. Sampling uncertainty allows zero. The complement includes anyone outside the reported high group. Response alone does not settle survival, harms or treatment choice.

Keep both arm totals, response totals and high-group sizes. Strip away only which responses occurred in which stratum. There are 103 × 102 = 10,506 different integer tables. Of these 4,459 favour the first regimen in the high group and the second elsewhere, and 5,526 reverse that pattern. These counts carry no probability weights. The primary report resolves the observed allocation. The review plot supplies even less information than these six margins.

[Lean](ResponseProjection.lean) proves the exact feasibility interval and exhibits both crossings. The enumerator computes sharp bounds and sign counts. The proof covers integer arithmetic given the inputs. Source identity, outcome definition and transport to another patient remain empirical questions.
