# Can 17 unclassified patients account for 23 people with cardiovascular events?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSCOREGAP.md). Please use public evidence only.

**No.** In [Alvi et al. (2022)](https://doi.org/10.3390/cancers14153651), the cardiac risk tables for people receiving head and neck cancer radiotherapy cannot all describe the same event histories under the stated common outcome. This follows from counts alone. No assumptions about how risk is distributed are needed.

## Count people separately from events

[Table 8, PDF page 10](https://pmc.ncbi.nlm.nih.gov/articles/PMC9367378/pdf/#page=10) reports 723 people without a statin prescription, 139 atherosclerotic cardiovascular disease events and 123 people with at least one event. Both Tables 4 and 8 distinguish events from affected people because some people had multiple events.

[Table 4, pages 5–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC9367378/pdf/#page=5) splits the untreated cohort by eligibility under three rules. We added the eligible and ineligible columns separately for each rule. The footnotes to Tables 1–3 give the numbers missing inputs for each calculation.

| Rule | Classified people | Events among them | Affected people among them | Unclassified people | Events left over | Affected people required |
|---|---:|---:|---:|---:|---:|---:|
| US Preventive Services Task Force | 697 | 129 | 103 | 26 | 10 | 20 |
| Pooled Cohort Equations | 706 | 128 | 100 | 17 | 11 | 23 |
| Framingham Risk Score | 689 | 123 | 98 | 34 | 16 | 25 |

In every row the last column exceeds the preceding one. Each additional affected person requires at least one additional event. For the Pooled Cohort Equations the 23 also exceed the 17 people available. Even if the total event count were wrong, this row allows at most 117 affected people. Holding 139 events fixed reduces that ceiling to **111**.

The [Lean proof](ScoreGap.lean) assumes that each classified group is a subset of the same untreated cohort with the same endpoint, counting rules and observation window. The Methods define a common composite outcome and distinguish first events from recurrent events. We found no table-specific change explaining these counts. If the observation windows or case definitions differ, the tables need a reconciliation before reuse. We cannot tell which figure to replace.

## A separate arithmetic check

[Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC9367378/#cancers-14-03651-f005) labels the overall observed and predicted rates as 27 and 19 per 1,000 person-years. Their ratio is 1.421. Even allowing nearest-integer rounding gives 1.359 to 1.486. The text describes these rates as a 68% excess and reports 1.68. That number cannot be their direct quotient. A differently modelled estimate would require its own definition. This does not establish whether the underlying risk calculators are well calibrated.

## What did the later review inherit?

[Pakeerathan et al., Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12882525/#Fig4) use 274/723 from Alvi for the proportion of nonusers with an indication to start statins. The numerator is the reported USPSTF eligible count. The denominator includes the 26 without a classification. The event contradiction above does **not** itself invalidate the eligibility count. The same review separately reuses the 139 events in [Figure 3](HEARTMIX.md).

| Study | Figure 4 | What the denominator represents |
|---|---:|---|
| [Okoye, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5330677/) | 38/115 | Entire cohort including statin users. The displayed categories identify 38 untreated with an indication and 33 appropriately untreated. The categories account for 104 of 115 people. |
| [Atkins, Table 1](https://scholarworks.indianapolis.iu.edu/bitstreams/3aebb45d-5d95-4819-9d42-4103f9cae2a4/download#page=4) | 231/344 | Moderate plus high Framingham categories (89 + 142) among scored nonusers. The paper defines high cardiac risk separately, including pre-existing disease. |
| [Alvi, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9367378/) | 274/723 | All nonusers. Among those classifiable by USPSTF the proportion is 274/697. |
| [Walls](https://pubmed.ncbi.nlm.nih.gov/37348608/) | 171/195 | Nonusers assessed for at least one guideline indication. |

The [checker](scoregap.py) reproduces **58.95% (95% CI 34.67–79.53%)** and the displayed between-study variance of 1.0051 with a logit DerSimonian–Laird analysis. Using 38/71 classified nonusers for Okoye, 242/443 high-risk nonusers inferred from Atkins' text, 274/697 for Alvi and unchanged Walls gives **60.97%**. Restricting the Atkins calculation to 142 high-risk patients among the 344 scored nonusers instead gives **57.68%**. These are alternative questions. Neither is a corrected universal prescribing rate. A guideline indication also does not establish an individual prescribing error.

The summary barely changes while the patients being counted change substantially. An evidence system needs the population eligible for assessment, the rule used, who could be scored, and whether the numerator counts people or events.

The executable check compares the Alvi journal PDF and archived XML, pins both figure images and prints the Okoye classifications. The Atkins and Walls inputs are manual. All inputs are published aggregates.
