# What happens after a veteran appears on a risk list?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FREACH_FLOW.md). Please use public evidence only.

The [US Government Accountability Office](https://www.gao.gov/assets/gao-22-105165.pdf) counted 351,234 REACH VET identifications for 98,814 veterans from February 2017 through June 2021. There were **252,420 repeat appearances (71.9%)**. Providers could decide whether another contact was needed after reviewing the record. Equal monthly list lengths therefore need not imply equal outreach work.

## What the records show

* **Two ways to flag risk.** GAO Figure 3 counts 69,450 veterans on the algorithmic list alone, 64,978 with a clinical high-risk flag alone and 29,364 with both at some point in the review period. Only 17.9% of the 163,792 people in either group appear in both. This comparison spans years. It cannot establish which approach was more accurate, whether clinicians already recognised risk without formally flagging it, or whether the two signals coincided.
* **Timing changes the apparent novelty.** Of the 98,814 people on the model list, 74,888 had no prior high-risk flag. Of those, 5,438 received one later, leaving 69,450 without one during review. Comparing the model with all flags ever recorded changes the measure from 75.8% to 70.3%. A later flag could itself follow outreach.
* **Service performance.** The [VA report to Congress, REACH VET section](https://www.govinfo.gov/content/pkg/CMR-VA1-00199349/pdf/CMR-VA1-00199349.pdf#page=35) reports 99% care evaluation, 98% attempted outreach and 89% successful outreach at the end of fiscal 2023. The nine-point difference is between reported indicators. The passage does not specify enough about repeat eligibility to assign these rates to all earlier list entries or infer a treatment change. It distinguishes routine contact for new identifications from clinically indicated contact for repeats.
* **What implementation support changed.** A [23-facility evaluation](https://doi.org/10.1176/appi.ps.20230277) used a pre/post design with a time term. Only documented outreach attempts among four implementation measures showed a significant association with facilitation (odds ratio 1.38, 95% CI 1.08–1.76). That is not an estimate of additional successful contacts or avoided deaths.
* **What a patient heard.** An [early local account](https://doi.org/10.1176/appi.ps.201800242) reports 313 identified veterans, 207 decisions to reach out and 22 documented disclosures of statistical risk identification. The authors note that disclosure may have occurred without documentation. These local counts cannot be combined with the later national indicators.

## Did the comparison preserve local capacity?

GAO and the implementation study describe selection in the top 0.1% **at each facility**. The [retraining study](https://doi.org/10.1038/s44184-025-00143-9) describes ranking each month and matching the number of flagged veterans with justice programme contact, averaging 672. I could not establish from that description whether each facility's allocation was preserved. A subgroup count is also different from a whole-facility quota.

How much could this matter? Consider a hypothetical five-case advantage in one month, inspired by the [rounded study estimate](REACH_SELECTION.md). Count one substitution when a flagged person leaves and another enters while enforcing facility quotas. Each substitution can change the count with a recorded event by at most one. Across **both** rankings, four substitutions cannot erase a lead of five, five can tie it, and six can reverse it.

|Synthetic ranking|One pooled list of 672|Two lists of 336|Substitutions|
|---|---:|---:|---:|
|Original|78 events captured|81|3|
|Revised|83 events captured|80|3|

[Python](reach_flow.py) constructs two equally sized sites with identical individuals, outcomes and ordering within each ranking across the two allocation rules. Each pooled list assigns 339 slots to one site and 333 to the other. [Lean](ReachFlow.lean) checks the general counting bound and the GAO arithmetic. This is a sharp possibility result. We do not know the real substitutions or whether local quotas would change the study result.

## What to retain in an audit

For each facility and month, compare both rankings under the actual quota. Count entrants, exits, repeats, outreach attempts, confirmed conversations and care changes. Record when the clinician judged further contact unnecessary and why, separately from inability to reach someone. Report outcomes for displaced people as well as those newly selected. Evaluate a ranking change against the same staffing budget. The [mortality study](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2836124) evaluates programme inclusion, leaving this comparison open.
