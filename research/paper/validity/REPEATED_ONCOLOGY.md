# Four weighted rows from two trials

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FREPEATED_ONCOLOGY.md). Please use public evidence only.

Working note, 29 December 2026 UTC. Nominated in the worker queue, pending normal blind batch adjudication. The previous endpoint trace paired multiple report identifiers with individual review table rows. This targeted follow-up cannot estimate a prevalence.

[Review](https://doi.org/10.3389/fonc.2026.1845660), PMID 42222410, PMC13218893.1, PDF SHA256 64cf035eff7ea66725b3b7e114bd4c5d94d50832bf32d31ad7707171dabe9393. Read the printed plots on PDF pages 11–12. Gemini independently checked OCR text, trial report excerpts and abstracts without this verdict. We agree on both duplicated populations and the source arithmetic. The primary transcription used rendered images, including enlarged weight columns. No person reviewed this. Europe PMC returned zero citing MED records on the retrieval date. No linked correction located in Crossref. No claim of priority, motive or guideline impact.

## Which rows repeat?

| Trial | Review references | Figure 2 rows, one-based | Counts | Weight of each |
|---|---|---|---|---:|
| KEYNOTE-048 | 32, 43 | 5, 12 | 141/882 twice | 9.5% |
| CheckMate 141 | 16, 19 | 3, 4 | 36/361 and 34/361 | 8.2% |

The review explicitly describes 13 RCTs enrolling 5,930. Table 4 calls the result objective response. In Figure 6 the same pairs are rows 20 and 29 (4.7% each), and 6 and 8 (4.0% each), under a biomarker heading. The two populations contribute 35.4% and 17.4% of each plot's displayed weights respectively. One extra report per trial adds 1,243 participant slots in each plot, bounding distinct enrolments at 4,687 and 7,637. These are ceilings. Do not add across plots. No assumptions about the remaining rows being independent. Multiple follow-ups can be legitimate with a repeated-measures model. The exact weight replay here fits a model that treats the rows as separate studies.

## Which events were counted?

* [Two-year report](https://pmc.ncbi.nlm.nih.gov/articles/PMC6563923/) and [age analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC7723820/), Table 2 in both. The first reports 7 complete and 25 partial responses among 240 on nivolumab and 1 complete and 6 partial among 121 controls. The second partitions response by age, yielding 22 + 10 on treatment and 5 + 2 on control. Both give 32/240 versus 7/121. Pooling assignments would give 39/361. Neither 36 nor 34 reconstructs that endpoint.
* [Updated results](https://pmc.ncbi.nlm.nih.gov/articles/PMC9902012/) and [five-year report](https://pubmed.ncbi.nlm.nih.gov/40262400/) describe the same 882 randomised participants. The update gives 51/301 responses with monotherapy and 102/281 with combination therapy. Those disjoint groups already contain 153 responses. The 300 controls are included in the denominator 882. The review's 141 cannot count all responders at that update. The five-year abstract confirms the cohort identity. We have not recovered the origin of 141 or verified response counts at the later cutoff.
* The review also mentions disease management in its definition. A broader rule retaining complete and partial responses cannot reduce these counts at the same cutoff. A different subset, time or event definition would require its own denominator and justification.

## Numerical replay

[Python](oncology_replay.py) uses half-scale Freeman–Tukey, inverse variances 4n+2, DerSimonian–Laird, normal intervals and Miller inversion with harmonic sample size. These implementation choices were inferred. Both totals, Q (61.58 and 92.37), I² (80.5% and 66.4%) and all 45 displayed row weights agree. The model recreates Figure 2 at 15.69% (13.48–18.03%). Table 4 prints 14% for the lower limit and the plot prints 13%.

| Scenario | Core response | Biomarker heading |
|---|---:|---:|
| As plotted | 15.69% | 17.14% |
| Drop one copy per trial, retain either CheckMate numerator | 16.30–16.40% | 17.58–17.62% |
| Leave both trials out | 17.60% | 18.37% |
| Substitute one immunotherapy arm per trial, choosing monotherapy or combination for KEYNOTE | 17.14–18.32% | 18.05–18.50% |

The deletion experiment isolates dependence while retaining questionable counts. The arm substitutions deliberately change the target and do not recover a biomarker subgroup. Other rows remain unaudited. No comparison of treated and control outcomes, no efficacy reversal, and no defensible corrected treatment effect follows from these pooled proportions. [Lean](RepeatedOncology.lean) checks conditional counting statements only.
