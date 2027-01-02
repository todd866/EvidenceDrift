# What was inside the noncancer group?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSITESCORE.md). Please use public evidence only.

The same ovarian cancer equation flagged **23 of 79 women** in one hospital's noncancer group and **none of 144** in two others. Linking serum profiles across studies recovered a distinction absent from that first group's title. **Twelve of the 23 positives matched profiles labelled benign ovarian disease in the ovarian study.**

## Follow the samples

We applied [Yokoi et al. model 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6192980/) and [Yamamoto et al.'s eight-marker index](https://pmc.ncbi.nlm.nih.gov/articles/PMC6996324/) to the deposited GSE113740 matrix. Count scores ≥0 for female records. Use the literal HCC title only, separate from the 40 records titled Hepatocellular Carcinoma.

| Title group | Women | Ovarian positive | Liver positive |
|---|---:|---:|---:|
| Ovarian Cancer |25|24|9|
| HCC |70|60|69|
| Non-cancer 1 (NCC hospital) |79|23|9|
| Non-cancer 2 (NCGG) |80|0|0|
| Non-cancer 3 (Yokohama) |64|0|0|

The ovarian score ranked group 1 above groups 2 and 3 with AUC .924 and .960 even though neither comparison included a cancer case. Restricting to pairs with the same recorded age gave .931 and .953 (159 and 129 pairs, with repeated use of records). Against the 25 ovarian-labelled samples the respective AUCs for groups 1, 2 and 3 were .869, .9995 and 1.000. All 25 [match profiles in the ovarian series](SERUMLINKS.md), including borderline tumours. These are descriptive comparisons.

Applying the same 2,565-probe matching rule to the 79 women in group 1 yields the following breakdown.

| Label in GSE106817 | Positive | Total |
|---|---:|---:|
| Benign Ovarian Disease |12|13|
| non-Cancer |7|53|
| No profile match |4|13|

After excluding every match the other groups had 0/34 and 0/2 positives. This leaves little independent information. A profile link cannot establish donor identity. The unmatched diagnoses are unknown. The hospital recruited referred patients while the other sites used different eligibility and storage conditions. Assigning the entire gap to a laboratory effect would miss a measurable change in case mix. The original ovarian paper discusses difficulty distinguishing benign disease and variable handling. Its other models target different comparisons.

## A later four-marker model

[Zhang et al. (2024)](https://doi.org/10.1038/s41598-024-73783-0) describe the sites and storage. Their [supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC11436735/bin/41598_2024_73783_MOESM1_ESM.pdf) reports removing redundant cases and describes matching 131 of 600 ovarian/liver/bladder training cases to controls from that combined dataset. The remaining 469 controls came from the lung dataset. The paper also reports a paired lung surgery comparison, a useful separate check.

Supplemental Table 1 gives fold changes and B statistics. We could not recover the exact signed t weights or individual splits from those tables. We therefore examined the four inputs separately. For each marker, orient the deposited value by the reported fold-change sign. Use **only noncancer groups 1 and 3**, both sexes, same recorded age and sex (2,242 pairs). Group 1 ranked strictly higher in the following fractions of pairs.

| Marker | Direction | Fraction |
|---|---|---:|
| miR-5100 | + | .280 |
| miR-1228-5p | − | 1.000 |
| miR-8073 | + | .991 |
| miR-663a | + | .999 |

Three markers distinguish control sources almost perfectly. The fourth points the other way. An equal-weight signed sum favours group 1 in .996 of these pairs. This sensitivity check cannot reproduce the published index or quantify bias in its validation AUC. The next discriminating evidence would be source-specific performance with the fitted weights and original allocation.

[Replay](sitescore.py) takes the [matrix and platform file](FOURCODES.md) followed by the [GSE106817 series matrix](SERUMLINKS.md). It uses the adjacent serumlinks.py and checks all input hashes. No individual rows are emitted.
