# Do the diving study’s four genetic markers predict spleen volume elsewhere?

[Could a small diving workforce change an island’s gene frequencies?](ISLANDWORK.md)

> **Working note · open for review.** AI-assisted check of published statistics. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Diving%20study%20spleen%20volume). Independent review of the original combination procedure would help.

**None of the four PDE10A markers singled out in the 2018 diving study showed a clear association with spleen volume in a later UK MRI sample of 32,860 people.** The 2018 field comparison remains evidence for a real difference between the sampled communities. How much of that difference came from inherited physiology remains open.

## Why this matters for coastal history

Imagine families sharing a fishing ground for generations. Divers face repeated oxygen shortages. Boat crews and inland trading partners can share their catch without those exposures. Even a strong local inherited response among divers could tell us little about the skeleton of a person buried beside the fishing ground.

For a reconstruction around 100,000 years ago, I would allow specialized diving within a wider maritime economy. A second plausible history has little diving and extensive boat travel, shore collecting and exchange. Both can generate abundant marine food debris. The case for a lighter skeleton needs evidence about buoyancy, development and reproductive success. [Land training among swimmers](JUMPS.md) offers one reason skeletal differences might arise during growth. [Brow protection under paired impacts](LOBES.md) addresses another mechanical problem. Neither requires that spleen size, limb mineral and brow projection evolved together.

## Follow the measurements

The [2018 Cell study](https://www.sciencedirect.com/science/article/pii/S0092867418303866) compared ultrasound measurements in 43 Bajau and 33 Saluan participants after excluding close relatives. The adjusted group coefficient was 44.40 (SE 21.62, p = 0.0438). The within-Bajau diver comparison gave p = 0.2663. That comparison leaves room for shared childhood exposure, unequal training histories and limited precision.

The minimum among 25 Table 1 tests was rs3008052 (p = 0.0003, or 0.0075 multiplying by 25). The methods associate T with larger spleens. Reanalyses of overlapping subsets reuse participants. The hormone association in another cohort concerns circulating T4. It does not measure mediation from genotype through T4 to spleen size in the divers.

I took the four linked markers listed together on PDF page 9 before inspecting the later estimates. This is a retrospective check. The [UK study](https://doi.org/10.7554/eLife.65554) used MRI and a mixed model in a restricted British ancestry sample. Its [catalogue entry](https://www.ebi.ac.uk/gwas/studies/GCST90016667) identifies the trait and sample size. Effects below use the deposited scale per effect allele. Intervals use beta ± 1.96 SE.

| Marker | Effect / other | Beta | 95% interval | Deposited p |
|---|---|---:|---:|---:|
| rs3008052 | T/C | 0.00300 | −0.01178 to 0.01779 | 0.69 |
| rs2983527 | A/G | 0.00158 | −0.01256 to 0.01572 | 0.83 |
| rs3008050 | T/C | 0.00110 | −0.01280 to 0.01501 | 0.88 |
| rs3008049 | G/A | −0.00112 | −0.01576 to 0.01353 | 0.88 |

The lead estimate points in the predicted direction but is only 0.40 SE above zero. [Full output](bajau.txt) includes simultaneous Bonferroni intervals. These correlated markers represent one region. Differences in linkage to a causal variant, exposure, age, phenotype measurement and adjustment could limit transfer. An inflated initial estimate after screening is also possible. We lack a common effect scale here for a between-study heterogeneity test. The UK analysis cannot resolve selection in Indonesia or the effect of training.

## A separate arithmetic check

For rs3008049, the [lab copy](https://nielsen-lab.github.io/pdfs/papers/nomads.pdf) (PDF p. 9) and [repository copy](https://backend.orbit.dtu.dk/ws/portalfiles/portal/146993375/filestore_5_.pdf) (p. 10) of the same article give p = 0.00043 in the Bajau and 0.06493 in the 300-OB MRI cohort. Their product z = 0.0000279199 rounds to the printed combined value 0.0000279.

For two independent uniform null p-values, Fisher’s test uses the upper tail of a chi-square with four degrees of freedom at −2 log z. This gives **z(1 − log z) = 0.00032069**. Rounding both inputs to five decimal places permits about 0.00031726 to 0.00032412. Multipliers of 2, 25, 26 and 50 give 0.000641, 0.00802, 0.00834 and 0.0160. None recovers the reported adjusted 0.00073. These are sensitivity calculations. The exact procedure and appropriate family after screening remain unresolved.

All four calculations stay below 0.05. A combined test can reject when only the discovery sample carries signal. Selection of the locus also complicates the uniform-null assumption. I keep the later UK data separate.

## Reproduce

Run from this directory with curl, uv and Lean via elan. The compressed aggregate file is about 204 MiB. The script checks both SHA-256 digests, parses Table 1 and the combined inputs, checks Fisher against SciPy, and scans the complete file for missing or duplicate matches. No individual records are needed.

```sh
set -eu
d=$(mktemp -d)
curl -fLsS --retry 5 --retry-all-errors https://nielsen-lab.github.io/pdfs/papers/nomads.pdf -o "$d/nomads.pdf"
curl -fLsS --retry 5 --retry-all-errors https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90016001-GCST90017000/GCST90016667/harmonised/34128465-GCST90016667-EFO_0004324-Build37.f.tsv.gz -o "$d/spleen.gz"
uv run --python 3.13 --with pymupdf==1.28.2 --with scipy==1.18.1 python bajau.py "$d/nomads.pdf" "$d/spleen.gz" > "$d/result"
diff -u bajau.txt "$d/result"
uv run --python 3.13 --with pymupdf==1.28.2 --with scipy==1.18.1 python -m unittest test_bajau
lean +leanprover/lean4:v4.36.0 Bajau.lean
```

[Bajau.family](Bajau.lean) checks only the integer threshold implication. Given the outward-rounded Fisher bounds in billionths, multiplying by up to 154 stays below 0.05 and multiplying by at least 158 exceeds it. The [numerical code](bajau.py) and [tests](test_bajau.py) supply the inputs. Lean establishes neither the logarithm bounds nor the sampling assumptions.
