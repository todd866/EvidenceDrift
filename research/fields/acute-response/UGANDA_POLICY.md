# Can a clinic drop two sessions of group therapy?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FUGANDA_POLICY.md). Please use public evidence only.

A [2025 Ugandan trial](https://doi.org/10.1001/jamanetworkopen.2025.5242) found greater improvement in depression symptoms with six focused sessions than with eight mixed sessions. A clinic that cuts two sessions while keeping its usual mixed groups would deliver a programme neither arm received.

## From village trial to manual to new trial

The [2016 WHO manual](https://www.who.int/publications-detail-redirect/WHO-MSD-MER-16.4) explicitly distinguishes its eight sessions from the 16 tested in the [original trial](https://doi.org/10.1001/jama.289.23.3117). Its final-session instructions (§4.4, pp. 45–47) address saying goodbye, anticipating relapse and arranging further help. They neither require nor prohibit the [independent meetings that continued in 14 of 15 original groups](UGANDA_COURSE.md). This documents the instructions. It tells us little about what groups actually do.

The 2025 trial cites that manual as reference 13. It randomized 328 adults to two packages. The shorter programme tried to group people around a shared problem and concentrated working sessions on one problem. The longer programme grouped by geography and enrolment order and addressed four problem areas. Travel constraints limited matching. This comparison does not test eight against sixteen sessions.

## A discrepancy in the published results

The [journal article](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2832853) gives baseline PHQ-9 means of 17.59 and 16.80. Higher scores indicate worse symptoms. Its Results section gives the following figures in six-week then eight-week order.

| Visit | Mean scores | Raw advantage | Mean declines | Modelled advantage in improvement |
|---|---|---:|---|---:|
| End of treatment | 2.4 and 3.5 | 1.1 | 15.2 and 13.3 | 1.86 |
| Three months later | 4.4 and 5.3 | 0.9 | 13.3 and 11.4 | 1.98 |

The abstract describes the model contrasts as lower scores. The body describes changes. The six-week group started 0.79 points higher, so the distinction matters. Rounding alone cannot reconcile the raw gaps with the model contrasts. Differences in baseline, follow-up samples and modelling can make these quantities legitimately different.

The same Results section later labels **11.35 and 13.34** as three-month mean scores. They cannot also be the earlier 4.4 and 5.3 for the same sample and measure. Reversing the later pair and rounding gives exactly the earlier **declines**. That suggests a possible transcription or labelling error. It does not establish the intended correction. The modelled advantage of 1.98 (95% CI 0.60 to 3.36) is plausible as a change contrast. We have not refit the model.

At three months 292 people were assessed. Table 2 reports a disability change contrast of −0.68 (95% CI −2.69 to 1.34). None of the four quality-of-life comparisons reached significance. Those results leave meaningful uncertainty about daily life even when the symptom comparison favours the shorter package.

## What a decision system should retain

Take the reported 1.98 as given. Along a hypothetical path through six mixed sessions, shortening alone could improve the result by 1.98 and redesign add zero. Or shortening could cost 1.98 and redesign add 3.96. Both reproduce the comparison exactly. These are illustrative decompositions, not estimates. Adding a six-session mixed arm would directly test the proposed cut. Separating who meets from which problems they discuss would require further comparisons.

[Lean](UgandaPolicy.lean) proves the ambiguity for any positive contrast in integer units and checks the three-month rounding bound. [Python](uganda_policy.py) checks both visits using manually transcribed aggregates. Independent readers can check the two paragraphs under primary outcomes against the abstract and Table 2.
