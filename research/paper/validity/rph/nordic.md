# What survived citation of two Swedish triage studies?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fnordic.md). Please use public evidence only.

The citation ledger records 19 Europe PMC citations of TRAUMALERT and 22 of Karolinska, or 38 distinct records after removing three overlaps. One record is a preprint. These are database records, not independent cohorts. For the archived MED citation responses (seeds 31039800 and 27043772), we joined MED metadata by source and ID and obtained version-one PMC XML for 23 open articles. These cover 26 edges. On 22 edges the explicit body cross-reference points to the seed. Four references have no direct body pointer, which can happen with citation ranges. Fifteen edges remain unread. [Replay](nordic.py) checks the bibliography links and anchors selected for close reading. Selection was exploratory. Counts of claims below are not rates of citation errors.

## A reversal in a hospital audit

The [Bashair Teaching Hospital audit](https://pmc.ncbi.nlm.nih.gov/articles/PMC11734763/) invokes reference 8 twice in its Discussion in support of structured protocols reducing both types of triage error. The [cited Swedish study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5753828/) evaluated full versus limited team assignment. Its own undertriage measure **rose from 17/247 to 24/249**. Its overtriage measure fell. The Sudanese project evaluated a WHO documentation form and reported time to assessment and form use. Its measured endpoints cannot establish the claimed reduction in both errors. This is a statement in an article about a WHO form. It carries no implication that WHO made the statement.

The [matrix reanalysis](matrix.md) shows how a different denominator could produce an apparent fall. The citing article gives no indication it recalculated the Swedish data. That alternative cannot explain the citation without further evidence.

## Where qualifications survive

The [2022 Swedish multicentre paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8917734/) describes lower-tier responses falling without compromising undertriage in its introduction. Its discussion explicitly reports the matrix change from 7.1% to 11.2% across studies and discusses the denominator. The [2019 TRAUMALERT study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6492485/) itself gives both measures. The [registry policy systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9008338/) lists TRAUMALERT as study 9 and discusses the purpose of Swedish triage in general terms. We found no transfer of the disputed four-hospital figures through that passage.

## A policy simulation with inconsistent counts

A [Norwegian evaluation, Tables 1–3 and Discussion](https://doi.org/10.1186/s13049-026-01634-0) cites TRAUMALERT as reference 19 for Nordic context and tiered response. The following discrepancies concern the Norwegian data themselves.

For each patient the analysts recorded only the highest priority criterion. Of 333 assigned to mechanism of injury, 9 were severe. Falls account for 76 of the 333 and 7 of the 9. In a replay deleting all other mechanism criteria, with no fallback, the lost positives are **257 total, 255 nonsevere and 2 severe**. The abstract's 255 is the nonsevere count. The Discussion gives 248 total. Subtracting all 76 falls from the 324 nonsevere patients gives 248 exactly, mixing two populations. We cannot infer how that number was produced.

The starting overtriage fraction is 1,462/1,802. Retaining falls leaves 1,207/1,545 (78.1%). Even allowing arbitrary rescues among the 257, 77.4% is impossible in this model. The Discussion may instead attach 77.4% to removing the entire mechanism group. Removing 324 nonsevere and **eight** severe cases reproduces both 77.4% and the stated 2.1 percentage point increase in misses. Table 2 lists nine severe cases and the Discussion separately mentions eight at the scene. Timing, changes at reassessment or differing eligibility could matter. [Lean](Nordic.lean) verifies the arithmetic. Counts of criteria lost cannot identify the number of calls clinicians would cancel. The paper itself distinguishes criteria from actual activation and labels its proposal hypothetical.

## Which individual criteria are well measured?

The methods specify 95% Wilson intervals. At one decimal precision, both endpoints match Wilson for **13/13** summary rows in Tables 1–2 and **0/21** printed intervals for individual criteria in Table 3. Eighteen of those 21 match a normal Wald interval clipped at zero. Three match neither calculation. Eight more rows display a dash. We used the standard normal 97.5th percentile and compared both limits within 0.05 percentage point. Matching endpoints does not identify the software used.

| Vehicle criterion | Severe / total | Printed interval (%) | Recomputed Wilson (%) |
|---|---:|---:|---:|
| High speed with specified restraint or airbag condition | 1/68 | 0–4.3 | 0.26–7.87 |
| Rollover | 0/68 | absent | 0–5.35 |
| Trapped | 0/9 | absent | 0–29.91 |
| Ejection | 0/1 | absent | 0–79.35 |

The discussion's maximum of 0.2% conflicts with the first row's 1.47%. All four point estimates remain below 20%. The [2011 US field triage panel](https://www.cdc.gov/mmwr/preview/mmwrhtml/rr6101a1.htm) used 20% as a threshold for discussing mechanism criteria. It did not prescribe a Wilson interval decision rule for Norwegian hospital activations. As a precision check, two of the four intervals include 20%. With zero observed events the Wilson upper limit first drops below 20% at 16 observations for z = 1.96. Equal observed zeros therefore carry very different information.

Priority coding conditions the sample on earlier criteria. To estimate the consequences of deleting a rule, preserve every qualifying criterion, timing and overrides, actual team level, subsequent escalation and outcomes. No change in national guidance or realised clinical harm is established by these links.

[How hospital participation changes the national trend](ntr.md) follows the Norwegian register across three annual reports.
