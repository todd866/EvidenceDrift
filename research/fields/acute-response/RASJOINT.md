# Can every pair of symptoms agree while the arm comparison reverses?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRASJOINT.md). Please use public evidence only.

Yes, in binary tables constructed from the [RASolute 302 assessment](https://health.ec.europa.eu/document/download/a508743b-e642-40ad-b331-f52eaf93c614_en?filename=hta_jca_mp-202623_daraxonrasib_report_en.pdf#page=105). We kept the published count of deterioration events on each of 32 scales in each arm. We then built two synthetic populations that also agree with each other on every pair of scales. The comparison below reverses.

| Synthetic population | Daraxonrasib, out of 248 | Chemotherapy, out of 252 |
|---|---:|---:|
| A, people with events on at least 16 scales | 96 (38.7%) | 32 (12.7%) |
| B, same threshold | 32 (12.9%) | 96 (38.1%) |

**These are constructed counts.** The assessment supplies the single-scale counts. The 496 pairwise overlaps per arm are generated, equal between A and B, and unknown for the actual trial. The result demonstrates information loss. It does not show that the trial effect reversed, or that either arrangement fits its unreported visit histories.

## What the data constrain

Table 37, PICO 3 of the EU Joint Clinical Assessment of Daraxonrasib (Member State Coordination Group, version 1.0, December 2026) gives 2,875 recorded first deteriorations across the 32 EORTC scales on drug and 2,378 on chemotherapy. One person can contribute once per scale, at different visits. The corresponding averages are 11.59 and 9.44 per randomised person. Longer survival and more opportunities to answer can increase these counts. A zero includes censoring. The scales overlap and include functioning and financial difficulties. Sixteen is a mathematical probe chosen as half the scales, with no clinical cut-off implied.

With only those column totals, the following ranges are exact for binary tables. Each row is a separate optimisation.

| Number of scales with recorded deterioration | Drug, possible people | Chemotherapy, possible people |
|---|---:|---:|
| At least one | 133–248 | 107–252 |
| At least eight | 46–248 | 25–252 |
| At least sixteen | 0–179 | 0–148 |
| At least twenty-four | 0–118 | 0–98 |

For an additional sensitivity check, allow only 191 and 154 people respectively to carry any events, padding remaining rows with zeros. These illustrative caps borrow the global health model sample sizes in table 63. They are **not** known limits on who contributed to table 37. Under these caps another pair of constructions gives 72 versus 44 and 24 versus 92 at the sixteen-scale threshold, again preserving all pair tables between constructions.

## Where the information disappears

Take four synthetic people who already have the same 14 flags. Vary fatigue, role functioning and trouble with side effects. Assign the three remaining flags as either

* 000, 011, 101, 110 or
* 111, 100, 010, 001.

Every pair sees 00, 01, 10 and 11 once each. Yet three people cross the threshold in the first arrangement and only one in the second. Repeat across 32 blocks per arm, keeping other records fixed. Even the mean and variance of the number of flagged scales agree between constructions because the first two moments use only single and pair counts. The tails differ.

[Lean 4.37.1 proof](RasJoint.lean) verifies that the threshold indicator cannot be written as a sum of functions of pairs on this block. The [Python checker](rasjoint.py) uses the [source extractor](rasolute.py) to verify the full construction. It prints aggregates only.

For k flags, m people above or at threshold, n people and column totals c, the most events placeable in those m rows is the sum of min(c,m). It must reach mk. The remaining sum of max(c−m,0) must fit in (n−m)(k−1). These conditions suffice. Fill the first group up to its column capacities and put overflow in the second. Cycling continuously through rows within each group keeps row totals within one of each other and uses each cell at most once. The checker tests the rule against all 65,536 four-by-four binary tables and builds both extremes at every threshold in the study.

A histogram of how many scales deteriorated per person would settle this counting question directly. For a question about simultaneous burden, report the histogram at fixed visits alongside deaths, missing forms and people still under observation. Neither the counts nor the synthetic populations replace the [trial's survival and symptom analyses](RASOLUTE.md).
