# Can 52 node-positive liver cancers fit into 34 advanced stages?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNODESTAGE.md). Please use public evidence only.

All eleven marginal p-values in [Huang et al., Table I](https://www.spandidos-publications.com/10.3892/ol.2017.6532) reproduce to the displayed precision using Pearson tests. Yet **no joint table fits the stage and node counts** if both describe the same assessment under standard hepatocellular carcinoma TNM rules. This changes how we read the nodal association in [our earlier audit](NEDDPAIR.md).

[Publisher PDF, page 3](https://www.spandidos-publications.com/10.3892/ol.2017.6532/download#page=3) and [archived table](https://pmc.ncbi.nlm.nih.gov/articles/PMC5588169/#tI-ol-0-0-6532) agree.

| NEDD4 | Total | I or II | III or IV | Node positive | Forced early and positive |
|---|---:|---:|---:|---:|---:|
| Positive | 55 | 30 | 25 | 42 | 17–30 |
| Negative | 23 | 14 | 9 | 10 | 1–10 |
| Total | 78 | 44 | 34 | 52 | 18–40 |

Under [AJCC 6, liver chapter](https://www.facs.org/media/tauiudl3/ajcc_6thed_cancer_staging_manual_part1.pdf#page=133) and [AJCC/UICC 7, table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4062385/), stages I and II require N0 and M0. Even putting every advanced case into the node-positive group leaves 18 positives outside it. The 140 joint count tables compatible with the margins alone all violate this requirement. A single reporting mistake could account for many cases. This does not count erroneous patient records.

**Scope.** The article does not specify a TNM edition or clearly link the two assessment times. A clinical stage assigned before surgery and a later pathological finding could refer to different information. Later metastases, a coding convention or table assembly could also explain the mismatch. The counts alone cannot select an explanation. An aggregate cross-tabulation of stage by nodal status in each marker group, with staging edition, clinical/pathological basis and dates relative to surgery, would resolve the key ambiguity.

## What survives a change in assumptions?

* **Label reversals.** Reversing only the nodal yes/no labels leaves at least four conflicts, all in the negative marker group. Reversing only the stage labels leaves twelve. Reversing both admits a consistent table. The node-positive rates would then be 13/55 versus 13/23, reversing the association while preserving Pearson p = 0.00496. Stage direction also reverses at unchanged p = 0.608. This possibility is a test of what the statistics can detect, not a proposed correction.
* **Smallest count changes with labels fixed.** Charge one unit per unit change in either advanced or positive count, keeping group sizes fixed and updating complements automatically. Enforcing positive ≤ advanced costs at least 18 units. At that minimum each group's two counts coincide, anywhere from 25 to 42 and 9 to 10 respectively. All 36 combinations preserve the positive direction, since even 25/55 exceeds 10/23. Pearson p ranges from 0.00162 to 0.873, with 13 combinations below 0.05. Two-sided Fisher gives 12 below 0.05. These scenarios have no assigned probabilities and impose only the stated containment rule.

The unit of evidence here is the set of patients whose characteristics must coexist. Testing the margins separately cannot establish that such a set exists. Until the definitions are reconciled, the reported nodal result should not be used as independent confirmation of a coherent stage–metastasis relationship. This check says nothing about intent or treatment effects.

[Lean 4.37.1 proof](NodeStage.lean) verifies the conditional contradiction, sharp witnesses, minimum-change equality and direction bound over natural counts. [Python enumeration](nodestage.py) reads the hash-pinned XML, checks the labels, enumerates the tables and computes the tests. The staging rule and its applicability are external premises. Lean does not certify the clinical interpretation.
