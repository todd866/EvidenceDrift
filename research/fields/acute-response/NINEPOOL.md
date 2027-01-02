# How independent were two near-perfect external cancer validations?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNINEPOOL.md). Please use public evidence only.

Two 2024 papers by the same four authors report external AUCs of [0.999 for CR-miRNA](https://pmc.ncbi.nlm.nih.gov/articles/PMC11224052/) and [0.998 for RMvar](https://pmc.ncbi.nlm.nih.gov/articles/PMC11031599/) on GSE211692. Both describe duplicate removal. Both name the same nine development series. Counting these papers as independent replications would count the external archive twice.

**Under the reconstruction below, at least 8,849 of 11,024 CR-miRNA training rows link molecularly to the external archive, however the split was drawn.** Repetition within training means those rows need only represent 2,792 distinct external profiles. The full development pool must cover at least 11,067 of the 16,190 external profiles (68.4%).

## The accession problem

Both Methods sections name [GSE113468](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE113468), a mouse thymus study on GPL19057. Even including its eight samples, the nine listed series on the specified branches total just 21,801, short of the reported development count by 232. We tested a transposition to [GSE113486](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE113486), a 972-sample serum bladder cancer series on the stated platform. That repair is plausible and unconfirmed. A different source pool requires a fresh calculation.

## Give every exclusion the benefit of the doubt

[CR-miRNA Supplementary Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11224052.1/12672_2024_1139_MOESM2_ESM.xlsx) gives 11,024 training, 11,009 test and 16,190 validation samples. Assume the first two are disjoint selections of source rows from the repaired nine series, without replacement, and the last is the entire GSE211692 series. We allow every occurrence across series, even repeated accessions, to occupy a separate slot.

* The nine matrices contain 22,765 entries, 22,436 distinct accessions and 12,969 distinct array-code and cell-position keys. These are three different denominators.
* We aligned each key to its unique external counterpart and compared 2,550 miRNA measurements. The [earlier tolerance](PANLINK.md) allows at most 25 differences above 0.000501. Missing measurements count against a match. Shifting the aligned external profiles by one row within each series yielded zero matches. We count all 1,370 GSE124158 rows as unmatched because only 2,526 markers aligned.
* Across the other eight series, 20,590 entries match 11,799 external keys. Omitting 732 entries can eliminate at most 732 keys. Even filling training with all 2,175 unmatched entries leaves 8,849 matched slots.
* To minimise distinct external keys in training, fill those slots with the most repeated keys first. For multiplicities one through seven the numbers of keys are 6,274, 3,230, 1,520, 602, 152, 19 and 2. The first 2,791 most repeated keys cannot supply enough rows.

| Allowed discrepancies | Matching rows | Distinct matched keys | Minimum distinct keys in training | Minimum in training and test combined |
|---:|---:|---:|---:|---:|
|0|12,198|7,327|91|6,595|
|1|16,961|10,056|1,509|9,324|
|5|20,152|11,592|2,613|10,860|
|25|20,590|11,799|2,792|11,067|

## What transfers to RMvar?

[Supplementary Table 8](https://pmc-oa-opendata.s3.amazonaws.com/PMC11031599.1/41598_2024_59480_MOESM6_ESM.xlsx) gives 16 prevalences consistent with integer counts over 22,033. They sum to 8,187 implied cancers, exactly the CR-miRNA training and test cancer counts combined (4,096 + 4,091). The [additional platform archive](https://pmc-oa-opendata.s3.amazonaws.com/PMC11031599.1/41598_2024_59480_MOESM4_ESM.zip) contains 4,824 clinical rows. Subtracting these and 22,033 from the reported 43,047 leaves exactly 16,190.

This supports the same pool sizes. It does not uniquely identify membership. The combined bound transfers **if** the same selection assumptions hold. We do not transplant the CR-miRNA training split or extend the claim to the other platform.

## What would settle it?

Release a mapping of source accessions to retained rows and folds, then refit with linked arrays grouped before feature selection. The arithmetic establishes conditional overlap. It cannot identify individual donors, estimate the AUC penalty, establish intent or exclude a different undocumented source list.

[Python replay](ninepool.py) takes the [eight matrices in order](EIGHT.md), GSE211692 matrix, its [processed matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE211nnn/GSE211692/suppl/GSE211692_processed_data_matrix.txt.gz), [GPL21263 annotation](FOURCODES.md), [ninth matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE124nnn/GSE124158/matrix/GSE124158-GPL21263_series_matrix.txt.gz), CR-miRNA workbook, RMvar workbook and RMvar ZIP. All inputs are hash checked. [Lean 4.37.1](SerumCapacity.lean) checks the two arithmetic implications at 25 discrepancies given the counts and capacity inequalities. It does not verify the archive matching or the accession repair.
