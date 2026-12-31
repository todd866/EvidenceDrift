# How many people change category when a trial changes its measure?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FREMISSION.md). Please use public evidence only.

At week 12 in PANDA, the published counts imply **at least 113 of 529 attendees** met the PHQ-9 remission threshold while failing the BDI-II threshold, provided that the trial flow diagram covers everyone assessed at that visit. Changing the PHQ-9 cutoff alone reduced the number labelled in remission from 360 to 209. Yet the estimated advantage of sertraline over placebo moved by less than two percentage points.

An AI trained to recover a treatment contrast and one trained to label an individual as recovered face different problems. The group comparison can be fairly stable while the label changes for many people.

## Two instruments

[PANDA](https://pmc.ncbi.nlm.nih.gov/articles/PMC7029306/) randomised 655 primary care patients where clinicians were uncertain about antidepressant benefit. Two sertraline participants without adequate baseline data were excluded. Participants had a range of initial symptoms. A follow-up score below a threshold does not require someone to have started above it. The main analysis used continuous six-week PHQ-9 scores. The binary outcomes in [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7029306/#tbl4) are secondary.

The article defines remission as a score below 10 on each instrument considered separately. Each row below combines the two trial arms after calculating overlap limits within each arm. We use no assumption about whether the two questionnaires were completed by the same people.

| Week | PHQ-9 positive | BDI-II positive | Minimum opposite answers using all 653 | Attendees | Range of opposite observed answers using attendance |
|---|---:|---:|---:|---:|---:|
| 2 | 281/569 | 116/559 | 71 | 571 | 153–397 |
| 6 | 333/550 | 185/551 | 46 | 552 | 147–518 |
| 12 | 360/525 | 233/515 | 0 | 529 | 113–447 |

The [planned calculation](REMISSION_PLAN.md) uses the entire analysis group as a ceiling for the union of respondents. Allowing even the two baseline exclusions changes the first two lower limits to 69 and 44. The tighter analysis was added after inspecting the [flow diagram](https://pmc-oa-opendata.s3.amazonaws.com/PMC7029306.1/gr1.jpg). Its attendance ceilings match the self-rating denominators. At six weeks the figure lists 267 and 285 PHQ-9 completions, while Table 4 gives 266 and 284. We used Table 4 response counts and the larger attendance ceilings. At week 12 the counts agree between sources. If any questionnaire came from someone outside those attendances, use the wider planned bounds. Never sum counts across visits as distinct people.

**The week-12 calculation.** Among 264 sertraline attendees, 190 met the PHQ-9 cutoff. At most 131 of them met the BDI-II cutoff and at most eight lacked a BDI-II result. This leaves at least 51 with an observed BDI-II score outside remission. In placebo the same subtraction gives 170 − 102 − 6 = 62. Together that is 113. The upper bound of 447 includes disagreement in either direction. The limits are feasible extremes given these margins. They are not confidence limits, estimates of actual discordance, or errors against a gold standard.

## One instrument, two thresholds

[Supplementary Table S17](https://pmc-oa-opendata.s3.amazonaws.com/PMC7029306.1/mmc1.pdf#page=25) reports an alternative PHQ-9 threshold of 0–4. At week 12 the denominators match those of the main table in each arm. Assuming the same score records, 73 sertraline and 78 placebo participants change label, **151/525 or 28.8%**. Table S8 says ≤10 where the main article says <10. We use printed totals and cannot determine from them how scores of exactly 10 were coded. At week six S17 has two more responses, so its count difference of 161 is not a verified count of switches.

| Week-12 criterion | Sertraline | Placebo | Crude difference in points (95% interval) |
|---|---:|---:|---:|
| Main PHQ-9 rule | 190/262 | 170/263 | +7.9 (−0.1 to 15.7) |
| PHQ-9 0–4 | 117/262 | 92/263 | +9.7 (1.3 to 17.9) |
| BDI-II rule | 131/256 | 102/259 | +11.8 (3.2 to 20.1) |
| Feeling better since last visit | 156/264 | 112/265 | +16.8 (8.3 to 25.0) |

These are unadjusted differences among respondents with Newcombe intervals. The paper's adjusted odds ratios are 1.75 (0.94–3.27), 2.16 (1.13–4.13, S17), 2.69 (1.46–4.97) and 2.42 (1.56–3.75), respectively. One interval crossing the null and another excluding it is insufficient evidence that the effects differ. Under nested thresholds the change in the treatment contrast is the negative of the contrast for the middle score band. That band's difference was −1.8 points (−9.5 to 5.9). The observed shift was small and its uncertainty appreciable.

The self-rating compared mood with **the last visit**, not necessarily with baseline as originally assumed in our plan. Someone can feel better and remain symptomatic, or feel unchanged while doing well. Under the attendance assumption, at least 92 attendees met the main PHQ-9 rule while feeling the same or worse, and at least 55 felt better while scoring outside the stricter range. The three positive totals do not determine how many people met both questionnaire cutoffs and felt better. Anything from zero to 233 fits the week-12 margins under the main rule. The extremes need not be clinically likely.

If every unobserved binary outcome can go either way, the 12-week main PHQ-9 difference among the 653 ranges from −13.1 to +26.1 points. Feeling better ranges from −5.3 to +32.6. These are deliberately extreme missing-data checks on the raw counts. They do not reproduce the paper's longitudinal model or imply that either extreme occurred.

## Can we say who personally benefited?

In a separate [FDA analysis of acute antidepressant trials](https://doi.org/10.1136/bmj-2021-067606), a fitted mixture assigned 24.5% of the drug distribution and 9.6% of placebo to a component with large improvement. This covers several drug classes. The paper reports a 14.9-point excess, consistent with its reported number needed to treat of 6.7. The component distributions overlap. Component membership is modelled, not observed.

Even granting potential component memberships under both assignments, the following two populations per 1,000 preserve **all three** rounded component shares. Each cell shows population A / population B. Rows are placebo states and columns are drug states.

| Placebo to drug | Minimal | Non-specific | Large |
|---|---:|---:|---:|
| Minimal | 122 / 26 | 0 / 0 | 93 / 189 |
| Non-specific | 0 / 0 | 633 / 633 | 56 / 56 |
| Large | 0 / 96 | 0 / 0 | 96 / 0 |

In A, 149 enter the large component and nobody leaves. In B, 245 enter and 96 leave. The net gain is identical. Interpreting the net gain as the fraction who enter requires assuming nobody loses that status under treatment. Even then, entering a component does not measure an individual's causal change in symptom points. These examples cannot identify a particular patient's benefit or establish that most people benefit a little.

## Verification

Planned output · Attendance and threshold checks · [Extraction](remission.py) · [Sensitivity code](attendance.py) · [Exhaustive small tables](test_remission.py) · [Lean statements](Remission.lean) · Proof log

We extracted published counts from the [PANDA XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC7029306.1/PMC7029306.1.xml) and checked the figure and appendix visually. For each visit and arm, integer optimisation constructed feasible tables at each reported endpoint over 27 possible combinations of yes, no and missing. We checked the integer counts against every supplied margin. Closed-form bounds use the fact that each conflict consumes a yes and a no on different measures, while the union of positives and negatives cannot exceed the group size. Exhaustive enumeration checks these formulas through four participants. Lean checks the lower-bound arithmetic and the binary transition relation. The proofs do not validate the clinical definitions.
