# When do identical counts warrant an audit?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FEQUAL_ARMS.md). Please use public evidence only.

Across 522 [antidepressant study IDs](https://doi.org/10.17632/83rthbp8ys.2), four had an identical positive count in every one of three or more arms on a screened outcome. Two ties check out, one conflicts with the FDA table, and one leads to a verification warning. **The digits alone do a poor job of distinguishing these cases.**

## Four source checks

* **HMAT B, side-effect withdrawals, 10 each.** The [FDA table and our earlier comparison](HMAT_EXITS.md) give 10, 14, 8 and 8 in workbook order. The total remains 40.
* **CAGO178A2301, all withdrawals, 37 each.** The [sponsor report, p. 6](https://www.novctrd.com/ctrdweb/trialresult/trialresults/pdf?trialResultId=2625#page=6) confirms all three counts. Of 170, 168 and 173 randomised, 133, 131 and 136 completed. Even an uncommon split can be real. Under the benchmark below this exact tie has probability 0.94% conditional on 111 withdrawals.
* **MIR 003-021, adverse-event withdrawals, nine each.** [FDA clinical review, Table 12, PDF sheet 489](https://www.accessdata.fda.gov/drugsatfda_docs/nda/96/020415Orig1s000rev.pdf#page=489) breaks these down. In mirtazapine, amitriptyline and placebo order, investigators classified 4, 6 and 1 as drug-related and 5, 3 and 8 as unrelated. The sums match all three workbook cells. The classification itself involves judgement. This check covers those two categories only. For amitriptyline the displayed reasons sum to 15 while the reported completion percentage implies 18 withdrawals.
* **MIR 84062, responders, 13 of 15 each.** [FDA clinical review, appendix 5.1.1, printed p. 107](https://www.accessdata.fda.gov/drugsatfda_docs/nda/96/020415Orig1s000rev.pdf#page=377) confirms the three 15-person arms but states that the data could not be verified and were left out of its database. [IQWiG, PDF sheet 112](https://www.iqwig.de/download/a05-20c_abschlussbericht_1-1_bupropion_mirtazapin_und_reboxetin_bei_depressionen.pdf#page=112) records access to a report and appendix and excludes the study for unplanned early termination. These are different reasons. Neither establishes that the response counts are false.

## The provenance gap in 84062

The [2018 review appendix](https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf#page=43) lists study 307 with an FDA archive link. Sheets 95 and 126 give the design and risk assessment. The [Swiss assessment, sheet 235](https://www.swissmedicalboard.ch/fileadmin/public/news/2022/SMB_Assessment_Rep_Antidepressiva_2022.pdf#page=235) lists the same archive link. A [Cochrane review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11299154/) also lists the unpublished Organon study. A study listing does not establish which counts entered a particular pooled estimate. The original table supporting three 13s and any later resolution of the verification issue remain unconfirmed.

As a sensitivity check, removing 84062 from direct Mantel–Haenszel response odds ratios changes mirtazapine versus placebo from 1.745 to 1.755 (13 to 12 IDs), amitriptyline versus placebo from 2.566 to 2.577 (29 to 28) and mirtazapine versus amitriptyline from 0.800 to 0.798 (8 to 7). We combined doses within each ID and retained numeric workbook estimates. This is a small effect on these comparisons. We have not reconstructed a network model.

## How many ties would we expect?

We required integer randomised denominators and integer counts in every arm for each outcome. Zero-total studies stay in the denominator and cannot trigger a positive tie. Each cell below shows observed ties / eligible IDs, then the expected number and central 95% range under the benchmark.

| Outcome | Two arms | Three or more arms |
|---|---|---|
| Response | 18/351, 24.1 [16–33] | 1/117, 0.49 [0–2] |
| Remission | 26/334, 25.4 [17–34] | 0/111, 0.37 [0–2] |
| All withdrawals | 21/347, 30.1 [21–40] | 1/116, 0.49 [0–2] |
| Side-effect withdrawals | 25/317, 41.1 [31–52] | 2/109, 0.85 [0–3] |

Condition on arm sizes and the total event count T. For k arms a positive tie requires T divisible by k. Under uniform allocation to participants, multiply the numbers of ways of choosing T/k people in each arm and divide by the number of ways of choosing T people overall. Convolve the resulting Bernoulli probabilities across independent IDs. Outcomes overlap and should not be treated as independent replications. Actual treatment differences, imputation and recording practices can break exchangeability. Two-arm side-effect ties are less frequent than expected under this model. There is no general excess of ties here.

[Checker](equalarms.py) reads the extracted workbook as its first argument. Optional local public PDFs named zag.pdf, mir.pdf, app.pdf, swiss.pdf and mirf.pdf enable hash and passage checks. The FDA scan counts are manual transcriptions verified visually. The screen followed discovery of HMAT B and cannot estimate the accuracy of a prospective detector.
