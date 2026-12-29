# What did “similar” buy?

[NICE TA1075](https://www.nice.org.uk/guidance/ta1075/chapter/1-Recommendations) makes dapagliflozin an option for a wider group of adults with chronic kidney disease. If the patient and clinician agree that several options are suitable, including empagliflozin, cost can decide which one is used. **How precisely had the difference between those two treatments been measured?**

The [earlier appraisal, TA942](https://www.nice.org.uk/guidance/ta942/evidence/committee-papers-pdf-13252406077#page=374) records that the indirect comparison supported an assumption of equivalent effects in the economic assessment. The [later assessment group](https://www.nice.org.uk/guidance/ta1075/evidence/committee-papers-pdf-15368678173#page=539) reviewed additional evidence, including observational analyses. It still found the evidence inadequate to establish equivalent effectiveness and safety across the full population. It considered equivalence clinically plausible and found no evidence that dapagliflozin was less effective.

The final guidance acknowledges the lack of a head-to-head trial, cites the earlier indirect comparison and invokes the drugs' shared mechanism. That is a decision under uncertainty. A system extracting “equivalent for every eligible patient” would have silently strengthened it.

## Count the conclusions that survive a change of question

We took every populated cell in the dapagliflozin column of the overall network meta-analysis in [Table 19, PDF pages 375–376](https://www.nice.org.uk/guidance/ta942/evidence/committee-papers-pdf-13252406077#page=375). The ratios compare empagliflozin with dapagliflozin. All **13 of 13** printed 95% credible intervals contain one. Five other cells were blank.

For an illustrative tolerance factor k, a ratio fits if it lies between 1/k and k. The smallest factor covering an interval [L,U] is max(1/L,U). Using reciprocal limits makes the result invariant to switching the drug labels.

| Factor k | Point inside | Whole interval inside | Allow for rounding of both limits |
|---:|---:|---:|---:|
| 1.10 | 7 | 0 | 0 |
| 1.20 | 10 | 0 | 0–2 |
| 1.25 | 11 | 2 | 2 |
| 1.30 | 12 | 5 | 5 |
| 1.50 | 13 | 10 | 10 |
| 2.00 | 13 | 10 | 10 |
| 2.32 | 13 | 13 | 12–13 |

At k = 1.25 the interval must fit inside 0.80–1.25. The two that fit concern patients with a heart failure admission and patients with a heart failure admission or cardiovascular death. Change the first outcome from **people admitted** to **admissions per person-time** and 1.00 (0.83–1.20) becomes 1.46 (0.93–2.32). Repeated admissions can matter to a hospital even when relatively few additional people are admitted.

A one-sided question gives a different count. For these adverse outcomes, seven lower bounds reach at least 0.80, limiting the disadvantage compatible with the printed interval for dapagliflozin. Four upper bounds are at most 1.25, limiting it for empagliflozin. Two satisfy both. This describes interval geometry. Formal noninferiority would need a justified endpoint-specific margin and design.

These are deliberately varied tolerances, not NICE criteria. The rows share evidence, endpoint definitions and participants. The ranges allow ±0.005 per printed limit. No joint posterior, number of independent replications or probability of equivalence follows from these marginal intervals. A cost decision can still be reasonable with wide intervals.

## Who was actually in the subgroup?

[TA1075 pages 283–284](https://www.nice.org.uk/guidance/ta1075/evidence/committee-papers-pdf-15368678173#page=283) distinguish the population the appraisal asked about from the evidence available. Two questions concern eGFR around 20–25, separated by diabetes and albuminuria criteria. The corresponding empagliflozin estimate pools people below 30. The table explicitly flags the missing breakdown. It also compares empagliflozin with placebo. Neither the exact subgroup nor the active comparator can be recovered from that row alone.

The [trial figure](https://pmc-oa-opendata.s3.amazonaws.com/PMC7614055.1/EMS156034-f002.jpg) does give separate event counts for diabetes and for eGFR below 30. Even those two breakdowns together permit opposite answers about people with both characteristics. [Reconstruct the intersections](intersection.md).

## A second problem in the same evidence trail

The [company clarification, Table 12](https://www.nice.org.uk/guidance/ta1075/evidence/committee-papers-pdf-15368678173#page=197) and [external assessment, Table 14](https://www.nice.org.uk/guidance/ta1075/evidence/committee-papers-pdf-15368678173#page=284) print the same two errors. Table 14 identifies Table 12 as its source.

| EMPA-KIDNEY comparison against placebo | Original trial | Both later tables |
|---|---|---|
| Primary outcome, middle urine albumin-to-creatinine group | 0.91 (0.65–1.26) | 0.91 (0.65–0.78) |
| All-cause hospitalisation, first and recurrent | 0.86 (0.78–0.95) | 0.68 (0.78–0.95) |

The [original forest plot](https://pmc-oa-opendata.s3.amazonaws.com/PMC7614055.1/EMS156034-f002.jpg) gives 67/927 versus 78/937 in the 30 to <300 mg/g group. The appraisal labels the corresponding band 3.4–34 mg/mmol. The printed upper limit now excludes one **and the point estimate itself**. The next higher albuminuria row in the trial ends at 0.78. That coincidence cannot establish how the error arose.

[Table 2 of the trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC7614055/) reports 1,611 admissions among 960 people versus 1,895 among 1,035. [TA942 page 199](https://www.nice.org.uk/guidance/ta942/evidence/committee-papers-pdf-13252406077#page=199) still gives 0.86. The later tables imply a 32% reduction where the original estimate implies 14%. This secondary comparison cannot establish which of the two active drugs works better. We found no evidence that correcting either cell would change the decision.

Two AI systems checked these comparisons independently. One inspected the rendered tables and trial figure, the other received extracted text and figure OCR. No human validation. The policy and transcription checks concern different evidence in the same appraisals. This targeted investigation gives no frequency estimate across NICE.

[Source checks and sensitivity analysis](appraisal.py) · [`spread`](../lean/Appraisal.lean#L24) · [`sharp`](../lean/Appraisal.lean#L31) · [`crossing`](../lean/Appraisal.lean#L39) · [What a search engine retrieves](kidney_retrieval.md)
