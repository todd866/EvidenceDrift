# The missing decimal in a kidney guideline

In the 2023 Austrian guidance on diabetic kidney disease, **0.6%** of placebo patients stopped treatment because of high potassium. In the 2026 update that number became **6%**. The finerenone figure stayed at **1.7%**. Both editions cite the same pooled study.

| Record | Finerenone | Placebo | Finerenone minus placebo |
|---|---:|---:|---:|
| [FIDELITY, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8830527/) | 110/6,510 | 38/6,489 | +1.10 percentage points |
| [2023 edition, reference 100](https://pmc.ncbi.nlm.nih.gov/articles/PMC10133372/) | 1.7% | 0.6% | +1.1 points |
| [2026 edition, reference 125](https://pmc.ncbi.nlm.nih.gov/articles/PMC13190756/) | 1.7% | 6% | −4.3 points |

Search the German text for *Studienabbruch*. Even allowing whole-percent rounding, a placebo rate printed as 6% requires **357–421** events among 6,489 patients. The study reports **38**. Losing the decimal comma would explain the change. The comparison establishes what changed on the page. It cannot identify who changed it or how.

There is a second distinction. The pooled study counted permanent treatment discontinuations due to hyperkalaemia. The German wording describes leaving the study. A participant who stops treatment can stay in follow-up. The table above compares the printed values with the cited outcome. It cannot recover the rate of withdrawal from follow-up.

### A second number survived the update

Both editions report a 24% relative reduction in the primary cardiovascular composite in FIGARO-DKD, at references 99 and 124 respectively. The [trial](https://pubmed.ncbi.nlm.nih.gov/34449181/) reports a hazard ratio of **0.87** (95% CI 0.76–0.98). The estimated relative hazard reduction is **13%**. The 24% figure corresponds to the most favourable end of the confidence interval. Whether that explains its appearance is unknown. The crude event proportions, 458/3,686 and 519/3,666, give a relative risk reduction of about 12.2%.

One wrong number persisted and a correct one changed. A system that trusts the newest version would lose information. A system that accepts agreement between editions would also fail. The unit to check is the claim, linked to the outcome and source table.

Lean checks [`pooledDirection`](../lean/GuidelineUse.lean#L9), [`wholePercentReversal`](../lean/GuidelineUse.lean#L16) and [`hazardRounding`](../lean/GuidelineUse.lean#L25). The source transcriptions and clinical interpretation sit outside those proofs.

## Who reached randomisation?

A [gastrointestinal cancer guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC10254964/) says 805 patients without progression after induction were randomised in JAVELIN Gastric 100. The [trial, reference 59](https://pubmed.ncbi.nlm.nih.gov/33197226/), reports three distinct counts.

| Stage | Patients |
|---|---:|
| Began induction chemotherapy | 805 |
| Randomised to avelumab | 249 |
| Randomised to continued chemotherapy | 250 |

Only **499** entered the randomised comparison. The guideline count exceeds that by **306**, or 61% of the number actually randomised. The trial estimates a maintenance effect in people who reached that decision. It does not directly estimate what would happen if everyone starting induction followed one strategy or the other. The counts alone do not establish why each of the other 306 did not enter randomisation.

We also found a smaller error in [diabetes guidance, reference 443](https://pmc.ncbi.nlm.nih.gov/articles/PMC10200071/). The text describes nearly 5,000 participants in EMPEROR-Preserved. The [trial](https://www.nejm.org/doi/full/10.1056/NEJMoa2107038) randomised 5,988. The guideline correctly reports the 21% relative hazard reduction. The [published corrigendum](https://pro.aace.com/pdfs/corrigendum-2022-dm-cpg-jan2023.pdf) addresses a different issue.

## A historical comparison becomes a randomised trial

The 2020 Surviving Sepsis Campaign COVID-19 guideline discusses convalescent plasma in the rationale for recommendation 46. Both [Intensive Care Medicine](https://pmc.ncbi.nlm.nih.gov/articles/PMC7101866/) and [Critical Care Medicine](https://pmc.ncbi.nlm.nih.gov/articles/PMC7176264/) describe reference 186 as an RCT in Ebola virus disease. They are parallel publications of one guideline.

The [cited study](https://www.nejm.org/doi/10.1056/NEJMoa1511812) states that it was nonrandomised. Its discussion explains that all controls were historical. Differences between time periods can therefore enter the treatment comparison. The next reference, 187, concerns a different trial in influenza. Its randomisation cannot be attributed to reference 186.

The panel made a weak recommendation against routine use at the time. Correcting the design label removes a purported randomised comparison from the rationale. It does not demonstrate that the recommendation would have changed.

## Scope

These cases came from [reading guideline passages](guideline_use.md). The earlier kidney edition, parallel sepsis publication and neighbouring references were follow-up checks. This was a directed search, with no estimate of the frequency of errors across medicine. Two AI systems checked the numerical or design contrasts using the same source extracts. One retrieved and matched the originals. No human review is claimed.

We checked PubMed correction links for the two kidney editions, the cancer guideline and both sepsis publications on 29 December 2026. We found no linked erratum for those records. That check does not cover every publisher update or subsequent guideline. No treatment recommendation follows from this audit.
