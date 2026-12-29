# Adding the trial name made the search result worse

The [2025 Korean diabetes guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC12270580/) gives two accounts of the same kidney trial. Both appear under the heading *Benefits*.

| Where a reader looks | Lower eGFR eligibility limit | Reported reduction in the primary outcome |
|---|---:|---:|
| Section 14, drug therapy, reference 584 | 25 | 18% |
| Section 18, diabetic kidney disease | 20 | 28% |
| [EMPA-KIDNEY trial](https://pubmed.ncbi.nlm.nih.gov/36331190/) | 20 | 28% relative hazard reduction |

The trial accepted people with eGFR from 20 to below 45 mL/min/1.73 m² regardless of albuminuria, or from 45 to below 90 with urinary albumin-to-creatinine ratio at least 200 mg/g. A reader using section 14 could rule out patients with eGFR from 20 to below 25 who were eligible on this criterion. Section 18's actual recommendation uses 20. This error in the trial description did not change that printed threshold.

The hazard ratio of 0.72 appears correctly in section 14. Its 95% interval is 0.64–0.82. The 18% corresponds to the least favourable limit, while the point estimate gives 28%. We cannot establish why 18% was printed. From 432/3,304 versus 558/3,305, the crude relative risk reduction is about 22.6%. None of those measures is an 18% point estimate.

Follow-up · [What Gemini answered](kidney_answers.md) · [What happened in an NHS appraisal](appraisal.md)

## A search experiment with one source

We froze 24 queries after spotting the conflict and before running the rankings. A standard BM25 search scored the 1,678 body paragraphs in the same article. No query included an effect size or a filtration threshold.

| Query | First paragraph returned |
|---|---|
| `empagliflozin kidney risk reduction` | Section 18, 28% |
| `EMPA-KIDNEY empagliflozin kidney risk reduction` | Section 14, 18% |

We crossed three names (trial, drug, both), two terms (kidney, renal) and four phrases (risk reduction, primary endpoint, trial eligibility eGFR, composite outcome). Duplicate query tokens count once. Each cell below counts retrieval of the identified passage, regardless of what a reader would conclude from it.

| BM25 configuration | 18% first | 28% first | Neither first | Both in first five |
|---|---:|---:|---:|---:|
| Single paragraph, b = 0.75 | 12 | 1 | 11 | 20 |
| No length normalisation | 10 | 3 | 11 | 18 |
| Full length normalisation | 12 | 1 | 11 | 19 |
| Paragraph with both neighbours, b = 0.75 | 9 | 9 | 6 | 19 |

We used k₁ = 1.2, positive log IDF, lower-case ASCII letters and digits, and article order to break ties. The [code](kidney_retrieval.py) reads the open JATS XML and requires both target paragraphs to be unique. The query panel tests a known conflict. It cannot estimate how often clinicians ask these questions or how an AI system answers them.

**Requiring a citation in the same paragraph loses the correct number.** The XML links reference 584 to the trial PMID in exactly two body paragraphs. The first gives the 18% figure. The second names the study in section 18, one paragraph before the 28% result. Restricting retrieval to paragraphs with that explicit reference retains the wrong estimate and excludes the right one. This check was added after seeing the rankings.

A citation verifier could correctly confirm that the guideline says 18%. A better check asks whether other passages citing the same study agree on the population, endpoint and effect. For this case the trial resolves the disagreement.

## What persisted across publications?

| Account of the trials | EMPEROR-Preserved reduction | EMPA-KIDNEY reduction | EMPA-KIDNEY entry floor |
|---|---:|---:|---:|
| [2023 short version](https://pmc.ncbi.nlm.nih.gov/articles/PMC10555541/), refs 75 and 77 | 25% | 18% | 20 |
| [2024 publication of the full 2023 guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC11307112/), refs 383 and 387 | 25% | 18% | 25 |
| [2025 drug therapy section](https://pmc.ncbi.nlm.nih.gov/articles/PMC12270580/), refs 577 and 584 | 25% | 18% | 25 |
| Relative hazard reductions and entry floor in the trials | 21% | 28% | 20 |

These are related publications. Agreement among them supplies no independent replication. Counting editions would multiply one recurring description of each trial. The errors point in opposite directions.

[EMPEROR-Preserved](https://www.nejm.org/doi/full/10.1056/NEJMoa2107038) reports HR 0.79 and 415/2,997 versus 511/2,991 primary events. That gives a 21% relative hazard reduction and about 19% crude relative risk reduction. The preceding [EMPEROR-Reduced](https://www.nejm.org/doi/abs/10.1056/NEJMoa2022190) comparison in the short version really does report HR 0.75. The adjacent 25% fits that trial. The sequence does not establish how the wording arose.

## How we found the second mismatch

We noticed the heart failure discrepancy while rereading [guideline passages](passage_recall.md). We then searched all 195 accessible guideline texts for a percentage change near a hazard ratio. The 2025 update was checked separately. The [screen](hazard_pairs.py) found 96 candidate pairs in 25 publications. For 75 the numbers agreed arithmetically. Of 21 flags, five were clear mismatches after reading the context. Four were the two recurring comparisons in two publications. The other was in [Canadian breast cancer guidance](https://pmc.ncbi.nlm.nih.gov/articles/PMC12938948/), reference 26. It gives 66% with HR 0.44. The [SERENA-6 report](https://pubmed.ncbi.nlm.nih.gov/40454637/) gives HR 0.44 for progression or death, a 56% hazard reduction. The [ASCO account](https://dailynews.ascopubs.org/do/serena-6-ctdna-guided-treatment-switch-camizestrant-before-clinical-progression) also gives 56%.

The remaining flags included thresholds, subgroup definitions and approximations such as nearly 50%. A nearby percentage need not describe a treatment effect. Even exact arithmetic can agree with a wrong source. These counts measure the yield of a narrow, English-language search on a selected sample.

Lean rules out joint rounding of the printed hazard ratios and whole percentages in [`displayedPairs`](../lean/PrintedHazards.lean#L9) and checks the compatible translations in [`sourcePairs`](../lean/PrintedHazards.lean#L14). Two AI systems checked the numerical contrasts using source excerpts. One retrieved the originals and ran the ranking experiment. No human review is claimed. PubMed listed no linked erratum for these four publications at the 29 December 2026 check.
