# What could one intervention establish?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fscan_claims.md). Please use public evidence only.

The [2022 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9658041/) compared patients with and without bleeding progression on a scheduled repeat head CT. **Everyone in the main comparison received the scan.** A relationship between what the scan showed and subsequent treatment cannot by itself establish how the same patients would fare without scheduled imaging.

## One event and two descriptions

[Results, page 5](https://www.mdpi.com/1660-4601/19/21/14311/pdf?version=1667372139#page=5) says nobody without neurological deterioration needed intervention. [Discussion, page 6](https://www.mdpi.com/1660-4601/19/21/14311/pdf?version=1667372139#page=6) describes the one surgical case as neurologically stable with an enlarging subdural bleed and midline shift on repeat imaging. This is a direct conflict if both statements use the same clinical time window. Table 5 explicitly measures deterioration after the scheduled scan. Someone stable at the scan could deteriorate later. No linked timeline establishes that explanation.

[Lean](ScanClaims.lean) checks the conflict conditional on the shared window and supplies a counterexample with different windows. The tables alone do not settle this. Among 34 patients with progression, one received intervention and two deteriorated later. The overlap can be zero or one. Neither allocation identifies whether surgery improved the outcome.

## What the reported tests can distinguish

Table 3 has 1 intervention in 34 patients with progression and 0 in 155 without. Conditional on one event, the probability under independence of placing it in the smaller group is 34/189. Placing it in the larger group gives a two-sided Fisher p of 1. **The smallest possible exact p was 0.180.** The first total allowing p below .05 is two events, both in the smaller group. At the paper's .005 threshold the first is four, all in that group. These are attainable values conditional on margins, not prospective power calculations.

The methods specify Yates correction for the associations in Tables 3, 5 and 6. The timing analysis in Table 4 is shown for comparison. The [checker](scan_claims.py) reads each printed cell, ignoring inconsistent totals for the calculations.

| Table | Printed p | Yates | Pearson | Fisher |
|---|---:|---:|---:|---:|
| 3 Intervention | .18 | .403 | .032 | .180 |
| 4 Initial CT timing | .73 | .871 | .725 | .711 |
| 5 Later deterioration | 1.0 | 1.000 | .865 | 1.000 |
| 6 Readmission | .97 | .966 | .609 | .638 |

The uncorrected approximation is poor with one event. Its nominal .032 is a warning about method choice. All three analyses miss the stated .005 threshold. Agreement to printed precision cannot identify software settings.

Two further conflicts affect interpretation. Table 4 labels 37 of 192 as progressing on scheduled scans, while the flow excludes three patients before scheduled assessment and Table 3 reports 34 of 189. Two early emergency operations and one death are described. Table 6's component rows give 187 patients and 179 non-readmissions, against totals of 189 and 181. Yates on 187 reproduces .97. Changing the 147 non-readmissions to 149 gives .95. That hypothetical repair has no priority over other explanations.

## What travelled

Europe PMC returned seven citing records for PMID 36361190. Three had linked PMC identifiers in the search response. The four linked passages are classified by their use of this paper. Verification checks each citation target and paragraph hash. Interpretation remains a reading of the surrounding text.

* A [later anticoagulant study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12734339/) repeats the recommendation against routine scanning in stable patients in its discussion. It attributes the recommendation to the source.
* The [older-adult Delphi consensus](https://pmc.ncbi.nlm.nih.gov/articles/PMC12296501/) cites the paper when motivating the need for guidance. Its advice is conditional on clinical changes, medication and lesion features. There is no evidence that the conflicting sentence determined a vote.
* A [later cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC13644175/) cites the paper for risk associations. The source used several of those features to select patients for imaging. Table 2 does not stratify subdural thickness at 5 mm. The source reports no association in its antiplatelet subanalysis. It also discusses external literature. A criterion, a result in that cohort and a result cited from elsewhere need separate entries in an evidence graph.

The [selective imaging audit](rescan.md) concerns a different population. It shows the complementary problem when a policy changes who is observed. Neither study alone establishes the comparative clinical benefit of the two strategies.
