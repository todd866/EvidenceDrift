# How much does the missing randomisation sequence matter?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fblock_audit.md). Please use public evidence only.

A [randomised pilot study of retained haemothorax](https://pmc.ncbi.nlm.nih.gov/articles/PMC11279504/) reports 7 of 10 versus 3 of 10 for both complete drainage and tube removal. The abstract attaches p = 0.003 to removal. The body attaches it to drainage. These are separate outcomes with identical margins. Patient-level agreement is unknown. The paper describes hospital stay, ventilator duration and ICU monitoring as primary outcomes. Their reported p-values are .060, .791 and .490 respectively.

## Can the blocks explain .003?

The trial reports blocks of four and ten participants per group. Suppose five complete independently randomised blocks, two patients per arm per block, six equally likely allocations per block, one binary endpoint per patient, no exclusions after allocation and a sharp null of no individual effect. Use the absolute difference in event counts and include ties. The paper does not specify the exact categorical test.

In a block with m total events, the number of assignments putting k in the early arm is C(m,k) × C(4−m,2−k). [The calculator](block_audit.py) combines the five distributions, keeping only block totals able to generate the observed split. Block order is immaterial. [Lean](BlockAudit.lean) checks the resulting finite certificate, including attainment of both extremes. [Independent tests](test_block_audit.py) enumerate allocations directly.

Nine unordered compositions can produce 7 versus 3. Of 7,776 assignments per composition, between 648 and 1,812 are at least as extreme. Thus **p ranges from 0.0833 to 0.2330**. The smallest directional tail is 0.0417. Ignoring blocks gives two-sided Fisher p = 0.1789 and uncorrected Pearson p = 0.0736. None reproduces .003. The estimated difference is still 40 percentage points. The evidence for its precision changes. An unreported model or a different analysis variable would require separate verification.

## Counting procedures changes the question

The abstract gives 0% versus 30% for additional intervention. Its next sentence describes three thoracotomy patients and four image-guided drainage patients among controls. Table 4 lists **one versus seven interventions**, and separately zero versus three readmissions. At least four distinct control patients must have had an intervention if those descriptions have the same scope. The abstract's three cannot then be the count of patients receiving either procedure.

Assume the single early intervention involved one patient and that the two named types exhaust the control interventions. The unknown number receiving both determines the comparison.

| Control patients with both | Patients receiving any, early vs control | Two-sided exact range across compatible blocks |
|---:|---:|---:|
| 0 | 1 vs 7 | .0139–.0347 |
| 1 | 1 vs 6 | .0278–.0833 |
| 2 | 1 vs 5 | .0833–.1875 |
| 3 | 1 vs 4 | .1667–.3750 |

Only the middle case of 1 versus 6 needs block information to decide which side of .05 the result falls on. Across the five compatible patterns, Lean checks that p < .05 exactly when at least one block had zero events and at least one had three. Neither indicator alone suffices. Ask for the overlap count first, then those two indicators only if needed. A full reanalysis would still seek the participant records, statistical plan, treatment allocation process and timing. These are nominal tests across multiple outcomes.

## What carried forward?

The paper cites an earlier conditional guideline. Its own results cannot have informed that earlier decision. Of five Europe PMC citation records retrieved, two had accessible full-text XML. A [timing study](https://doi.org/10.1186/s12893-025-03004-6) cites the absence of a significant ICU stay difference. A [thoracic anaesthesia study](https://doi.org/10.7759/cureus.111563) cites the pilot in background and discussion. I found no use of the disputed p-value in the reviewed contexts. The remaining three records and the original registration details were not verified. No change to a guideline or to care has been established.
