# Who made it into the shoulder fracture trial?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fpreference.md). Please use public evidence only.

Across 33 UK centres, the [PROFHER screening analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC6751812/) describes 1,250 patients. Its reviewers set aside 570 with other reasons for exclusion. Among the remaining 680, they attributed 117 exclusions solely to lack of surgeon equipoise. Another 313 did not consent and 250 entered the randomised trial. The classification of surgeon exclusions came from reviewing recorded reasons. It cannot tell us how a surgeon acquired a preference.

## Selection has a measurable direction

Reconstructing the two stages from Table 3 gives the following counts. The denominator for each percentage is the full row.

| Fracture | Surgeon exclusion | Did not consent | Randomised |
|---|---:|---:|---:|
| One or both tuberosities involved | 69 | 229 | 193/491 (39.3%) |
| Neither involved | 48 | 84 | 57/189 (30.2%) |

Selection already differed at the surgeon stage (14.1% vs 25.4% excluded). Consent among those remaining was 193/422 versus 57/141. The two stages select in the same direction here.

Age shows a difference even if we assign all 19 missing ages against it. Among patients under 65 the entry rate can range from 108/268 to 108/249 (40.3–43.4%). Among older patients it ranges from 142/431 to 142/412 (32.9–34.5%). Only the non-randomised groups have missing ages. The minimum gap is 5.8 percentage points. These are descriptive bounds, without adjustment for fracture pattern or centre.

## Two age summaries cannot be standard deviations

[Table 4 in the PDF](https://eprints.whiterose.ac.uk/id/eprint/153626/1/document.pdf#page=6) labels the age columns mean (SD). For the 117 surgeon exclusions the two preference groups with known ages give these numbers. Eighteen preferences were missing and two more ages were missing among the 58 advised against surgery.

| Surgeon preference | Known ages | Under 65 | Mean | Printed SD | Lower bound on SD |
|---|---:|---:|---:|---:|---:|
| Surgery | 41 | 16 | 68.0 | 2.06 | 2.389 |
| No surgery | 56 | 12 | 72.4 | 1.76 | 3.873 |

For k of n observations below a threshold, let d be the smallest possible distance of the mean above that threshold after rounding. Those k observations contribute at least k d² to the sum of squared deviations. The others must collectively balance at least k d of shortfall, contributing at least (k d)²/(n−k). Thus sample variance is at least n k d²/((n−1)(n−k)). The check allows an extra 0.005 on each printed SD and 0.05 on each mean. Both contradictions survive. The other eight age columns in Tables 3 and 4 pass this necessary condition. Several are overlapping totals.

A pooled independent t test treating the two numbers as SDs gives p ≈ 2.67 × 10⁻¹⁹. Treating them as standard errors gives SDs near 13.2 years and p ≈ 0.108. The reported p = 0.105 is attainable with means rounding to the printed values under that interpretation. This is consistent with a labelling error. We cannot establish the cause from the table. Neither number enters the randomised treatment effect.

## Could selection change the clinical conclusion?

The [main trial](https://pubmed.ncbi.nlm.nih.gov/25756440/) estimated a 0.75-point advantage for surgery on the 0–48 Oxford Shoulder Score over two years (95% CI −1.33 to 2.84). Its sample size assumed a five-point clinically important difference. The [full report](https://www.ncbi.nlm.nih.gov/books/NBK280155/) gives 231 contributing participants. Treat 0.75 as the effect for the entire randomised group for this sensitivity calculation.

To make the average benefit across 680 reach five, **the other 430 would need to average 7.47 points**. If the trial effect also applies to all 313 who declined, **the 117 excluded by surgeons alone would need to average 25.45 points**. These follow from weighting subgroup mean effects by headcount. They depend on a common outcome and time horizon, comparable survival and missingness handling, and the assumed effects in represented groups. They are neither estimates for those omitted nor individual treatment thresholds. Opposing subgroup effects could also cancel.

The paper gives agreed treatments among non-consenters. It supplies no randomised comparison for either omitted group. A complete check would link screening reason, actual treatment and the same longitudinal outcomes for all three groups, retaining treatment changes and deaths. A non-randomised comparison would still need a credible way to handle why each option was chosen.

[Source check](preference.py) · [Tests](test_preference.py) · [Lean proof](Preference.lean). The proof works on lists of rational deviations from the true mean in thousandths of a year and verifies both contradictions. Assignment of table cells to variables and the transport scenarios are separate from the proof.
