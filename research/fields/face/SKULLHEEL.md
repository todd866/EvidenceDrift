# Can an allele track higher skull density and a lower heel estimate?

> **Working analysis · open for review.** AI-assisted comparison of public association summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Skull%20and%20heel%20directions).

**Yes. Near EYA4 the A allele of rs11759873 tracks higher skull mineral density and a lower heel ultrasound estimate.** This is the same allele that [almost always travelled with A at a forehead shape marker](VAULTPHASE.md) in a separate reference sample. I checked the shape marker itself, rs296418, in the original heel study. Its A allele also tracks a lower estimate.

For a history involving specialist swimmers, this opens a specific possibility. Some inherited changes could move regional skeletal traits in different directions even in a population where the traits usually move together. A community could also change childhood loading or nutrition without any change in allele frequencies. Neither association tells us who swam, whether buoyancy changed, or whether the forehead could withstand a harder blow.

## Three sites beyond the skull

I read all 78 selected skull signals at 59 loci in [Supplementary Table 1, pp. 13–14](https://pmc-oa-opendata.s3.amazonaws.com/PMC10319806.1/42003_2023_4869_MOESM2_ESM.pdf#page=13). To compare like estimates, I used marginal associations at both sites and required skull P below 5 × 10⁻⁸. Each cell gives the number with opposite signs divided by the number meeting both thresholds.

| Second measurement | Second P below 5 × 10⁻⁸ | Second P below 0.05/78 |
|---|---:|---:|
| Femoral neck | 0/11 | 0/20 |
| Lumbar spine | 0/10 | 0/22 |
| Heel estimate | 7/55 | 9/62 |

The [skull study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10319806/) also selected variants using a joint model. Keeping all selected rows and requiring only heel P below 5 × 10⁻⁸ gives 8 opposite signs among 59, across six loci. Substituting joint skull coefficients increases this to 10. Two skull coefficients reverse when other variants are included. Conditioning changes the comparison.

These counts describe a selected table. Nearby markers can travel together. The three filters retain different sets of markers, and the large heel study can detect smaller effects. Two table rows use heel proxies and neither passes the stricter heel cutoff. The zeroes give little support for extrapolating the heel result to the hip or spine. They also leave considerable room for undetected differences.

## What happens at EYA4?

| A allele | Skull marginal | Skull joint | Heel aligned to A | Femoral neck | Lumbar spine |
|---|---:|---:|---:|---:|---:|
| rs11759873 | +0.089 | +0.056 | −0.03592 | +0.005 | −0.009 |
| rs13204469 | +0.109 | +0.087 | −0.03762 | −0.023 | −0.020 |

For rs11759873 the skull P is 5.85 × 10⁻³³ and heel P is 4 × 10⁻⁸³. The hip and spine P values are 0.492 and 0.324. For rs13204469 they are 0.006 and 0.037, both above 0.05/78. Each coefficient uses its study's scale. Adding the skull and heel coefficients would give no estimate of net skeletal mass.

The [original heel study](https://doi.org/10.1038/s41588-018-0302-x) also gives −0.03562 per A at rs296418 (P = 1.8 × 10⁻⁸¹). Its near-perfect linkage with rs11759873 makes this an expected observation in the same data. The [other EYA4 marker](VAULTLD.md), rs13204469, tracked the shape marker much less closely. The shared label conceals distinct inheritance patterns.

The [shape map](VAULTPHASE.md) still leaves the anatomical direction unresolved. Skull density from DXA, heel ultrasound, external forehead displacement, local cortical thickness and whole-body buoyancy each require their own measurements. A model that assigns a single inherited “robustness” score to the entire skeleton would miss the signs here if it required every region to respond in the same direction.

## Audit and reproduction

I matched all 76 non-proxy rows to [GCST006979](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST006001-GCST007000/GCST006979/) by build 37 chromosome, position and rsID. I used the original effect and non-effect alleles to orient the coefficient and frequency to skull A1, with the [recommended P.NI column](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST006001-GCST007000/GCST006979/readme.txt). All 76 heel signs agreed with the supplement. Excluding strand-ambiguous A/T and C/G pairs and frequency differences above five percentage points leaves **6/48** opposite among markers passing both genome-wide cutoffs. Both EYA4 rows survive. This checks transcription and coding using the source study. It adds no new participants.

Run `sh research/fields/face/replay_skullheel.sh` with curl, uv and Lean via elan. The [replay](replay_skullheel.sh) downloads about 455 MiB. Set HEEL_GZ to an absolute path to the original compressed file to reuse a download. [Python](skullheel.py) checks both file digests. In the [report](skullheel.txt), threshold 2 includes every row, gws and bonf filter heel P alone, and “marginal both” additionally filters skull P. [Tests](test_skullheel.py) check orientation and numerical boundaries. [Lean](SkullHeel.lean) verifies sign preservation under simultaneous recoding and the signs of weighted sums of the two rounded coefficient pairs. Those sums are arithmetic illustrations only.
