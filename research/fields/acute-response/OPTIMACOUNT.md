# How many breast tumours actually received conflicting risk calls in OPTIMA prelim?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOPTIMACOUNT.md). Please use public evidence only.

The [abstract](https://doi.org/10.1093/jnci/djw050) describes 183 of 302 tumours (60.6%) as assigned to different risk groups. Reading [Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5939629/) as agreement on the binary risk split described in the Results gives **143 or 144 tumours (47.4% or 47.7%)** with observed calls on both sides. That moves the estimate below half of the 302 tumours. The denominator includes incomplete panels.

The Results describe 183 tumours without five-way consensus. That count checks out. Five observed calls agree in 119 tumours, leaving 183. But four low calls and a missing test fail the five-way criterion just as four low calls and a high call do. Only the second pattern shows disagreement.

## Count the categories represented in each tumour

A test with two agreeing peers belongs to a group of three. All three tests contribute to the same row of Table 5. Divide each row total by the group size to count each represented category once per tumour.

| Other tests agreeing | Calls across five columns | Groups |
|---:|---:|---:|
| 4 | 595 | 119 |
| 3 | 376 | 94 |
| 2 | 222 | 74 |
| 1 | 150 | 75 |
| 0 | 83 | 83 |
| Total | 1,426 | 445 |

There are 84 missing calls. Only one Oncotype DX call is missing, so at least 301 tumours have a result. Each tumour with a result contributes one group, plus one more if both binary categories occur. Subtracting 301 or 302 from 445 gives 144 or 143. Thus **39 or 40 of the 183** lack evidence of opposing calls. The paper says tissue was sufficient for alternative testing in the one case missing Oncotype DX. If any alternative risk test returned a result there, the count is 143.

## What this establishes

The [checker](optimacount.py) tests the identity on all 243 patterns of five high, low or missing calls. Separately it fits nonnegative integer pattern counts to all 30 cells of Table 5, the high-risk totals in Table 3 with IHC4-AQUA mid and high combined, 26 uniformly high tumours and at least 236 complete risk panels. Both endpoints are feasible under these constraints. The checker verifies each integer solution against the margins. It does not reconstruct individual records or impose the pairwise kappas.

This conclusion depends on Table 5 counting matching binary results among available calls. Even with three or more possible labels, 144 remains an upper bound if agreement means identical labels. Each mixed tumour still requires at least one extra group. A rule where agreement is not transitive would require a new calculation. A cross-tabulation of the numbers of high, low and missing calls per tumour would settle it. We retain the study’s broader finding that the assays often disagree. This calculation cannot identify the better test, show treatment benefit or count changes in actual care.

Source checks used the [published article](https://pmc.ncbi.nlm.nih.gov/articles/PMC5939629/) and [archived manuscript](https://wrap.warwick.ac.uk/id/eprint/79314/1/WRAP%20Bartlett_JNCI%202016.pdf). The final table supplies the zero and missing rows.
