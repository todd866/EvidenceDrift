# How many frontal signals can one genomic region contain?

> **Working analysis · open for review.** AI-assisted comparison of public association summaries and reference genotypes. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Frontal%20signals). The numerical sensitivity model uses invented assumptions about unreported quantities.

**Keep rs10923781 as a separate candidate for a joint analysis with rs3936018.** Both markers have strong associations with the same frontal region in children. The original study's rules would group them by distance alone. Their allele counts usually track one another weakly in public reference panels. The available results cannot establish two causal variants.

The distinction matters for reconstructing how a face changes. A marker associated with an entire frontal surface might reflect growth of the braincase, a change near the eyes or both. Several inherited influences on that surface could lie close together on a chromosome. Counting a genomic region once can hide that complexity. Counting each association as an independent adaptation can exaggerate it.

## Same region, different counting rules

The [vault study](https://www.nature.com/articles/s41467-023-43237-8) grouped significant markers within 250,000 bases of a peak regardless of genetic correlation. The [later preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC12776260/) tested whether additional markers were still associated with at least one of 67 head regions after accounting for earlier leads in the same genomic region. That procedure can separate signals in the adult head study. It does not answer whether a marker adds information about one frontal region in children.

I followed the [earlier lookup of rs10923781](VAULTLOOKUP.md). Its region, number 59 in [Supplementary Data 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12776260.2/media-1.xlsx), contains 18 leads. I retained all 16 single-base substitutions and excluded two length changes, rs78275773 and rs35949990. I added the original vault lead rs3936018 from [Table S1, page 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC10654897.1/41467_2023_43237_MOESM1_ESM.pdf#page=9). Four of the 17 passed the paper's genome-wide threshold of 5 × 10⁻⁸ in [frontal segment 11](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90270001-GCST90271000/GCST90270337/harmonised/).

| Marker | Bases from rs3936018 | Segment 11 p | Median absolute allele-count correlation with rs3936018 | Informative panels |
|---|---:|---:|---:|---:|
| rs3936018 | 0 | 4.10 × 10⁻¹⁹ | reference | — |
| rs55696509 | +4,286 | 1.12 × 10⁻¹⁸ | 0.848 | 25 |
| rs10923781 | +113,715 | 6.38 × 10⁻¹² | 0.069 | 25 |
| rs61806207 | −185,945 | 2.16 × 10⁻⁸ | 0.097 | 21 |

The last row misses the stricter study-wide threshold of 4.37 × 10⁻⁹. The original study also reports no successful replication of rs3936018 in its UK Biobank comparison. [Forehead image masking](REPLICATION.md) complicates that negative result. The current lookup reuses the discovery statistics.

## How well does one marker predict another?

I calculated correlations between diploid allele counts separately in each of 26 [1000 Genomes Phase 3 panels](https://www.internationalgenome.org/1000-genomes-summary/). Both markers must vary in a panel. For rs10923781 versus rs3936018 the largest absolute correlation was 0.424. Requiring at least 20 copies of each less frequent allele left seven panels and a maximum of 0.206. The cutoff is an exploratory check for sparse counts and changes which panels contribute.

Subtracting each panel's own mean count before pooling gives an absolute correlation of 0.020 for that pair and 0.822 for rs55696509 versus the lead. Opposite signs can cancel in this pooled calculation. On phased chromosome copies the median **squared** correlation of rs10923781 with the lead was 0.0031, with maximum 0.0498. Allele counts and phased copies are different units of analysis. None of these reference correlations measures the effective correlation after adjustment in the children.

## What information is missing?

Consider a hypothetical score vector for each marker, with one coordinate per shape dimension. Read the lengths A and B from the two marginal chi-square probabilities. I used 38 dimensions for segment 11 from [Figure 1a](https://pmc-oa-opendata.s3.amazonaws.com/PMC10654897.1/41467_2023_43237_Fig1_HTML.jpg) and [Supplementary Figure 14, page 8](https://pmc-oa-opendata.s3.amazonaws.com/PMC10654897.1/41467_2023_43237_MOESM1_ESM.pdf#page=8). This assigns lengths 13.149 to the lead and 11.382 to rs10923781. The public probabilities leave the angle between the two vectors unknown.

Assume standardised Gaussian scores with identity noise covariance within each marker and cross-covariance r times the identity. Orient the second marker so r is nonnegative. Under a model where the lead accounts for the second signal, the second vector given the first has mean r times the first vector and covariance (1 − r²) times the identity. The squared standardised residual is

    Q = (B² + r²A² − 2rAB cos θ) / (1 − r²).

Parallel vectors give the smallest residual and largest upper-tail probability. Here are illustrative upper tails from a chi-square distribution with 38 degrees of freedom for rs10923781.

| Assumed r | Parallel | Perpendicular |
|---:|---:|---:|
| 0.10 | 8.12 × 10⁻⁸ | 2.09 × 10⁻¹² |
| 0.20 | 0.000085 | 6.03 × 10⁻¹⁴ |
| 0.30 | 0.0109 | 8.03 × 10⁻¹⁷ |
| 0.40 | 0.213 | 1.33 × 10⁻²¹ |

At low correlation even parallel effects leave a substantial residual. At 0.40 the angle matters enormously. The closer marker rs55696509 provides a useful contrast. At its pooled reference correlation the parallel upper tail is about 1. One panel has perfect allele-count correlation, which makes the model singular.

These are sensitivity calculations. The reported canonical correlation tests need not have this joint Gaussian representation. Marker selection used these same data, and an unmeasured third variant could influence both associations. A real conditional test needs the study's adjusted genotype correlations and joint shape information, ideally a direct refit of both markers and other regional leads using the same children. Even that test would concern the head surface. It could not establish [local reinforcement](BROWFRAME.md), a history of fighting or selection for a lighter skeleton.

## Reproduction

Run `sh research/fields/face/replay_frontalblock.sh` with curl, uv and elan. The [analysis](frontalblock.py) checks source hashes, coordinate conversion in both directions, alleles and the published peak. The [replay](replay_frontalblock.sh) compares [aggregate results](frontalblock.txt) and runs [tests](test_frontalblock.py), including Gaussian simulations at three correlations. [Lean](FrontalBlock.lean) checks only the distance inequalities and the lower bound on the residual numerator given a bound on the cross term.
