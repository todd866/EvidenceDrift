# What does the UBE2O brow association measure?

> **Working note · open for review.** AI-assisted reanalysis of published aggregates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20profile%20association). Independent checks against the original association output would help resolve a separate eyelid discrepancy.

[Does a projecting brow come with a square chin?](CANDELA.md)

**The marker rs453116 near or in UBE2O is a candidate for a difference in facial profile.** A simple allele-count fit explains about **0.70%** of the variation in the published brow measure among those tabulated. It remains unknown whether the signal involves the bony arch above the eye.

The [study](https://doi.org/10.1093/fsr/owad011) examined photographs of 4,179 Korean adults. [Supplement S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10265972.1/supplementary_table_s1_owad011.xlsx) lists trait 25 as the horizontal separation of two profile landmarks, o and n. Height and angle have separate entries. Either endpoint can move, and both are on the visible surface. A change at the nasal root, overlying tissue or head orientation can alter such a distance. [Projection at the upper orbital rim](JOINT.md) is a different mechanical quantity.

## How much information does the marker carry?

[Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10265972/#TB3) gives three groups totalling 3,988, leaving 191 of the overall study sample outside this comparison. The article describes excluding extreme trait values. The table alone cannot explain each exclusion.

| Copies of A | Count | Published mean | Standard deviation |
|---:|---:|---:|---:|
| 0 | 3,311 | 0.51 | 0.98 |
| 1 | 655 | 0.74 | 0.87 |
| 2 | 22 | 0.57 | 0.73 |

The means peak at one copy, as the paper observes. One copy exceeds zero by 0.23 on the displayed scale (approximate Welch 95% interval 0.155 to 0.305). Two copies differ from one by −0.17 (−0.500 to 0.160). With only 22 people in the last group, these means offer little support for choosing a biological mechanism of dominance or a reversal at two copies. These intervals use rounded summaries and ignore discovery selection.

Reconstructing within-group variation from the standard deviations and between-group variation from the means gives a slope of 0.204 per copy. The additive fit explains 0.696% of the displayed variation. Allowing three unrelated means raises that to 0.779%. These are in-sample descriptive fits. The original adjusted regression used age, sex and body mass index and lists this trait among those transformed. Its coefficient of 0.212 should **not** be read as millimetres of extra bone per copy. Neither model estimates total heritability.

## How strong is the evidence across populations?

The A frequency from these counts is 699/7,976 or 8.76%. [S4](https://pmc-oa-opendata.s3.amazonaws.com/PMC10265972.1/supplementary_table_s4_owad011.xlsx) reports reference-panel frequencies of 4.97% in Europe, 9.83% in Africa, 11.10% in the Americas, 11.51% in East Asia and 12.90% in South Asia. These are broad 1000 Genomes sample labels. S4 gives **no brow measurements in those panels**. The tabulated frequencies alone cannot establish differences in bony projection, portability of the association, historical exposure to violence or selection. I used the published frequencies without accessing participant genotypes.

Table 2 gives p = 4.48 × 10⁻⁸, below the study's 5 × 10⁻⁸ discovery threshold. This is compatible with the printed coefficient and standard error. The paper applies a separate 0.05/8,056,211 threshold to previously reported signals. The new brow signal would miss that stricter cutoff. As a sensitivity check, even dividing the discovery threshold by two puts it below the brow p. Dividing by all 85 traits gives 5.88 × 10⁻¹⁰. Many measurements share landmarks, so the latter rule is conservative. Neither calculation provides independent replication.

## A separate discrepancy that changes a threshold decision

I compared all nine marker and trait pairs in Table 2 with the [203 pairs in S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10265972.1/supplementary_table_s2_owad011.xlsx). All five previously reported pairs appear. None of the four newly reported pairs appears under the exact same identifier and trait, including the brow result. S2 contains other markers for two of the new traits. It has no brow protrusion entries. This limits cross-checking and does not invalidate the main table.

For **left eyelid peak width**, rs3934687 near FAT4, the [article PDF, page 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC10265972.1/PMC10265972.1.pdf#page=4) and article XML give p = 1.06 × 10⁻⁹. S2 gives 2.68 × 10⁻⁸. Both display −0.048 ± 0.009. Both p-values pass the discovery cutoff. Only the main value passes the stricter 6.2064 × 10⁻⁹ cutoff.

Even taking the largest magnitude coefficient and smallest standard error consistent with nearest-thousandth rounding, the ratio is at most 0.0485/0.0085, or 5.706. A two-sided normal test then gives p at least 1.157 × 10⁻⁸. A conventional finite-sample t test has heavier tails. **The supplementary value is compatible with this check. The main value is too small** if the coefficient, standard error and p describe the same ordinary two-sided regression test. The original regression output would settle which fields belong together. This discrepancy concerns the eyelid alone.

## What would connect the profile to the historical question?

The most informative comparison would measure the profile, bony midline, left and right arches, nasal root and tissue thickness in the same participants. A signal confined to the nasal root would have a different interpretation from one that predicts upper rim projection at fixed eye depth. The [existing CT and vault comparison](REPLICATION.md) illustrates why the distinction matters. Even a replicated bone association would leave the evolutionary cause open.

## Reproduction

[Source study and supplements](https://pmc.ncbi.nlm.nih.gov/articles/PMC10265972/), *Forensic Sciences Research* (2023), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). New aggregate calculations for noncommercial research. [Python](profile_brow.py) checks file hashes, compares the nine XML entries with the PDF and joins S2 by marker and trait. [Output](profile_brow.txt) gives rounding intervals and the reference frequencies. [Tests](test_profile_brow.py) compare summary calculations with a direct fit to synthetic observations. [Lean](ProfileBrow.lean) checks the rounded ratio bound, the ordering of displayed means and the two-test sensitivity. The tail probabilities are numerical calculations.

```sh
uv run --with openpyxl==3.1.5 --with pymupdf==1.28.2 --with scipy==1.18.1 python profile_brow.py > /tmp/profile_brow.out
diff -u profile_brow.txt /tmp/profile_brow.out
uv run --with openpyxl==3.1.5 --with pymupdf==1.28.2 --with scipy==1.18.1 python -m unittest test_profile_brow
lean +leanprover/lean4:v4.36.0 ProfileBrow.lean
```
