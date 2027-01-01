# Does the same stretch of DNA predict forehead shape and heel density?

> **Working analysis · open for review.** AI-assisted comparison of public association summaries and aggregate reference correlations. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Forehead%20and%20heel%20peaks). Independent regional bone measurements would help interpret the overlap.

For a history in which specialist swimmers influenced the wider population, it matters whether a change in the limbs could carry a change in the forehead along with it. [Three of four selected forehead markers](VAULTBRIDGE.md) also predicted an ultrasound estimate of heel bone density. The surrounding DNA shows why counting those three together obscures important differences.

**On chromosome 9 every forehead hit also passes the heel threshold, yet the strongest heel signal in the wider neighbourhood barely tracks the strongest forehead signal.** Those observations fit together if several influences on the heel occur close to one another. The data also allow other explanations, including differences in how the two samples track unmeasured variants.

## How a boundary changes the answer

I started at rs2417867 and expanded a window equally in both directions. Among variants available in both scans, rs10120728 has the smallest forehead p-value once the radius reaches 2,294 bases. It stays there through 250,000. These are the last three changes in the leading heel marker under the primary model. The correlation column uses phased [1000 Genomes Phase 3](https://www.internationalgenome.org/category/phase-3/) reference panels and compares each heel leader with rs10120728.

| Radius where marker takes lead | Heel leader | Heel p | Forehead p | Median r² | Panels with r² ≥ 0.8 |
|---:|---|---:|---:|---:|---:|
| 3,769 | rs1958943 | 1.4 × 10⁻¹⁷ | 1.54 × 10⁻⁹ | 0.972 | 23/26 |
| 100,259 | rs2095931 | 3.1 × 10⁻¹⁸ | 0.000487 | 0.155 | 0/24 |
| 241,607 | rs2146778 | 5.5 × 10⁻²¹ | 0.804 | 0.00381 | 0/26 |

At a 100,000-base radius, each trait's leader ranks fourth in the other scan. Add 259 bases and a different heel marker wins. At 250,000 the new heel leader ranks 1,646th of 1,907 in the forehead scan, while the forehead leader remains eighth for the heel. Selecting only the strongest heel marker would lose the smaller cluster of overlapping associations. Selecting only that cluster would miss the rest of the heel pattern.

## Four neighbourhoods

I used the forehead segment where the starting marker had its strongest association in the [earlier comparison](VAULTBRIDGE.md). The window extends 250,000 bases on both sides. A hit means p below 5 × 10⁻⁸. The table counts only variants matched across scans, with the primary heel column P.NI.

| Chromosome and starting marker | Segment | Matched | Forehead hits | Heel hits | Both | Median r² between matched leaders |
|---|---:|---:|---:|---:|---:|---:|
| 1 · rs55696509 | 11 | 1,247 | 165 | 299 | 100 | 0.358 |
| 2 · rs970797 | 5 | 1,079 | 1 | 55 | 0 | 0.00375 |
| 9 · rs2417867 | 5 | 1,907 | 11 | 220 | 11 | 0.00381 |
| 12 · rs17101923 | 11 | 1,085 | 32 | 47 | 32 | 0.857 |

The chromosome 2 example is especially useful for interpreting a negative result. The forehead marker has heel p = 0.82. The surrounding interval has 55 heel hits, including rs847147 with heel p = 3.5 × 10⁻¹⁸ and forehead p = 0.495. Calling the entire region forehead-specific would be misleading.

On chromosome 12 the matched leaders are rs67713763 and rs61293802. Their squared correlation reaches 0.8 in 17 of 26 panels. The alternate heel model has three markers tied at the displayed precision. **The strongest forehead marker before matching is rs151174669**, which has no matched heel row. The [replication audit](VAULTMATCH.md) also found no adult replication symbol for that marker in segment 11. The corresponding chromosome 9 lead failed the regional replication check too.

## What survives changing the rules?

* Requiring heel imputation INFO of at least 0.95 leaves the four counts of joint hits unchanged. Substituting the alternate heel column P.I also gives the same four counts at the original threshold.
* At p below 10⁻¹² in both scans, chromosome 1 has zero joint hits among 38 forehead hits, chromosome 12 has 26 of 26 and the other two have no qualifying forehead hits. These are correlated markers. Many could represent the same underlying effect.
* Nine qualifying forehead hits on chromosome 1 and five on 12 lack a heel match. Assign any heel status to those omitted hits. The possible fractions at the original threshold are 100–109 out of 174 and 32–37 out of 37 respectively. The ranges cannot overlap. This bound covers the extracted single-base variants with rs identifiers. It says nothing about untyped variants.

## Historical interpretation and limits

A reconstruction should allow shared influences on the limbs and forehead, local influences on either, and several nearby signals acting together. The relative importance of those possibilities can change with the variants carried by a community. Reference correlations quantify how reliably one marker tracks another in a sample. They provide no measurement of the community's anatomy, diet or swimming history.

This is an exploratory comparison of selected regions. The [vault study](https://www.nature.com/articles/s41467-023-43237-8) measured outer head shape in children. The [heel study](https://doi.org/10.1038/s41588-018-0302-x) used UK Biobank, which also supplied the earlier craniofacial screen. The two heel columns use the same participants. The vault probabilities are unsigned. Neither the direction of change in bone over the eye nor a shared causal variant can be inferred from these rankings. Establishing shared causation would require resolving multiple signals with correlations appropriate to each study. A link to [impact resistance](BROWFRAME.md) would still need actual bone geometry.

## Reproduction

Run `sh research/fields/face/replay_vaultpeaks.sh`. The [replay](replay_vaultpeaks.sh) fetches public summary data including the [heel file](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST006001-GCST007000/GCST006979/), about 456 MiB. The [script](vaultpeaks.py) obtains the starting positions from the [preprint workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC12776260.2/media-1.xlsx), reads [segment 5](https://www.ebi.ac.uk/gwas/studies/GCST90270331) and [segment 11](https://www.ebi.ac.uk/gwas/studies/GCST90270337), and sets inclusive windows on GRCh38. It requires a unique forward-strand round trip through GRCh37, exact marker and position and an unordered allele match. Peak rankings are restricted to the shared records. Reference calls stay in memory and panels with constant markers drop out of correlations.

The [results](vaultpeaks.txt) give rank intervals for ties and use 2 for P.NI and 3 for P.I. The [tests](test_vaultpeaks.py) check radius changes, ties, totals and missing markers. [Lean](VaultPeaks.lean) checks conditional count bounds and window arithmetic. It does not certify the genetic measurements.
