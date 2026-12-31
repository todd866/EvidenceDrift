# What does a hospital's trauma score measure?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Ftargets.md). Please use public evidence only.

A shared target can make different services look alike. The same decision rule can also produce very different scores if the services see different injuries or have different travel times. The Dutch example gives us a way to separate three questions. Who counts? Which cases can be recognised in time? What explains the decisions clinicians made?

## A real institutional choice

The [Dutch National Health Care Institute's September 2025 update](https://www.zorginstituutnederland.nl/site/binaries/site-content/collections/documents/2025/09/30/infographic-evaluatie-advies-bevordering-implementatie-multitraumanorm/infographic-herzien-advies-multitraumanorm.pdf) puts the 90% major trauma routing standard in insurer quality discussions and the ambulance purchasing letter (p. 5). It proposes exploring an exclusion for frail older people alongside a decision aid for appropriate care (p. 2). An exception might better respect treatment goals. This document establishes a proposed change and an institutional incentive. It supplies no evidence of gaming or implementation.

## An age gradient survives a counting problem

The [national registry study, 2016–22](https://link.springer.com/article/10.1007/s00068-025-02897-5) reports people aged at least 70 with Injury Severity Score (ISS) ≥16. Table 1 and Results label 6,321 and 4,578 as first destinations. Methods puts 458 transfers in both groups. If those are the only overlaps, there are 10,441 distinct presentations. The reported total of 10,899 assumes disjoint groups. Keep both readings until linkage is clarified.

| Direct to major centre | Results labels | Methods overlap |
|---|---:|---:|
| All aged ≥70 | 58.00% | 56.15% |
| 70–79 | 64.49% | 62.49% |
| 80–89 | 54.16% | 52.50% |
| ≥90 | 40.04% | 39.29% |
| Same routes, omit ≥90 | 59.93% | 58.03% |

Age is a sensitivity analysis only. Frailty was not identified by this calculation. These rates describe an older subset, not national performance. Table 2 raises a separate reconciliation issue. Excluding 458 transfers leaves 4,120 at non-major centres. Its column says 4,100. The two column sizes sum to 10,421 against the printed 10,431. The hospital survival rows including missing match the column sizes. The 30-day rows including missing fall short by 147 and 244 respectively. These discrepancies need a participant flow and outcome definitions before using the mortality comparison to justify an exception.

## How much of the difference can severity explain?

The two pooled ISS bands (16–24 and ≥25) have direct rates of 51.69% and 67.58% under Results, or 49.72% and 66.00% under Methods. Even assigning every person aged ≥90 to the lower band cannot reproduce their observed rate using those band averages. In at least one occupied band the oldest group's empirical rate must fall more than ten percentage points below that band's average under either reading. This is a constraint on counts. Chance, finer injury mix, geography and preferences remain possible explanations.

Which band? Take the following two possible completions of Table 1. Hold even the unpublished age distribution within ISS ≥25 and the transfer distribution fixed. Entries are counts in the reported major-centre column.

| Age | Total ISS ≥25 entries | Transfers | A | B |
|---|---:|---:|---:|---:|
| 70–79 | 2,400 | 135 | 1,770 | 1,590 |
| 80–89 | 1,600 | 60 | 1,054 | 1,054 |
| ≥90 | 327 | 6 | 100 | 280 |

Subtract these cells from each age total for the lower band. Both completions reproduce every age and ISS category count by centre and transfer status used here. For ISS ≥25 the oldest versus youngest rates are **30.58% vs 73.75%** in A and **85.63% vs 66.25%** in B. Removing duplicate transfers gives **29.28% vs 72.19%** and **85.36% vs 64.24%**. These are mathematical witnesses for selected margins, not estimates or reconstructions of individual patients. Even a real difference within a band would not identify a learned clinical convention.

## Three routes to 90% in a separate validation cohort

Use [Utrecht's adult validation data](https://link.springer.com/article/10.1007/s00068-026-03175-8) and the [threshold reconstruction](capacity.md) as an illustration. The historical service routed 648 of 920 severe and 3,862 other cases to higher care. This is neither the national denominator nor a Perth rule.

* With perfect knowledge, keep every existing route and add 180 severe cases. Volume rises from 4,510 to 4,690.
* Using the published ranking alone, the shortest prefix reaching 828 severe cases requires **12,456–14,818** transports to higher care. The 1.25% cut includes 808 severe and at least 11,628 other cases. The 1% cut includes 834 severe and at most 13,990 others. Nesting bounds the other cases at the 828th severe case. This assumes a fixed order within ties. Whole tied blocks may overshoot. The 1% cut itself gives 14,796–14,824. Even the prefix minimum adds 7,946 net routes for 180 net severe cases, with no guarantee they are the same people.
* Hold every route fixed. Remove a direct and b missed severe cases from scoring. With a nonempty remainder the target holds exactly when 9b ≥ 1,800 + a. The smallest possible change drops 200 missed cases and zero direct cases. This extreme gives a bound. No evidence establishes such a subgroup.

The [national ambulance capacity study](https://www.rivm.nl/bibliotheek/rapporten/2025-0012.pdf) makes the information problem concrete. Routing all retrospectively identified ISS ≥16 cases to level 1 adds 665 ambulance hours annually in the model. Including ISS 9–15 raises that to 9,549 (Table 5, pp. 53–56 discussion). ISS is unavailable when crews decide. Neither scenario forecasts deployment of the Utrecht score.

## What to measure in Perth

Keep an invariant series for all consecutive arrivals alongside any changing eligible denominator. Log both versions on the same cases, with explicit exclusions and missingness. Separate hospital team activation from prehospital destination. For research on teaching, cross identical synthetic cases with independently sampled teams and repeat them after rotations. Record private judgements before discussion, then the team decision, then what is written down. Randomise which written rule is shown and balance case order. Estimate shifts after discussion and after exposure to the rule separately. Track ceiling agreement, including cases where everyone makes the same mistake against a prespecified reference. Shared training and common evidence can still produce identical answers. A change after nonrandom rotation alone cannot distinguish teaching from selection.

[Arithmetic](targets.py) · [Witness tests](test_targets.py) · [Lean inequalities](Targets.lean). The proofs condition on the supplied counts and nesting assumptions. They cannot resolve the registry definitions.

### A direct check on the proposed vignette method

[Study 3 of a trauma vignette validation](https://pmc.ncbi.nlm.nih.gov/articles/PMC3948210/) compared 28 emergency physicians in western Pennsylvania with their own 2007–10 records. Median undertriage was 33% on vignettes and 100% in practice. The individual correlation was −0.17 (p = 0.4). The group comparison of discrimination scores gave p = 0.3, while the decision threshold shifted (p < 0.01). Similar ability to distinguish cases remains possible even when clinicians act very differently. A nonsignificant difference cannot establish equivalence.

There was little room to rank doctors. The interquartile range for recorded undertriage was 90–100%, with a median of three moderate-to-severe cases per physician per year. The exercise sampled different cases from clinical practice. Rare events, coding, case mix and transfer constraints can all weaken correspondence. The reference was transfer eligibility, not demonstrated benefit. This study concerns interhospital transfer and cannot estimate Perth activation performance.

So the vignette experiment needs a separate validation sample of actual decisions. Compare repeatability, discrimination and decision thresholds separately. Report events per clinician and the proportion at the ceiling. Test whether the vignette model improves prediction on later actual cases over a model using case and shift information alone, with entire teams held out. If clinical variation is too small to rank clinicians reliably, retain a team-level estimate and report the unresolved individual range. Never infer informal teaching solely from a common answer.
