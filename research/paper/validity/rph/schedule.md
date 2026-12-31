# The trial that never varied consultation frequency

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fschedule.md). Please use public evidence only.

A [PLOS Medicine systematic review](https://doi.org/10.1371/journal.pmed.1003959) attributes four estimates to annual versus six-monthly clinical consultations. One South African trial supplies every participant in that comparison. Both trial arms scheduled **annual** clinical assessments. Removing the ineligible comparison leaves zero direct trials for that question in these figures. It leaves the separate dispensing comparison intact.

## Locate the broken link

| Record | Standard arm | Intervention arm |
|---|---|---|
| [Protocol, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6664572/) | Annual assessment, five pickups per year | Annual assessment, two pickups per year |
| [Trial, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7749539/) | Annual consultation, four two-month refills and one four-month refill | Annual consultation, two six-month refills |
| [Review, Table 3, first two rows](https://doi.org/10.1371/journal.pmed.1003959.t003) | Approximately six-monthly assessment, five pickups per year | Annual assessment, two pickups per year |

The review distinguishes clinical assessment appointments from dispensing visits in its methods and column headings. Its explicit grouping of two-month refills with three-month refills accounts for the dispensing comparator. It cannot turn annual clinical reviews into six-monthly ones. Routine bloods were annual in both arms. The intervention changed blood collection timing, collection by a proxy and packing arrangements too. Even annual versus annual is a statement about planned clinical reviews. Actual unscheduled contacts could differ.

## What falls away

The first figure column below contains one trial with all the weight. The second uses the same trial in a different, multi-study analysis. Counts below are intervention then standard care. The ratios and intervals are the review's reported estimates.

| Outcome at 24 months | Clinical schedule figure | Refill figure | Counts | RR (95% CI) |
|---|---|---|---|---|
| Retention | [3](https://doi.org/10.1371/journal.pmed.1003959.g003) | [8](https://doi.org/10.1371/journal.pmed.1003959.g008) | 905/977 vs 1098/1173 | 0.99 (0.96–1.01) |
| Suppression among assigned | [5A](https://doi.org/10.1371/journal.pmed.1003959.g005) | [9A](https://doi.org/10.1371/journal.pmed.1003959.g009) | 853/977 vs 969/1173 | 1.06 (1.02–1.10) |
| Suppression among tested | [5B](https://doi.org/10.1371/journal.pmed.1003959.g005) | [9B](https://doi.org/10.1371/journal.pmed.1003959.g009) | 853/887 vs 969/999 | 0.99 (0.97–1.01) |
| Mortality | [7](https://doi.org/10.1371/journal.pmed.1003959.g007) | [10](https://doi.org/10.1371/journal.pmed.1003959.g010) | 2/977 vs 3/1173 | 0.80 (0.13–4.78) |

The review preserved the arm counts despite the [abstract's reversed fractions](adjacent.md). The statistically positive result in Figure 5A remains a comparison of documented suppression under two delivery packages. Assigning it to longer consultation intervals introduces a comparison the experiment did not make. The review itself cautions against firm conclusions given sparse data. The corrected entry should be “no eligible direct comparison” for each of these panels. A null estimate would also be wrong.

One trial can support multiple questions. We found no duplication within a pooled estimate here. There is no basis for deleting the trial wholesale. A [later South African cohort](https://doi.org/10.1002/jia2.26164) did study extended prescriptions and clinical intervals. Its observational design and later date matter. It cannot repair the earlier trial classification.

## Where the claim stops

The review says it contributed evidence to WHO's 2021 update and subsequently added studies through November 2021. Publication was in March 2022. [WHO section 7.5.3](https://www.ncbi.nlm.nih.gov/books/NBK572734/?report=printable) recommends offering three- to six-month clinical visits and refills for people established on ART, preferring six months where feasible. Its evidence discussion reports three versus six months for visits, with retention RR 0.99 (0.94–1.03) and suppression RR 1.02 (0.86–1.21). It also considers patient time, travel costs and service capacity. The 12-versus-6 estimate does not answer that comparison. We have not established that the panel saw this classification, relied on it or would change its recommendation.

## Verification boundary

[Replay](schedule.py) checks the two schedules, review coding, sole-study wording and outcome counts against three live XML records. Figure counts were read from the published plots and checked against the results tables. Crude ratios reproduce the rounded point estimates. We did not reconstruct cluster-adjusted intervals. [Lean](Schedule.lean) constructs two bounded response surfaces with identical annual-arm observations and opposite changes under six-month assessment at a fixed package. The missing cells are free absent extra restrictions. This proves nonidentification under that model. The trial-to-review mapping remains a source judgment.

[Comparator audit](contrast.md) covers the other three trials in the refill retention synthesis.
