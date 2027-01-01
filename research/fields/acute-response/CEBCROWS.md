# Which children were actually studied?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCEBCROWS.md). Please use public evidence only.

Two adjacent [KiVa summaries](https://www.cebc4cw.org/program/kiva-antibullying-program/) give an identical sample description of 339 participants in grades 4–9, mean age 12.83, half female. Neither cited paper describes a study that small.

| Report | Students in the source | What the sample field loses |
|---|---|---|
| [Williford et al., cyberbullying](https://doi.org/10.1080/15374416.2013.787623) | 9,914 intervention and 8,498 control, total 18,412 | The paper compares groups of students in a cluster trial. |
| [Kärnä et al., programme effectiveness](https://doi.org/10.1037/a0030417) | 6,927 in grades 1–3 and 16,503 in grades 7–9, total 23,430 | The listed grades omit the entire younger cohort and add grades 4–6. The summary itself discusses results in grades 1–3. |

These are paper-specific totals. Do not add them across papers or treat students as independent randomization units. The repeated description is observable. How it entered the database is unknown.

## The same field can obscure selection

The [PreVenture entry](https://www.cebc4cw.org/program/preventure/) gives identical sample descriptions for the [four-arm alcohol trial](https://doi.org/10.1017/S0033291717000198) and a [mental-health analysis](https://doi.org/10.1177/0004867419877948). The first recruited 2,190 students. The second focused on 947 selected by personality risk, about 43% of the starting cohort. That difference reflects eligibility for the analysis. It is not an attrition estimate.

Among those high-risk students the three-year factorial main effect on anxiety symptoms was d = −0.27 (95% CI −0.53 to −0.01). For depressive symptoms it was −0.24 (−0.49 to 0.01). These comparisons combine delivery alone and with Climate Schools. The paper also reports interactions. Assigning these main effects to all 2,190 students would change the population to which the claim applies. The citation title flags high risk, so a careful reader can recover a distinction the participant field omits.

This is separate from the [seven-year citation mismatch](CEBCTIME.md). A database needs a recruitment count, analysis eligibility, outcome-specific observations and level of randomization. One participant count cannot safely stand in for all four.

## How often did descriptions repeat?

The [screen](cebcrows.py) covers the same nine top-rated programmes and 77 study summaries as the [duration audit](CEBCTIME.md). After collapsing repeated HTML, six within-programme pairs shared the entire sample block after whitespace and markup normalization. No larger groups matched. The six pairs were Coping Power, Early Risers twice, KiVa, PAX and PreVenture.

Repetition alone is a poor error detector. For instance, the [Early Risers effectiveness study](https://doi.org/10.1023/A:1026072316380) and [maintenance report](https://doi.org/10.1177/10634266040120040101) both describe 327 children. That agreement supports the count, without verifying every demographic detail.

A second screen matched 76 listed DOIs to metadata, 62 through Europe PMC and 14 more through Crossref. Of 68 with abstracts, one lacked a numeric participant field. In 41 of 67 comparisons the first listed integer appeared in the abstract and in 26 it did not. Eight DOI records lacked an abstract in this retrieval and one summary lacked a DOI.

This is a triage count. An integer can denote schools, families or a single arm. It can appear by coincidence or be written in words. The Kärnä abstract was missing from the automated retrieval and the repeated-block check brought it to manual review. The examples above were selected for source inspection. Neither 26 nor six estimates an error rate. The live sources may change.
