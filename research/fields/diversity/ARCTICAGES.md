# How old is an adaptation shared along a coast?

> **Working analysis · open for review.** AI-assisted reanalysis of published aggregate estimates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Arctic%20ages). I used published genetic ranks and modelled new comparison panels. I had no individual genomes or original likelihoods for the comparison variants.

A small number of crews can change what an entire settlement eats. If they bring home much of the food, selection related to diet could extend to households that never go to sea. Selection related to repeated immersion might be concentrated in the workers. Both histories could leave a genetic signal far beyond the original crews through [intermarriage and recruitment](../face/ISLANDWORK.md).

Two markers studied in Greenland illustrate why it is difficult to run this history backwards. **Both are close to universal in one ancestry-specific estimate. One is also common in a geographically distant comparison, where the other is exceedingly rare.** They also differ in how strongly a genetic analysis supports selection.

## When did the variants arise?

I matched Supplementary Tables 7 and 9 of [Stæger and colleagues (2025)](https://doi.org/10.1038/s41586-024-08516-4) by variant label. The [source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11903302.1/41586_2024_8516_MOESM4_ESM.xlsx) gives estimated frequencies for the Greenland Inuit component of the study and for Indigenous Mexican ancestry in the Mexico City Prospective Study. These figures describe specific analyses. The estimate of 100% does not establish universal carriage.

| Marker | Greenland Inuit | Indigenous Mexican | Estimated age in years, median and 95% credible interval |
|---|---:|---:|---:|
| FADS1/2 rs74771917 | 98.30% | 78.82% | 80,459 (29,567–253,662) |
| CPT1A rs80356779 | 100% | 0.0005% | 16,820 (11,508–25,180) |

The researchers sampled branch lengths 10,000 times while holding the inferred genetic tree topology fixed. They allowed the mutation to fall uniformly within each sampled branch and used 28 years per generation. Even the younger end of the FADS interval is older than the older end of the CPT1A interval. The intervals omit uncertainty about tree topology. The age of a mutation can predate a change in diet, migration or selection by many millennia. Neither estimate dates a maritime economy.

A useful check comes from [Mathieson and Falush's ancient DNA analysis](https://doi.org/10.1093/molbev/msaa064). At the FADS region a strong population contrast weakened when ancient European foragers replaced one present-day comparator. Changes among the comparison populations could account for much of the apparent signal. That analysis addressed different populations and haplotypes. The Greenland study instead used inferred genealogies to test frequency changes. An old inherited variant could subsequently experience selection in the Arctic. Both findings can hold.

## Would the same markers stand out against another panel?

Stæger and colleagues compared each of five candidates with 999 other variants matched on derived allele frequency. They excluded nearby regions within 5 Mb of the tested variants. FADS and CPT1A used the full 448-genome genealogy. The other three used a masked analysis. I kept all five in the published multiple-testing correction.

Starting from the reported ranks, I reproduced all five empirical p values, their exact binomial intervals and their Benjamini–Hochberg adjustments. CPT1A ranked first, giving 1/1,000 and an adjusted 0.005. FADS ranked fifteenth, giving 15/1,000 and an adjusted 0.0375. With other ranks fixed, **six additional comparisons ahead of FADS** move it to rank 21 and above the 5% cutoff. The original ranks cannot be verified from these summaries alone.

To assess the scale of that sensitivity, suppose each matched draw independently beats the focal score with an unknown probability. Use the reported rank minus one as the count of such draws, assuming no ties. Update a beta prior with those 999 observations. A new panel then has a beta-binomial count. The table gives the chance that the adjusted value clears 5% on a new panel of 999, keeping the genetic data and fitted scores fixed.

| Starting prior | FADS, independent panels | FADS, bounds allowing dependence between panels | CPT1A, independent panels |
|---|---:|---:|---:|
| Beta(½,½) | 84.70% | 83.10–93.28% | 99.9965% |
| Beta(1,1) | 82.37% | 80.71–89.99% | 99.9832% |

These are chances of repeating a statistical decision under specified sampling assumptions. They do not measure the probability of selection. Linkage among controls, sampling without replacement from a small pool, frequency matching and uncertainty in the genealogies can all affect this exercise. The dependence bounds keep each panel's count model fixed. They cannot address dependence among variants within a panel.

For each marker there are six possible ranges separated by the five cutoffs 0.01 through 0.05. I summed the probabilities of all 7,776 combinations. For the bounds, FADS passes if it and CPT1A both reach 0.02. If FADS passes above 0.02, either TBC1D4 must reach 0.03 or LDLR or SI must reach 0.05. Intersection and union bounds then apply without independence between panels.

## What this changes in the coastal reconstruction

I give the CPT1A signal more weight for a change in frequency beyond what the matched comparisons usually show. I would keep an old, widely shared genetic background in the reconstruction alongside more geographically concentrated changes. A marker can track a nearby selected variant. Even a perfectly stable rank would leave open diet, cold exposure, other pressures and the role of demographic history. Neither marker identifies who swam, who controlled the catch or how a brow developed.

The most informative missing comparison for the specialist hypothesis is between people sharing food but differing in exposure to the water, followed through changes in access to work. A second comparison across settlements connected by marriage could help distinguish the movement of people from the spread of a food economy. [Bajo connections](BAJOLINKS.md) show how different kinds of genetic evidence can put different settlements at the centre of such a network.

## Reproduce

Run `sh replay_arcticages.sh` here with curl, uv and Lean 4.36.0 via elan. The [script](arcticages.py) checks the source workbook hash. [Results](arcticages.txt) include four panel sizes and adjustments at the marginal interval endpoints, which are sensitivity checks rather than simultaneous confidence intervals. [Tests](test_arcticages.py) compare the decision calculation with SciPy and a closed-form example. [Lean](ArcticAges.lean) checks sufficient and necessary conditions on the five bins. These checks do not refit the genetic trees or establish a cause of selection.
