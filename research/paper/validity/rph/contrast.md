# How much of the refill comparison survives a change of comparator?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcontrast.md). Please use public evidence only.

We traced the other three trials in [Figure 8](https://doi.org/10.1371/journal.pmed.1003959.g008) after checking the [South African comparison](schedule.md). All four contribute information about packages that include different refill intervals. Only the Zimbabwe trial offers a three-month comparator with both the same annual clinical assessment schedule and the same community refill group structure as its six-month arm. The forest plot uses the facility comparator there. That choice fits a question about replacing a facility programme. It changes what can be said about refill duration alone.

## Two comparisons within the same randomised trials

Published cluster-adjusted retention differences at 12 months in percentage points, six months minus three. The two estimates within each trial share an arm. They cannot be treated as independent replications.

| Trial | vs three-month facility (95% CI) | vs three-month community (95% CI) | What still differs in the community comparison |
|---|---:|---:|---|
| [Zimbabwe](https://pmc.ncbi.nlm.nih.gov/articles/PMC7172979/) | +1.2 (−1.0 to +3.6) | +0.1 (−2.4 to +2.6) | Supply interval and associated collection logistics |
| [Lesotho, Table 2](https://wiredspace.wits.ac.za/server/api/core/bitstreams/8915c236-07f0-4725-8d40-17ec64b24bf0/content#page=7) | −1.3 (−3.0 to +0.5) | −1.2 (−2.9 to +0.5) | Community groups versus distribution points as well as supply interval |

All four lower limits exceed the studies' −3.25-point threshold. None excludes zero. Moving the comparator changed the point estimates without overturning retention noninferiority. The shifts alone do not estimate the effect of changing delivery site. Both trials randomised facilities. Their adjusted results above are transcribed, not recomputed from individual records.

## A bigger change in what gets measured

Differences below are crude percentage points from each trial's own Tables 2 and 4. Testing here uses everyone enrolled, including those no longer due for a test. The trials also calculate coverage among those due. See the [Lesotho viral load table](https://wiredspace.wits.ac.za/server/api/core/bitstreams/8915c236-07f0-4725-8d40-17ec64b24bf0/content#page=10).

| Six months compared with | Retained | Tested | Suppressed / enrolled | Suppressed / tested |
|---|---:|---:|---:|---:|
| Zimbabwe facility | +2.57 | −37.77 | −37.87 | −6.15 |
| Zimbabwe community | +0.78 | −35.09 | −35.46 | −6.73 |
| Lesotho facility | −2.32 | −10.84 | −10.90 | −0.31 |
| Lesotho community | −1.80 | −3.92 | −3.68 | +0.24 |

In Lesotho 1,263/1,880 had documented suppression in the six-month arm. That compares with 1,482/1,898 at facilities and 1,104/1,558 in community groups. The apparent deficit shrinks by 7.22 points with the second comparator. Among those tested the small difference crosses zero. Conditioning on testing changes the population. It cannot establish better biological control.

In Zimbabwe only 113/1,546 in the six-month arm had results. The trial describes a district with unusually high testing and no six-month facilities. Even the closer comparison leaves a large measurement gap. The [review](https://doi.org/10.1371/journal.pmed.1003959) discusses this problem. We found no reason to count both comparisons together as independent evidence.

## A denominator change that cannot reverse the crude difference

[INTERVAL](https://doi.org/10.1016/S2214-109X(21)00039-5) changed clinic visits along with dispensing in Malawi and Zambia. The trial flow records 3,099 and 2,896 randomised to six and three months. Its primary analysis used 2,981 and 2,726 with known outcomes. Figure 8 instead divides the same retained counts (2,729 and 2,356) by all assigned.

* Known outcomes give +5.12 points unadjusted. The paper reports +5.0 after cluster adjustment (95% CI +1.0 to +9.1).
* Counting all missing as failures gives +6.71 points unadjusted.
* Over all binary assignments to the 118 and 170 missing outcomes the completed sample difference spans +0.84 to +10.51 points. Even the worst assignment leaves a positive difference. This bounds the observed proportions, without sampling or cluster uncertainty.

[Exact calculations](contrast.py) use manually transcribed aggregate counts. [Lean](Comparator.lean) verifies the INTERVAL sign and a separate identification result. In an additive model with unconstrained component effects on an integer scale, a change in distribution method can offset any assumed effect of refill duration while preserving the three observed arm means. With that change fixed to zero, the community arm difference identifies the refill term within the model. It remains an assumption that no other co-intervention changes. Neither this analysis nor the schedule audit establishes that a guideline changed.

[Design audit](design.md) tests which timing effects can be isolated by combining these trial arms.
