# Whose functioning is available to compare with symptoms?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSDS_REGISTRY.md). Please use public evidence only.

Across 42 matched ClinicalTrials.gov records, at least **1,343 of 17,422 symptom-analysis entries (7.71%)** cannot be paired to a disability-analysis entry in the same study arm. This counts analysis denominators. It does not identify people with poor outcomes, and a missing analysis entry need not mean a questionnaire was never collected.

| Records | Trials | Disability N smaller / equal / larger | MADRS N | SDS N | Minimum outside SDS |
|---|---:|---:|---:|---:|---:|
| All matched | 42 | 27 / 14 / 1 | 17,422 | 16,082 | 1,343 |
| Any vortioxetine arm | 9 | 8 / 1 / 0 | 4,430 | 3,387 | 1,043 (23.54%) |
| Other trials | 33 | 19 / 13 / 1 | 12,992 | 12,695 | 300 (2.31%) |

The split is exploratory and includes placebo and active comparators. Seven of eight trials with SDS N more than 15% below MADRS N had a vortioxetine arm. Design, population, sponsor, era and statistical methods vary together. These data cannot attribute the gap to a drug or motive.

## What counts as missing?

The [lurasidone record](https://clinicaltrials.gov/study/NCT01421134?tab=results) sets the total missing when nonparticipation in work or education is unrelated to illness. [Three](https://clinicaltrials.gov/study/NCT00797966?tab=results) [other](https://clinicaltrials.gov/study/NCT01052077?tab=results) [records](https://clinicaltrials.gov/study/NCT01360645?tab=results) allow an exception for that work item when averaging the domains. Their aggregate denominators differ by 57 of 1,168. The remaining 38 are unclassified by the narrow text rule in the extractor. No numeric gap is assigned wholly to employment. Applicability, different visit requirements, dropout and analysis choices all matter. The [post hoc lurasidone analysis](LUR_JOINT.md) illustrates how a new definition can change who is included.

## A sensitivity analysis can agree without measuring work

Six of the nine trials in the [vortioxetine meta-analysis, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5346512/) match this strict screen. In those six, including all arms, 928 of 3,163 symptom entries are outside the disability analysis at minimum. The other three first report MADRS remission as secondary. The meta-analysis uses its own doses and populations. Its nine trials are not the nine in the drug-name row above.

The authors explicitly address unemployment and report similar treatment estimates and unchanged conclusions under alternative scoring. The case-report-form rule made no substitutions. Other rules imputed the mean of the two remaining domains or the worst possible work score of ten. These are useful checks on the composite outcome.

For a person with no work item at either visit, let the sum of social and family impairment fall from ten to six. Any constant work score gives a four-point improvement. Mean substitution gives six points of improvement. If a meaningful hidden work score instead changed from zero to ten, the three-domain total would worsen by six points. [Lean](SdsRegistry.lean) checks the algebra. This example concerns raw individual changes. It does not imply cancellation in baseline-adjusted models, threshold remission or intermittent missingness. When there is no applicable role, even a hypothetical work score needs justification.

For an audit of actual capacity, record work eligibility and reason at each visit, role entry and exit, retained domain scores and the exact analysis set. An unchanging imputation cannot show whether someone regained the opportunity to work.

## Sampling and checks

[Extractor](sds_registry.py) queried the [registry API](https://clinicaltrials.gov/data-api/about-api/search-areas) on 31 December 2026 for randomised records with posted results, major depressive disorder in the condition search, Sheehan Disability Scale and MADRS or Montgomery in the outcome search. Of 63 hits, one lacked a paired result title, ten had a nonprimary first MADRS match and ten more lacked exactly matching time-frame strings. For each retained record we used the first matching result titles in registry order and matched arm titles. This operational sample is neither exhaustive nor a prevalence estimate. Equal time labels do not guarantee equal methods.

Aggregate extract and [checks](sds_summary.py) preserve the counts. For each arm subtract disability N from symptom N, flooring at zero. This lower bound requires no assumption of nesting. [One record](https://clinicaltrials.gov/study/NCT02720198?tab=results) has three more disability than symptom entries. Subtracting grand totals would incorrectly cancel three missing pairings elsewhere. Equal denominators cannot establish individual overlap either.

[Which treatment did the registry actually compare?](SDS_PAIRS.md)
