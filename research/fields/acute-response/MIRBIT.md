# Different accessions, same serum measurements

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMIRBIT.md). Please use public evidence only.

**20,261 of the 25,082 test entries in [miRBiT](https://doi.org/10.1093/bib/bbag189) match a training profile across at least 2,525 of 2,550 markers.** No training accession number occurs in the test table. The two observations are compatible because a deposited measurement can receive a new accession.

The paper reports 490 exclusions for duplicates or labelling problems and describes nine independent test datasets. We used the authors' [supplementary archive](https://pmc-oa-opendata.s3.amazonaws.com/PMC13109054.1/bbag189_supplementary_materials.zip), specifically the individual predictions in ST2 and ST3. This avoids guessing which records survived exclusion. The eight additional validation datasets outside ST3 are beyond this audit.

## What the prediction tables contain

| Test series | Entries | Same assay key as training | Molecular match |
|---|---:|---:|---:|
| GSE106817 |4,046|3,906|3,903|
| GSE113740 |1,817|1,669|1,667|
| GSE113486 |643|615|612|
| GSE137140 |3,924|3,710|3,702|
| GSE122497 |5,531|5,301|5,294|
| GSE164174 |2,934|2,934|2,931|
| GSE112264 |1,591|1,576|1,574|
| GSE139031 |580|578|578|
| GSE73002 |4,016|1,375|0|

We assigned the 329 accessions shared by the liver and bladder series to the liver series, reproducing ST1 counts. We used the gastric accession in ST1 and the results table. The design paragraph instead prints GSE164714. All ST2 accessions map to GSE211692, and all ST3 accessions map to the nine test series.

For each test entry we sought its SH code and cell position in training and compared processed profiles after aligning marker names. The first eight series have 2,550 aligned markers, breast has 2,526. Missing values count as discrepancies. The [earlier rule](PANLINK.md) allows at most 25 absolute differences above 0.000501. Shifting training profiles by one position within each comparison produced no matches. Even allowing **zero** exceptions leaves 11,978 matches, 47.8% of ST3.

The 20,261 matches (80.8% of ST3) refer to **11,799 distinct training keys**. The entire test table has 15,525 distinct keys. These are counts of assay records, not people. ST2 and ST3 predicted the same class for 20,258 of the 20,261 matches. Agreement on essentially the same input does not establish generalization.

## A check on the apparent exception

For GSE73002, the shared keys also agree on the date and time suffixes of the raw filenames. We sorted the 1,375 shared keys by SHA-256 and fetched both raw files for each of the first 12. All 12 pairs were byte-identical after decompression, with 12 distinct contents. Their processed vectors had failed the numerical screen. The combined digest in selection order was `a2c6fe84af5e8120ce7f17dd9b3510140cbf3a7cbcbc28c4b6c0ef158d9ed45a`. We do not extrapolate these 12 checks to the remaining keys.

ST3 calls 544 of 545 breast cancer entries with a shared key positive, compared with 656 of 734 without a key match (99.8% versus 89.4%). This is a descriptive comparison. Sample source, selection and handling may differ. It cannot estimate how much reuse changed accuracy. The key-unmatched records may themselves include unidentified overlap.

The evidence contradicts sample-level independence of the reported test set under the deposited allocation. It does not establish intent or show that the model lacks diagnostic information. A new evaluation needs to separate measurements before feature selection and fitting, then report performance on independently sourced samples.

## Checks

[Table and molecular audit](mitest.py) takes the eight series matrices in [EIGHT order](EIGHT.md), the GSE211692 metadata and [processed matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE211nnn/GSE211692/suppl/GSE211692_processed_data_matrix.txt.gz), [GPL21263 annotation](FOURCODES.md), [GSE73002 matrix](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE73002) and the supplementary ZIP. All inputs are hash checked. The [raw check](spot.py) takes the GSE211692 and GSE73002 metadata matrices followed by that ZIP. [Search scope](ARCHIVESCREEN.md).

[Follow-up](BENIGN.md) checks how many predictions changed when the positive class expanded to include benign disease.

[Source cohort check](BREASTCOLD.md) shows that 74 of 79 missed cancers come from one group with no shared keys. The 10.44 percentage point gap shrinks to 0.42 points within the group where both key statuses occur.
