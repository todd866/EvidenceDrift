# How often does a head shape marker also predict the heel measurement?

> **Working analysis · open for review.** AI-assisted comparison of public association summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cranial%20shape%20and%20heel).

**Eleven of 27 available cranial shape markers also reached genome-wide significance for an ultrasound estimate of heel bone density.** The result extends beyond [EYA4](SKULLHEEL.md) and beyond the forehead. Much of the overlap occurs in regions where many nearby variants also track the heel measurement.

That changes how I would reconstruct a history of specialist swimmers in a wider community. A shift in the frequency of variants carried by a small group might affect several skeletal regions at once. Changes in childhood work could also alter loading at the heel without a parallel change in head shape. The overlap gives a reason to model both processes together. These studies measured neither swimming history nor the reproductive success of swimmers.

## Where the overlap occurs

I looked up every lead from the [30-marker vault study](https://www.nature.com/articles/s41467-023-43237-8) in the [heel study](https://doi.org/10.1038/s41588-018-0302-x). I required the same marker ID, position after genome build conversion and allele pair. Three markers were unavailable. No proxies were substituted.

| Vault leads | Found / sought | Heel P below 5 × 10⁻⁸ | Expected elsewhere | Expected locally |
|---|---:|---:|---:|---:|
| All | 27/30 | 11 | 0.74 | 5.09 |
| Within 1 Mb of a skull density lead | 10/11 | 7 | 0.35 | 3.51 |
| Remaining leads | 17/19 | 4 | 0.39 | 1.58 |
| Strongest shape region replicated | 14/14 | 4 | 0.34 | 2.93 |
| Strongest shape region did not replicate | 13/16 | 7 | 0.40 | 2.16 |

The two splits overlap. Distance uses the [78 published skull density signals](VAULTJOIN.md). A chromosome with no listed signal counts as distant. The near group has a higher observed fraction even if both missing distant leads pass and the missing near lead fails.

The second split is a check on anatomical inference. [Replication here](REPLICATION.md) means the strongest shape region in discovery repeated in UK Biobank. **Heel association was more common among markers whose strongest shape region failed to repeat.** The small counts, masking of forehead images and age differences make this a weak basis for generalization. UK Biobank also contributed the heel results. A heel signal cannot stand in for replication of a local cranial feature.

Three examples illustrate the distinction.

* Near EYA4, rs296418 tracked the heel strongly. Its peak shape region 11 missed replication. Three other regions repeated.
* Near BMP2, rs6054748 passed the heel cutoff and its peak shape region 4 repeated. The nearest listed skull density signal was 3.54 Mb away. Yet 144 of 273 nearby matched variants passed the heel cutoff. The local region offers many possible explanations for the overlap.
* Near ALX1, rs11609649 repeated in its strongest frontal region. Its heel P was 0.34. An effect on head shape need not produce a detectable heel association.

## What the two comparison groups measure

I matched each lead to single-base variants in the same heel dataset by chromosome, minor allele frequency in five percentage point bands, and imputation quality INFO with boundaries at 0.80, 0.95 and 0.99. The distant pool excludes positions within one million bases of any vault lead. The local pool uses the same bands within one million bases of the particular lead, excluding lead positions. Each expected count sums the fraction passing in each lead's pool, giving each lead equal weight.

Dropping each of the 15 represented chromosomes in turn left **3.86 to 6.35 more hits than the local comparison predicted**. These are descriptive comparisons. The distant pool can miss the concentration of skeletal associations near developmental genes. The local pool can count many variants inherited together with the lead. Neither recreates how a variant wins a shape association scan. No assumption of independent variants or formal enrichment P value is needed for the counts.

Using the alternate heel model (P.I) gives 10 genome-wide hits. At 0.05/30 both heel models give 14 hits. The primary column follows the [heel data instructions](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST006001-GCST007000/GCST006979/readme.txt) for P.NI. These tests use association strength. A multivariate shape P value provides no direction for brow projection. The overlap also leaves open whether linked variants or a single shared developmental effect connect the measurements.

## Reproduce

Run `sh research/fields/face/replay_vaultheel.sh` with curl, uv and Lean via elan. The [replay](replay_vaultheel.sh) downloads the [GWAS Catalog heel file](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST006001-GCST007000/GCST006979/), about 455 MiB, unless HEEL_GZ names an absolute path to the original compressed file. [Python](vaultheel.py) verifies the inputs including the [earlier diagram readings](replication.txt) by digest and uses the [coordinate extraction](vaultjoin.py). The [saved report](vaultheel.txt) includes each comparison pool's size and the number passing each cutoff. The [tests](test_vaultheel.py) cover frequency symmetry, matching boundaries and weighting. [Lean](VaultHeel.lean) checks that the two observed orderings survive all assignments of the three missing heel outcomes. It does not verify the studies or establish causation.
