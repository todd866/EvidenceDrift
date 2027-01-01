# Two Cochrane reviews agree on 250 patients and disagree on who got which drug

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTHASE250.md). Please use public evidence only.

In the [mirtazapine review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4158430/), Thase 2000 has 124 people on mirtazapine and 126 on sertraline. The [sertraline review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4163971/) assigns **126 to mirtazapine and 124 to sertraline**. See the Interventions row under Thase 2000 in each. Both agree on the other trial, Behnke 2003, with 176 and 170. An audit checking only the pooled total of 596 would pass.

## Can the reversal explain the published estimates?

We held every event count from the mirtazapine review fixed and changed only the Thase denominators. The odds of response on mirtazapine versus sertraline equal the odds of nonresponse on sertraline versus mirtazapine. This makes the two published ratios directly comparable.

| Response odds ratio (95% CI) | Mirtazapine review, reproduced | With Thase sizes reversed | Sertraline review, printed |
|---|---|---|---|
| Acute endpoint | 0.97 (0.70–1.35) | **0.94 (0.68–1.32)** | **0.94 (0.68–1.32)** |
| Early | 1.45 (1.04–2.02) | 1.42 (1.02–1.98) | 1.40 (1.00–1.94) |

At endpoint the response counts were 117 and 114 in Behnke, 61 and 63 in Thase. Of every split of 250 leaving all four Thase cells positive, **only 126/124** reproduces all three printed numbers in the sertraline review under this pooling method. Neither endpoint estimate establishes superiority. The calculation cannot identify the actual inputs uniquely if the event counts can change too.

At the early assessment the counts were 83 and 62, then 47 and 40. No split reproduced all three numbers. The reviews label this time differently (two weeks versus a one-to-four-week window). Treating the whole discrepancy as one transcription mistake would go beyond the evidence.

## Can the conference record settle the allocation?

Two reports by Thase, Kremer and Rodrigues describe an eight-week switch after unsuccessful SSRI treatment with the same drugs, dose ranges and 250 randomised outpatients. These are likely reports of the same trial. They lack a shared identifier in the abstracts. The reviews also cite different meeting records.

| Report | Reported taking each drug, mirtazapine first | Week-eight response | Withdrawal due to adverse events |
|---|---|---|---|
| [2000, Poster 26, PDF p. 100](https://www.psychiatry.org/getattachment/275e69c3-022e-4fe8-a330-ee932d352f80/ips_syllabus_2000.pdf#page=100) | 115 / 125 | 50.4% / 52.8% | 20.7% / 12.8% |
| [2001, NR483, PDF p. 132](https://www.psychiatry.org/File%20Library/Psychiatrists/Directories/Library-and-Archive/posters/am_newresearch_2001.pdf#page=132) | 119 / 124 | 51.3% / 50.8% | 18.5% / 9.5% |

The 2001 figures come from indexed APA abstract text. The direct archive link was unreliable. Assuming ordinary rounding, 51.3% of 119 and 50.8% of 124 imply 61 and 63 responders, exactly the counts used above. These are different denominators from those used in the pooled analysis.

If the 2001 withdrawal rates are crude percentages of everyone randomised, and each treated group fits inside its assigned arm, only **23/124 and 12/126** fit. That favours the mirtazapine review's allocation under those assumptions. The same test gives **no solution** for the 2000 withdrawal rates. Safety populations could differ from both groups. The randomisation record or a trial report with participant flow would settle the question.

The [calculation](thase250.py) checks the two review tables against pinned XML, uses the [existing forest-plot transcription and pooling function](check.py) and enumerates integer allocations. Conference figures are manual inputs. Tests printed alongside those counts are unadjusted Pearson and two-sided Fisher checks. This follows the [nine-pair audit](MIRROROR.md). It does not resolve the separate withdrawal confidence interval discrepancy, establish intent or show that treatment advice changed.
