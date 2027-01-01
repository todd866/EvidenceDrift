# How specifically do genetic results point to the brow?

> **Working analysis · open for review.** AI-assisted reanalysis of a preprint, published summaries and public genetic reference panels. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Orbit%20and%20vault). Only aggregate results appear here.

**Of 45 shape markers that passed three external checks, 42 carried labels for both the upper inner eye region and the front of the cranial vault.** That sounds remarkably specific. But 20 carried every anatomical label available. Only one of the 45 had the upper inner eye region as its primary label.

This distinction matters to the [mechanical model](BROWFRAME.md). Surrounding bone changed which reinforcement pattern worked best in that model. A genetic association with a broad area of the head could involve the support around the brow, its local geometry, the tissue over it or several of these together.

## What was measured and checked?

The [version 2 preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC12776260/) used MRI head surfaces from UK Biobank participants selected for White British background and similar genetic ancestry. It divided shape into 67 overlapping hierarchical segments. I joined all 2,579 lead markers across [Supplementary Data 1 and 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12776260.2/media-1.xlsx) by identifier. I counted the primary and additional regional labels together, then inspected the primary labels separately. The 16 labels aggregate segments. They are dependent, and a count of labels does not measure physical area.

The external tests cover the whole face in European and East Asian studies and the whole cranial vault in a third study. Each table entry tests a marker or a proxy with reported squared correlation above 0.4. I reproduced all three sets of Benjamini–Hochberg adjusted values from their raw probabilities, separately among the markers tested in each dataset. At 0.05 the counts are 652/2,519, 425/2,425 and 122/2,527. Requiring all three is my descriptive filter. It has no demonstrated joint error rate and favours effects detectable across broad regions. It cannot verify the same local shape change or its direction in all three datasets.

| Filter across all three studies | Evaluable | Passed | Both labels among passes | Distinct reported loci with both among passes |
|---|---:|---:|---:|---:|
| Unadjusted p below 0.05, proxies allowed | 2,374 | 135 | 105 | 64 |
| Adjusted below 0.05, proxies allowed | 2,374 | 45 | 42 | 26 |
| Adjusted below 0.05, same marker throughout | 1,697 | 39 | 37 | 24 |

The preprint gives 50,622 in Results and 50,662 in the final GWAS Methods. The workbook contains 446 leads with sample size above 50,622 and reaches 50,662. I used the marker rows without assigning a single denominator to all analyses. This discrepancy leaves the anatomical counts unchanged.

## Why the comparison group matters

Of 2,374 evaluable leads, 471 have both labels. Drawing 45 uniformly would give about nine with both. Instead, match the number drawn at each label count to the number actually passing there. Multiplying the passing count in each stratum by its fraction with both labels and summing gives **37.50 expected against 42 observed**. In the direct-only analysis the comparison is 32.00 against 37. Matching on breadth also conditions on the target labels themselves. These are descriptive benchmarks, without adjustment for signal strength or dependence within loci.

Now condition on the individual label totals among the 45. There are 43 upper inner orbital labels and 44 anterior vault labels. Their overlap must be at least 43 + 44 − 45 = 42 and at most 43. The observed 42 is the minimum. The direct-only result likewise reaches its minimum of 37. These bounds explain why a high overlap alone says little about special coupling. They leave open why each region appears so often in the first place.

## Two leads for anatomical follow-up

With direct tests throughout, 38 evaluable leads have the upper inner orbital region as their primary label. Only **rs2247822** passed all three adjusted checks. The equivalent count for the anterior vault is one of 34, **rs9557284**. Both leads have both labels.

| Marker | Nearby genes listed in the workbook | Label count | Adjusted values for the two face studies and vault |
|---|---|---:|---|
| rs2247822 | RUNX1, SETD4 | 12 | 0.00155, 0.01697, 0.00187 |
| rs9557284 | CLYBL, ZIC5 | 7 | 0.00782, 0.00120, 0.00080 |

A second primary anterior vault lead, rs10923781, passed with a proxy in the East Asian study. Gene proximity alone cannot identify the responsible gene. The next anatomical comparison would measure the external profile, bony projection relative to the eye, wall thickness and surrounding support in the same participants. The [photographic UBE2O association](PROFILE_BROW.md) illustrates why the distinction matters.

## Do skull mineral density markers travel with these signals?

I compared the 45 leads with 78 [skull mineral density signals](https://pmc.ncbi.nlm.nih.gov/articles/PMC10319806/) from [Table S1, pp. 13–14](https://pmc-oa-opendata.s3.amazonaws.com/PMC10319806.1/42003_2023_4869_MOESM2_ESM.pdf#page=13) in the same build 37 coordinates. Six pairs fell within 50,000 bases. Neither of the two primary leads above appears in those pairs. Using the [1000 Genomes Phase 3 reference sample](https://www.internationalgenome.org/1000-genomes-summary/), I calculated squared allele correlation on phased chromosomes separately within each panel. Panels with no variation at one marker contribute no correlation.

| Shape and density markers | Bases apart | Median r² | Panels at or above 0.90 / informative |
|---|---:|---:|---:|
| rs11757185 and rs11759873 | 4,571 | 0.623 | 4/26 |
| rs11760378 and rs4383904 | 4,732 | 0.039 | 0/24 |
| rs776700095 and rs56335989 | 1,225 | unresolved | exact shape ID missing at coordinate |
| rs10086196 and rs10108399 | 49,583 | 0.914 | 14/26 |
| rs3781586 and rs11228240 | 18,897 | 0.482 | 0/25 |
| rs12602679 and rs72856781 | 3,957 | 1.000 | 20/26 |

Near EYA4, [another shape marker 14,590 bases away](VAULTLD.md) tracked rs11759873 at or above 0.90 in all 26 panels. The closer marker here reaches that level in four. Even a gene name and a shorter physical distance can point to a poorer genetic proxy. These correlations do not measure shape in the reference panels. They provide no basis for ranking populations by brow projection, inferring political behaviour or identifying a history of selection for swimming or combat.

Run `sh research/fields/face/replay_orbitvault.sh` with curl, uv and elan. The [replay](replay_orbitvault.sh) checks both publication hashes, reads public reference ranges in memory, compares [results](orbitvault.txt) and runs [tests](test_orbitvault.py). The [analysis](orbitvault.py) uses the [existing phased reader](phasecheck.py). The [Lean proof](OrbitVault.lean) checks only the conditional overlap bounds.
