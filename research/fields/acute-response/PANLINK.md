# Eight cancer studies inside a later validation archive

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPANLINK.md). Please use public evidence only.

**10,763 of 11,071 distinct assay keys** from the [eight binary comparisons](EIGHT.md) have a matching molecular profile in [GSE211692](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE211692). The archive is useful for pooling. An external test against these earlier datasets needs explicit separation of the measurements used on each side.

## An ovarian validation claim

[Cai et al. (2026)](https://doi.org/10.3390/ijms27125629) describe an independent external serum cohort and use performance there to help choose XGBoost. We examined the serum analysis only. Section 4.1.2 specifies 110 early-stage ovarian cases from GSE106817 and 168 from GSE211692 for validation. We reconstructed the positive cohorts from the deposited stage and disease annotations.

* The 110 stage I–II records labelled Ovarian Cancer reproduce the reported split of 80 and 30, all three age means and all three standard deviations to one decimal.
* All 168 external stage I–II ovarian records reproduce the reported split of 131 and 37, both stage-specific age means and all three standard deviations. The pooled mean is 53.7 years versus 53.8 reported. We cannot certify exact row membership without the authors' manifest.

Every one of the 168 external profiles links to a record in GSE106817. Their earlier annotations are:

| Earlier label | Profiles |
|---|---:|
| Ovarian Cancer, stage I–II |107|
| Borderline Ovarian Tumor |58|
| OV_others |3|

Thus 107 of 110 reconstructed discovery cases reappear. The original 310 records were split into 217 training and 93 internal validation records. Even putting every possible shared case into the smaller split first leaves **at least 14 training cases** in external validation. No assumption about stratification is needed.

The paper also counts 333 ovarian cases before filtering, consistent with including 13 OV_others alongside 320 Ovarian Cancer records. Allow all 11 stage I–II OV_others as candidates. Two also link to the external group, while the third external OV_others match carried stage 3C earlier. Now 109 of 121 eligible records link. Any selection of 110 from this broader pool must contain at least 98 links, leaving **at least five** in training under the same split. [Lean checks the counting bounds](OvarianOverlap.lean). They assume the published counts and the deposited early-stage rules.

These are lower bounds on shared measurements. They do not establish the actual training split, whether the 200 selected controls overlap, or the change in model performance. The 58 borderline labels raise a separate question about which disease the validation score detects. A row manifest, explicit histology reconciliation and evaluation on new specimens would resolve different parts of this problem.

## How widespread is reuse?

The table covers the [previously defined groups](EIGHT.md), independently of which studies call the archive external. Counts show earlier entries with verified matches anywhere in the later archive. A match need not retain the earlier disease label.

| Earlier series | Target matches / selected | Comparator matches / selected |
|---|---:|---:|
| Ovarian |315/320|2,637/2,759|
| Bladder |390/392|96/100|
| Liver |305/305|948/959|
| Lung |1,548/1,566|2,154/2,178|
| Esophageal |566/566|4,728/4,965|
| Gastric |1,415/1,417|1,416/1,417|
| Prostate |807/809|230/241|
| Glioma |170/170|157/157|

Rows share keys. Across the eight comparisons, 10,777 distinct keys recur and 10,763 pass the molecular screen in at least one comparison. The latter comprise 5,516 target keys and 5,247 comparator keys. A key is an SH code plus cell position, not an independently verified donor. The 168-case crosswalk above additionally searches the other ovarian labels outside these binary groups.

We matched on keys then checked 2,550 aligned markers, allowing at most 25 differences exceeding 0.000501. Shifting the later profiles by one position separately within each series and class yielded zero matches among 17,907 comparisons. This checks gross matching errors and is not a population false-match estimate. The parent archive explicitly pools many diseases. Reuse in a public collection is legitimate. The concern is how subsequent analyses establish independence.

[Profile check](panlink.py) uses the eight compressed series matrices in [this order](EIGHT.md), followed by the GSE211692 series matrix, its [processed file](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE211nnn/GSE211692/suppl/GSE211692_processed_data_matrix.txt.gz) and the [platform annotation](FOURCODES.md). It checks the adjacent eight.py and input hashes. [Age check](ages.py) takes only GSE106817 and GSE211692 series matrices. See also the [glioma label audit](HISTOLOGY.md).
