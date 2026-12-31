# Safe with backup, effective on its own?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FBACKUP.md). Please use public evidence only.

In this [Ugandan trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC9527454/), nurses removed all 150 implants in the two device groups during the first visit. They used additional tools in 22 procedures. The distinction matters for a service deciding what skills and equipment a site needs. The investigators themselves describe training, referrals and the limits of extrapolating to less experienced providers.

## What succeeded?

| Endpoint, from Tables III and IV | Device procedures out of 150 |
|---|---:|
| Intact removal without additional tools | 119 (79.3%) |
| Removal without additional tools, breakage allowed | 128 (85.3%) |
| Removal without a scalpel, other tools allowed | 140 (93.3%) |
| Removal at the visit using any available equipment | 150 (100%) |

These are nested definitions applied to the same procedures. Ten used a scalpel and 18 used forceps, with overlap. No conclusion follows about how many of the 22 would have failed without backup. A service that must complete removal with the device alone cannot use the final row as its observed success rate. Only well-palpable implants were eligible.

## What counted as a complication?

The [filed analysis plan, section 7.3.1, p. 8](https://cdn.clinicaltrials.gov/large-docs/37/NCT04120337/SAP_000.pdf#page=8) and [current registry description](https://clinicaltrials.gov/study/NCT04120337) include breakage or severing among complications. The plan was uploaded on 1 October 2019 before recorded recruitment in December. It discusses wound healing separately. We have not established whether a later amendment changed the classification before outcomes were known.

The [article](https://doi.org/10.1093/humrep/deac179) distinguishes primary, secondary and non-safety complications. The methods place breakage in the last category. Table II's secondary-complication footnote includes breakage, while another footnote places it among non-safety complications. The secondary counts cannot include all breakages. The article explicitly reports 14 breakages among 150 device procedures and none among 75 standard procedures. It reports no serious adverse events. Breakage need not cause clinical injury.

The paper gives a 10 percentage point noninferiority margin for excess complication risk, a one-sided 95% confidence criterion and a reported upper bound of 3.9 points for secondary complications. We evaluated the margin independently. We did not reproduce that particular interval algorithm.

## A change of definition changes what can be concluded

Pool both device groups as planned. Tables II and III analyse treatment received. Two participants received the incorrect treatment. Their movement between the device subgroups leaves the pooled group sizes unchanged. The plan specifies intention-to-treat for complication frequencies. The complete follow-up comparison includes 145 device and 70 standard participants. Five were missing in each arm.

| Outcome definition in those followed | Device events | Standard events | Observed excess, percentage points | One-sided score test P range |
|---|---:|---:|---:|---:|
| Published secondary counts | 2 | 1 | −0.05 | 0.000085 |
| Also count breakage | 12–15 | 1 | 6.85 to 8.92 | 0.133 to 0.356 |
| Also count incomplete healing without treatment | 13–15 | 5–6 | 0.39 to 3.20 | 0.006 to 0.037 |

The last two rows are sensitivity analyses. The original plan lists events but does not uniquely specify pooling every grade into a single test. The last row deliberately broadens the definition in both arms. Slow healing without treatment was more common after standard removal. The score test uses the normal approximation at the constrained binomial maximum likelihood estimate under a 10-point difference. Ranges enumerate conservative count combinations. They are neither confidence intervals nor independent replications.

**Reconstructing the bounds.** Table II counts 14 device participants with breakage or incomplete healing without treatment. Its footnote includes one participant with breakage who missed follow-up. This leaves 13 in the union among those followed. One device wound was still healing without treatment, so 12 or 13 had breakage. Adding the two published secondary events, allowing overlap, gives 12–15. Standard participants had no breakages. Adding all slow healing instead gives the union of 13 with two on the device side and five with one on the standard side.

A review challenged whether the lower count should be 13. Table II identifies one lost participant with an extraction break. It does not establish that the patch recipient missing from follow-up did not have an incision break. In the patch arm five retained breakages plus a separate slow-healing wound, or six retained breakages including that wound, both give the six reported non-safety events. Even fixing the lower count at 13 leaves the decision unchanged. Including the known extraction break outside the follow-up set gives 13–16 of 146 versus 1 of 70, also insufficient to establish noninferiority under the same test assumptions. That asymmetric ascertainment is a sensitivity check.

**Missing outcomes matter.** In the full cohort, at least 14 device participants had breakage. At most two additional secondary events and four other missing observations could add cases. The standard group has one known event and five missing. This conservative envelope admits 14–20 of 150 versus 1–6 of 75, with observed excess ranging from 1.33 to 12.00 points. Both the direction of a statistical decision and the position relative to the margin can depend on missingness.

For the full cohort, at the most favourable device count of 14, the approximate test first clears the margin at four standard events, meaning three additional events among five missing. At 15 device events it requires five standard events. At 18 or more device events no allowable standard count clears the margin. We have no evidence that the missing participants experienced those events.

## A finite-sample check

For the complete-case sensitivity with breakage, assume fixed independent binomial samples and a deterministic test that becomes no less favourable to noninferiority if device events fall or standard events rise. Let X and Y count device and standard events. The null includes risks 11% and 1%, respectively. If the test declares noninferiority at (12,1) or (13–15,1), it must also declare it at every combination of X in {11,12} and Y in {1,2}. At that single null point the four disjoint cells have probability **5.358%**. They alone exceed the allowed 5% false-positive rate. The whole rectangle X ≤ 12, Y ≥ 1 has mass 9.150%.

Consequently no such uniformly level-5% exact test establishes noninferiority on the breakage-inclusive complete-case counts. Conversely, for the published narrow endpoint the null implies a device risk of at least 10%. Even ignoring the comparison arm the probability of two or fewer device events out of 145 is at most 0.000034 under that null. This explains why the endpoint matters. Failure to establish noninferiority does not establish excess harm. The argument does not apply unchanged to clustered outcomes, informative dropout, differently defined endpoints or a different margin.

[Aggregate source checks and calculations](backup.py) · Numerical output · [Independent numerical check](backup_verify.py) · [Lean certificate](Margin.lean). Lean checks the integer arithmetic for the four binomial masses and the implication from monotonicity and a four-cell size cap. The probability model and the clinical classification are assumptions, outside that proof.
