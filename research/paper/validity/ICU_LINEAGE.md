# Same ICU recommendation, different evidence underneath

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FICU_LINEAGE.md). Please use public evidence only.

A [2019 ICU guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC6734471/#B84) and its [2024 counterpart](https://pmc.ncbi.nlm.nih.gov/articles/PMC11369928/#B172) both allow procalcitonin alongside clinical judgement when de-escalating antibiotics for community-acquired pneumonia in intensive care beyond five to seven days. Both give this 1A. The later supporting paragraph adds two studies. Neither supplied the original justification. One of the additions reports potential savings as achieved. The other describes a mixed emergency department population as severe.

## Two sources, different paths

| Source | Retained in another account | What the guideline says |
|---|---|---|
| [Japanese cohort](https://pubmed.ncbi.nlm.nih.gov/28024740/), 352 patients | [2019 review, ref 47](https://pmc.ncbi.nlm.nih.gov/articles/PMC6866676/#R47) preserves the hypothetical stopping rule | [2022 guideline, ref 72](https://pmc.ncbi.nlm.nih.gov/articles/PMC9989870/#B72) calls the reduction observed and includes cost benefit in its evidence statement. [2024, ref 172](https://pmc.ncbi.nlm.nih.gov/articles/PMC11369928/#B172) attributes the saving to treatment. |
| [French trial](https://pubmed.ncbi.nlm.nih.gov/30982631/), 285 patients | [NICE NG250 evidence review H, study details](https://www.nice.org.uk/guidance/ng250/evidence/h-clinical-and-cost-effectiveness-of-monitoring-biomarkers-to-determine-when-to-de-escalate-or-pdf-15432554133#page=11) preserves the emergency department setting and 40% PSI IV–V | [2022, ref 73](https://pmc.ncbi.nlm.nih.gov/articles/PMC9989870/#B73) puts 285 patients in PSI IV–V. [2024, ref 173](https://pmc.ncbi.nlm.nih.gov/articles/PMC11369928/#B173) describes 285 severe cases. |

The cohort applied a theoretical rule to observed measurements. Its estimated change from 12.6 to 8.6 days and from 45,833 to 38,952 yen (15.0%) does not represent two treatment arms. The recurrence and mortality comparison used groups of 71 and 198 defined by how closely actual duration matched the hypothetical rule. The abstract reports recurrence. The 2024 passage refers to clinical cure. Full endpoint equivalence remains unverified.

In the trial, 40% of 285 implies 113–115 patients in classes IV–V if rounded to the nearest percent over the randomized denominator. That leaves at least 170 outside those classes. The trial reports nine days for clinical assessment and ten for procalcitonin, without a significant difference. The 2024 sentence mentions procalcitonin first and leaves the numbers unlabelled. Retain the original assignment. Severity has several definitions, so only the explicit PSI statement supports the numerical contradiction. The [registration](https://clinicaltrials.gov/study/NCT01723644) does not require PSI IV–V.

The 2024 document cites the 2022 one at reference 113. Both describe the same pair of studies in the same order. This establishes a citation path and recurrence. It cannot identify who wrote the wording or whether one account caused the other. Both the benefit and the null result were made to sound more directly applicable. This case gives no consistent direction of bias towards benefit.

## Does the trial appear twice?

The 2024 general ICU discussion cites [the ICU trial](https://pubmed.ncbi.nlm.nih.gov/26947523/) directly at 115 and the [Cochrane review](https://pure.rug.nl/ws/files/71631497/Schuetz_et_al_2017_Cochrane_Database_of_Systematic_Reviews.pdf) at 118. The primary trial's 28-day counts, 149/761 and 196/785, also appear in the review's **aggregate** ICU forest, analysis 1.1. One experiment reaches the reader by two paths. The review's individual participant analysis uses a narrower respiratory population. Its Table 1 lists 994 of 1,575 for this trial. The guideline quotes the overall adjusted individual participant estimate. Treating 1,546 as the number of patients repeated in that estimate would be a mistake.

We reconstructed the 16 aggregate ICU rows in printed order. Row 8 is 21/33 and 20/35, corroborated by the repeated forest entry, printed odds ratio 1.31 and pooled event total. One automated PDF text extraction dropped the 1 in 21. Totals are 530/2,617 and 586/2,616. Our independent inverse-variance log-odds analysis with DerSimonian–Laird heterogeneity gives zero estimated between-study variance, Q 8.75 and matches the published ICU point estimate and p to displayed precision. The published plot labels its method M-H random. This check targets the numerical result.

| Aggregate ICU input | Odds ratio | 95% CI | Two-sided p |
|---|---:|---:|---:|
| Each trial once | 0.876 | 0.765–1.003 | 0.0552 |
| Omit trial 16 | 0.952 | 0.808–1.121 | 0.5518 |
| Count trial 16 twice as independent | 0.839 | 0.746–0.944 | 0.0036 |

The last two rows are stress tests. Repeating one trial at a time crosses 0.05 in six of 16 runs. Omitting one at a time crosses in five. These are correlated perturbations of a selected analysis. The published forest includes trial 16 once. We found no arithmetic double-counting by the guideline, and the recommendation predates both added descriptions.

## What later ICU evidence resolves

[MULTI-CAP](https://pubmed.ncbi.nlm.nih.gov/40663137/) directly enrolled ICU patients with community-acquired pneumonia. Both groups considered procalcitonin for stopping on days 3–7. The intervention added molecular testing and an early decision algorithm. Median days alive without antibiotics by day 28 were 19 in both groups, with a reported difference of zero (95% CI −4 to 4). Cumulative antibiotic duration was three days shorter in the intervention arm. This illustrates how endpoint choice changes the summary. The comparison cannot isolate a procalcitonin effect.

## Checks and coverage

Europe PMC snapshot on 29 December 2026. Four forward searches returned 12, 28, 8 and 15 citations respectively for the cohort, French trial, 2024 guideline and MULTI-CAP. The 63 links reached 61 papers. Of 29 recovered full texts, two cited both the cohort and trial. There were 31 unique source-to-paper links with anchored references, 44 contexts, 28 links without PMC records and four unavailable. The 2019 ICU guideline was sought separately as a temporal control. NICE was located separately as an institutional comparison. This targeted search cannot estimate prevalence.

[Acquisition](icu_scope_fetch.py) retains inaccessible links. [Checks](icu_lineage.py) bind assertions to the reference ID, target PMID and containing paragraph. [Lean](GuidelineScope.lean) checks rounding bounds, the inability to infer implementation from two durations and invariance of endpoint membership to another citation path. Statistical code treats identical endpoint keys with conflicting counts as unresolved. Semantic matching and the forest transcription require source inspection. Gemini independently compared the two abstracts with four passages stripped of publication identifiers and found both scope changes. No human adjudication.
