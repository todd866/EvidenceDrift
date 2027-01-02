# The same four markers track surgery and distinguish control groups

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSURGERY.md). Please use public evidence only.

For a family of four-marker scores, **at least 169 of 180 lung surgery patients must have had a lower postoperative score** if their preoperative samples are among the 1,566 in the matrix. This holds for every one-to-one pairing, even allowing a twofold spread in weights.

The same scores also distinguish two noncancer populations in a separate series. A real change after surgery can coexist with strong sensitivity to the choice of controls.

## What we can recover

[Zhang et al. (2024)](https://doi.org/10.1038/s41598-024-73783-0) report 180 paired samples in Figure 4C. We use the signs from Supplemental Table 1, positive for miR-5100, miR-8073 and miR-663a, negative for miR-1228-5p. The deposited measurements enter linearly. We vary the ratio R of largest to smallest absolute weight. A common increasing affine rescaling preserves ranks.

These are sensitivity bounds. We could not establish the actual weight ratio. The [earlier paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8946599/) and [patent application example](https://patents.justia.com/patent/20240209451) use three different markers alongside miR-5100. We did not substitute those coefficients.

| Maximum ratio | Minimum decreases out of 180 | Minimum group 1 wins vs 2 out of 2,646 | Minimum group 1 wins vs 3 out of 2,242 |
|---:|---:|---:|---:|
| 1 |176|2,535|2,232|
| 2 |169|2,348|2,081|
| 3 |151|2,171|1,819|
| 4 |136|2,006|1,609|
| 8 |79|1,642|1,140|

The two right columns compare [numbered noncancer groups](SITESCORE.md) in GSE113740, keeping only same-age, same-sex pairs. Rows appear in multiple pairs. Recruitment, disease mix, storage and site can all differ. The left column uses GSE137140. The groups from these series are never paired across datasets.

## How the bound works

For each pair take four differences after orienting each marker. Let P be the sum of positive differences and N the absolute sum of negative ones. If P > R × N, the first score must exceed the second. Give every adverse term the largest allowed weight and every favourable term the smallest. Even this combination cannot reverse the order. [Lean 4.36](AdverseWeight.lean) verifies the integer inequality and attainment at these endpoints. Finite decimal weights can be scaled to integers.

For surgery, draw an edge from each postoperative sample to every preoperative sample for which a decrease is **not** forced. At R = 2, 275 edges survive among 281,880 possible pairs. They can support only 11 disjoint matches. The code verifies a matching of size 11 and a set of 11 vertices touching every surviving edge. Thus at most 11 patients can escape the forced decrease. This conservative procedure allows different adverse weights for each pair. A single fixed score might force more decreases.

[Python check](cone.py) takes the compressed [GSE113740](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE113nnn/GSE113740/matrix/GSE113740_series_matrix.txt.gz) and [GSE137140](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE137nnn/GSE137140/matrix/GSE137140_series_matrix.txt.gz) matrices in order. It checks hashes, converts exact decimals to integers and verifies the graph certificates with NumPy and SciPy. Lean covers the pair inequality only. The data, patient pairing premise and matching calculation remain external.

A lower score does not establish return to a normal range, tumour-specific causation or screening benefit. Perioperative changes and sample handling remain alternatives. A useful next comparison would include patients undergoing similar surgery for benign disease.
