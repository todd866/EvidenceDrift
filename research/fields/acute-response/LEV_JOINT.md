# Can the excluded participants reverse the remission result?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLEV_JOINT.md). Please use public evidence only.

[Tables 1–3 of the five-trial levomilnacipran analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC4047314/) report combined remission of 21.7% on drug and 15.1% on placebo. This is an actual joint endpoint. It requires MADRS ≤10 and each of the three disability items ≤2. The total ≤6 condition follows automatically from those item limits. Scores use last observation carried forward.

The paper explicitly excludes 403 unemployed people without a baseline work/school score. Of 1,566 drug and 1,032 placebo participants in the modified intention-to-treat population, 1,308 and 887 respectively had all baseline items. The study measures disruption among people who could answer. It cannot estimate entry into employment from this comparison.

## Are these the denominators for both endpoints?

[Integer check](lev_joint.py) assumes ordinary raw proportions rounded to a tenth of a percent (ties admitted either way), a common denominator for response and remission within each table and subgroup, and additive counts across sex, age, baseline MADRS below versus at least 30, and baseline SDS below versus at least 21. The ≥35 MADRS row overlaps and is checked separately for the maximum solutions. Adjusted probabilities or different endpoint denominators would invalidate this reconstruction.

* Functional outcomes in Table 2 fit all 2,195 baseline participants. At maximum coverage 349 drug and 177 placebo participants meet functional remission.
* Combined outcomes in Table 3 cannot use all these same counts under the assumptions. For example 52.6% of 198 drug participants below MADRS 30 is impossible after rounding. 104/198 rounds to 52.5% and 105/198 to 53.0%. Both 102/194 and 57/194 match the printed response and remission percentages.
* At most 1,300 drug and 886 placebo participants fit Table 3, with 282 and 134 joint remissions. This leaves at least nine further classifications unresolved. This is an arithmetic possibility, not proof of exclusions. The study separately reports logistic regression for treatment comparisons.

## Stress test across the two reports

[The symptom analysis of the same five trials](https://pmc.ncbi.nlm.nih.gov/articles/PMC4411644/) gives 27.7% versus 21.5% remission. With the same MADRS threshold, visit convention and participants, that permits 433–434 drug and 222 placebo symptom remitters. Any expanded functional definition retaining the symptom requirement must respect those ceilings. Imagine a comparable assessment of functioning for those without a score, leaving observed labels fixed. These extra labels are hypothetical.

Under maximum coverage, setting both missing groups to zero leaves 282/1,566 versus 134/1,032. For a strict reversal with zero additional drug successes, at least 52 of 146 unclassified placebo participants must meet both criteria. [Lean](LevJoint.lean) checks this threshold and proves that an equal or better success rate among the 266 unclassified drug participants preserves the direction.

Across the two placebo and seven drug denominator candidates from the four partitions, the relaxed full-population envelope is −3.83 to +14.83 percentage points (rounded outwards). A strict reversal requires **at least 32.4 percentage points** greater joint success among unclassified placebo participants than unclassified drug participants. The lowest gap in the relaxed search is 51/154 minus 2/290. It ignores further constraints such as joint subgroup membership and is a necessary bound, not evidence that this configuration occurred. It is neither a confidence interval nor an estimate of subgroup effects. The result is robust to moderate differences in these missing rates under this model. Sampling error, outcome timing, trial weights, attrition and the validity of the scale remain separate questions.

A useful release would give per-trial response and remission numerators and denominators by arm, plus follow-up on participants initially outside paid work or education. See [employment across visits](JOB_TIME.md).

[What happens when the dose groups share controls?](LEV_PLACEBO.md)
