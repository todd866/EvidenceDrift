# When 736 screws describe 75 patients

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fscrew_counts.md). Please use public evidence only.

A [robotic fixation paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11188516/) cites four references together for a reduction in surgical complications with minimally invasive surgery. One is the [48-person cohort with conflicting complication counts](spine_counts.md). Removing that reference still leaves three studies. What do those studies establish?

| Reference | Comparison available | What survives |
|---|---|---|
| [9](https://pmc.ncbi.nlm.nih.gov/articles/PMC9694850/) | Percutaneous vs open, 26 vs 21 patients | Two vs six perioperative complications. Fisher P = .115 if each event represents a distinct person. The paper reports .115. The event list includes intraoperative events. |
| [10](https://pmc.ncbi.nlm.nih.gov/articles/PMC9192405/) | Minimally invasive vs open, 48 vs 27 | Specific screw malpositions and revisions. Also lower blood loss and shorter operating time and stay. These measure different outcomes. |
| [29](https://pmc.ncbi.nlm.nih.gov/articles/PMC10556924/) | Three underlying disorders, all minimally invasive | No open arm. |
| [30](https://pmc.ncbi.nlm.nih.gov/articles/PMC8127240/) | Percutaneous case series, 24 patients | Reports 11 with postoperative medical complications. No open arm. |

The group contains comparative evidence favouring the technique on some measures. It supplies neither four independent tests of overall complication risk nor a randomised estimate of benefit. The next sentence cites reference 9 alone as demonstrating reduced *postoperative* complications. Its source explicitly says the evidence was insufficient to demonstrate a difference in *perioperative* complications. The later sentence changes both certainty and time window. The original authors describe a possible trend and acknowledge the small sample.

For the [second citing paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13091908/), reference 16 is the same 48-person cohort. [Reference 17](https://pubmed.ncbi.nlm.nih.gov/23992936/) does include controls. Its abstract describes 165 trauma patients over 50, including 111 controls, across admissions for spinal fractures. It supports a comparison with other fracture patients. The abstract alone does not establish a restriction to fusion recipients or controls otherwise in good health. Full subgroup analyses remain unverified. [Citation checks](citation_groups.py) confirm the six reference identities and sentence groupings in the two versioned XML files. Interpretation is manual. The sentence splitter is specific to these citation styles.

## A false alarm the audit should prevent

Reference 10 reports 37/486 vs 41/250 screws malpositioned alongside P = .095. A two-sided Fisher test on those screws gives P = .000367 if they are treated as independent. Screws from a single operation share a patient. The methods specify Mann–Whitney for counts of misplaced screws and a separate chi-square analysis for affected patients.

Table 1 lets us reconstruct the construct sizes exactly. For example, 168 screws in eight-screw constructs imply 21 patients. The size comparison gives P = .08252 without continuity correction, rounding to the printed .083. With correction it gives .08360. This is an internal check on the test convention. For the other endpoints, 20/48 vs 16/27 people had a misplaced screw (Fisher P = .158) and 1/48 vs 2/27 needed revision (Fisher P = .293). These Fisher calculations are sensitivity checks.

[Enumeration](screw_counts.py) partitions misplaced screws within each size stratum. Each patient receives between zero and the construct size. Combining strata, fixing the number affected and deduplicating sorted patient counts leaves 278 minimally invasive and 1,075 open histograms. No incidence is inferred from the relative number of histograms. No adjustment for case selection is possible here.

* Across 298,850 pairs the asymptotic tie-corrected two-sided rank test spans P = .00638 to .59987 without continuity correction. Of these, 1,979 round to .095. With correction 1,845 do. The reported P is compatible with a patient-level analysis.
* Restricting to pairs that reproduce .095, the difference in the fraction with **at least two** misplaced screws spans −25.23 to 0 percentage points, minimally invasive minus open. For **at least three** it spans −27.55 to +5.56 points. Both correction conventions give these limits. These are exploratory thresholds with no presumption of clinical importance.
* The positive direction for three or more requires at least one patient with eight or more misplaced screws. Under a seven-screw cap on misplacements it disappears. This is a sensitivity condition, not a claim about plausible surgery.

[Lean](ScrewCounts.lean) verifies two integer assignments with identical size-specific totals and affected counts. One gives 1/48 vs 8/27 at the three-screw threshold, another 8/48 vs 4/27. [Independent SciPy checks](test_screw_counts.py) give P = .09533 and .09517 for the two underlying rank comparisons. The normal approximation is outside the Lean proof. A histogram of misplaced screws per patient in each group would resolve this ambiguity. A count threshold alone cannot establish harm, so preserve injury and revision outcomes separately.
