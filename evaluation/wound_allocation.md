# How 20 rats became 25 in a systematic review

A [wound-healing study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7020560/#Sec3) reports 40 rats split into two experiments of 20. Its [next section](https://pmc.ncbi.nlm.nih.gov/articles/PMC7020560/#Sec4) lists the groups.

| Experiment | Rats available | Rats per group | Assignments |
|---|---:|---|---:|
| Cells | 20 | 5 + 5 + 5 + 5 | 20 |
| Exosomes | 20 | 5 + 5 + 5 + 5 + 5 | 25 |

**The second allocation is impossible as written.** The study describes randomly dividing 20 animals among five groups of five. Its ethics statement also gives 40 animals overall. Figure 6 reports n = 5. None of that tells us which count to fix.

[Table 2 of the systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9516230/#T2) takes the second experiment forward as 25 rats, five per group, in row 66. The arithmetic now works. The contradictory denominator has disappeared.

If 20 rats filled all 25 slots, at least five assignments would have to reuse animals. That counts extra assignments, not necessarily five distinct animals. The paper describes a wound on each side of a rat. Two wounds still belong to one rat. Other possibilities include an incorrect set size or a group listed in error. We cannot recover the actual allocation or recalculate the uncertainty from these statements.

## What a machine can prove

Lean checks the lower bound in [`minimumRepeated`](../lean/AllocationProjection.lean#L22) and rules out a partition in [`noPartition`](../lean/AllocationProjection.lean#L27). The third result, [`noArmOnlyClassifier`](../lean/AllocationProjection.lean#L34), shows what gets lost in a summary. Give a classifier the five group sizes alone. The input is identical whether 25 animals were available or only 20. A valid partition in the first case is impossible in the second. No classifier using just those inputs can always tell the two cases apart.

An extractor can get every cell in the review right and still miss the error. Keep the original allocation, the unit of randomisation and the number of independently observed subjects alongside the arm sizes.

## Another row changes the volume a thousandfold

In row 101 the review reports 200 µg in **100 mL**. The [original mouse study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7520275/#jcmm15387-sec-0008) reports 200 µg in **100 µL**. The review itself gives 100 µL for the control in the same row. The printed mass stays constant while the implied concentration falls from 2 mg/mL to 0.002 mg/mL.

That is a transcription error in the review. It gives no evidence that the animals received the wrong volume. Neither discrepancy supplies a replacement effect estimate for the pooled analysis.

## How we found it

[Duped](https://rtrd.dev/duped/plain.html) lists a pair of images in Figure 7 of the rat paper, record `2020.PMC7020560.fig7`. The allocation problem is in the methods. It can be verified without making any judgement about the images. We checked the other rows while tracing the study into the review.

The [citation search](duped_forward.py) used the [same frozen snapshot](duped.md) and PubMed links retrieved on 29 December 2026 UTC.

| Step | Count |
|---|---:|
| Unique articles in the main section with a PubMed ID | 3,651 |
| PubMed citation links to those articles | 61,670 |
| Distinct citing records | 59,260 |
| Records citing at least two distinct articles in the set | 2,210 |
| Records matching publication type or title for a review, meta-analysis or guideline | 60 |
| Matches with at least two source IDs also in the PubMed reference list | 59 |
| Full texts matched among all 60 candidates | 50 |
| Full texts with at least one linked article cited in a table row | 25 |
| Full texts with at least two distinct linked articles cited in table rows | 14 |

Of the 60 candidates, 48 matched publication type and 12 matched only by title. Nine lacked a PMC ID and one full text could not be retrieved. One source article, PMC10672667, lacked a PMID in the snapshot. The parser checks reference IDs and expands unambiguous numbered ranges. Citations written as plain text can escape it.

A table citation does not show that a review pooled a result from a disputed panel. This screen favours heavily cited research and reviews with long bibliographies. It cannot estimate the prevalence of errors. The two checks above concern specific reporting errors. Codex checked the articles and Gemini independently checked source excerpts without seeing the first verdict. Neither check was a human review.
