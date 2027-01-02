# Accuracy rose without changing a single decision

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBENIGN.md). Please use public evidence only.

[miRBiT, Figure 6 and Table 1](https://doi.org/10.1093/bib/bbag189) asks what happens if the positive class includes benign disease. The authors explicitly describe changing that definition. We joined the [supplementary predictions](https://pmc-oa-opendata.s3.amazonaws.com/PMC13109054.1/bbag189_supplementary_materials.zip) by accession to see whether any individual decision changed.

**Zero of 25,082 test calls changed sides.** The 11,243 positive and 13,839 negative calls stayed on their original sides. The same holds for all 16,190 training calls. There are small numerical differences between the printed scores, with maximum absolute change below 0.0000000005 in the positive score. These files establish identical binary decisions under the two interpretations. They do not establish the internal fitting history.

## What did each improvement buy?

We selected three series where the public annotations allow us to reconstruct the group moved to the positive class. The numbers are correct calls across all test entries in each series, including other cancers.

| Series and group moved | Positive calls in group | Cancer alone | Broader target |
|---|---:|---:|---:|
| [Prostate, negative biopsy](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE112264) |241 / 241|1,349 / 1,591 (84.8%)|1,590 / 1,591 (99.9%)|
| [Gastric, Non-cancer A](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE164174) |487 / 487|2,446 / 2,934 (83.4%)|2,933 / 2,934 (99.97%)|
| [Breast, benign breast disease](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE73002) |54 / 54|3,869 / 4,016 (96.3%)|3,923 / 4,016 (97.7%)|

For gastric we infer group A from its size, the 487 benign entries in ST1 and agreement with Table 1. The source label alone does not diagnose a specific benign condition. For breast the broad accuracy is 0.97684, while Table 1 prints 0.976. The exact counts take priority in this replay.

The 782 additional correct entries correspond to 549 distinct filename suffixes after dropping accession and file-format text. Of these, 230 suffixes appear in both the prostate and gastric groups and three in both the gastric and breast groups. They cannot be counted as 782 independently established patient benefits. See the [separate training overlap audit](MIRBIT.md).

## The clinical distinction

In the prostate series, all 809 prostate cancer records and all 241 biopsy-negative records received the same positive call. If the question is whether the binary decision separates these two groups, its sensitivity is 100% and specificity is 0% against those biopsy results. A negative biopsy is an imperfect reference. The near-perfect broad accuracy asks a different question and cannot settle which biopsy-negative people need more investigation.

The authors suggest a possible high-risk screening role. That requires follow-up showing who progresses, which additional investigations help, and what burden falls on people who do not benefit. The relabelling calculation contains none of those outcomes. If referral follows the positive call, the list of referrals is unchanged.

## Checks

For fixed predictions, broadening the target adds one correct answer for each positive call in the moved group and loses one for each negative call there. [Lean 4.36](BroadLabel.lean) verifies the identity, the three count examples and a bound when predictions can change. It makes no assertion about the proper clinical target.

[Python replay](benign.py) takes the supplementary ZIP followed by the compressed GSE112264, GSE164174 and GSE73002 series matrices. It verifies hashes, compares ST2 with ST5 and ST3 with ST6, checks score ordering, and joins source annotations. Outputs are aggregate counts.
