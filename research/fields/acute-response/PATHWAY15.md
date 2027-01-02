# Where did the reduction in low-grade prostate cancer diagnoses occur?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPATHWAY15.md). Please use public evidence only.

The discussion under statement 15 of the [2023 AUA/SUO guideline, Part II](https://doi.org/10.1097/JU.0000000000003492) addresses a biopsy-naïve patient with a suspicious MRI. It presents the GÖTEBORG-2 trial as a comparison among men with PI-RADS 3–5 findings and reports a 50% reduction in grade group 1 diagnoses and a 27% reduction in grade group 2 or higher diagnoses. **Those percentages cannot be read as effects among the men with suspicious scans.**

The [trial](https://doi.org/10.1056/NEJMoa2209454) randomised screening pathways. In the reference arm a PSA of at least 3 ng/mL prompted systematic biopsy with additional targeting of suspicious lesions. The experimental pathway generally used targeted biopsy for positive scans, with exceptions including high PSA. The trial report analyses MRI and biopsy findings for PSA at least 3. Its primary detection rates use the full screening arms.

## Rebuild the comparison from Table 3

The denominators below include men who did not receive a biopsy. Each numerator is a diagnosis, not an estimate of all disease present. GG1 is Gleason 3+3. GG2+ combines the three higher score columns.

| MRI result | Reference GG1 | Experimental GG1 | Reference GG2+ | Experimental GG2+ |
|---|---:|---:|---:|---:|
| Not done or not assessable | 1/23 | 7/41 | 1/23 | 4/41 |
| PI-RADS 1–2 | 40/240 | 0/488 | 9/240 | 2/488 |
| PI-RADS 3–5 | 31/142 | 59/267 | 58/142 | 104/267 |
| All screened, Table 2 | 72/5,994 | 66/11,986 | 68/5,994 | 110/11,986 |

Among men with positive scans, GG1 detection was **21.83% versus 22.10%** and GG2+ detection was **40.85% versus 38.95%**. These are descriptive post-randomisation comparisons. They neither prove equivalence nor identify the causal effect of omitting systematic cores.

Divide every stratum’s diagnoses by the full size of its own arm and subtract reference from experimental. Per 10,000 screened, the GG1 difference decomposes into **−66.73** from PI-RADS 1–2, **−2.49** from PI-RADS 3–5 and **+4.17** from unavailable scans, summing to **−65.06** before rounding. A lower contribution per screened person can coexist with a slightly higher conditional rate because the proportion with positive scans also differs.

## Which analysis supplies the two percentages?

| Trial Table 2 | GG1 relative risk | GG2+ relative risk |
|---|---:|---:|
| Primary | 0.46 | 0.81 |
| Per protocol | 0.43 | 0.74 |
| Modified per protocol | 0.42 | 0.73 |

Halving follows from the rounded primary GG1 percentages of 1.2% and 0.6%. The exact reduction is 54.2%. The guideline’s 27% GG2+ reduction matches the modified per-protocol relative risk and can also be obtained from rounded 1.1% and 0.8% rates. The primary GG2+ relative risk is 0.81 (95% CI 0.60–1.10), a relative reduction of 19.1%. No single displayed analysis supplies both pairs of percentages. The authors’ calculation route is unknown.

## What survived citation?

The [paired biopsy study](BIOPSYGRID.md) is reference 10 in the guideline. The [2024 systematic review](https://doi.org/10.3390/diagnostics14171864) retains its 8.8% figure, 41 of 466 men reaching GG3+ by either method. The randomised trial is guideline reference 11. These sources address different populations, cutoffs and interventions. An audit must preserve eligibility, when the decision occurs, the comparison arms, threshold and denominator alongside each number.

The guideline makes additional systematic sampling conditional and discusses uncertainty. This discrepancy concerns the supporting explanation. It does not establish that a recommendation would change. This audit is confined to the 2023 article. The wording of the [2026 update](https://doi.org/10.1097/JU.0000000000004995) was not verified.

[Replay](pathway.py) checks three archived XML files, recomputes all six relative risks, sums the MRI strata and reconciles both outcomes to the primary totals.
