# Different accession numbers, same gastric cancer profiles

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FGASTRIC.md). Please use public evidence only.

[Serum-MiR-CanPred, Table 1](https://doi.org/10.1080/15476286.2025.2577433) attributes the gastric counts in two source series to sampling and says “no sample overlap was detected.” We can reproduce that result by comparing accession numbers. **Comparing the arrays gives 1,415 molecular matches across those same series.** This matters because the paper combines them before splitting the data for model development and testing.

## What the check sees

The authors’ [overlap script at d45a78f](https://github.com/naisarg14/cancer-miRNA/blob/d45a78f1272ed3333f259e92573b6e878c618076/check_overlap.py#L25-L90) lists both series and intersects sets of GEO accessions. We independently compared the archive at three levels.

* [GSE164174](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE164174) and [GSE211692](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE211692) have zero shared sample accessions.
* Filtering each series to gastric cancer yields exactly the Table 1 counts of 1,417 and 1,418. All 1,417 array codes and cell positions from the smaller group occur in the larger group with the same diagnosis. The keys are unique within each gastric group.
* We compared 2,550 aligned miRNA values per pair using the [earlier audit's tolerance](PANLINK.md). A difference above 0.000501 counts as a discrepancy. As a negative control we shifted the second series by one position after alignment.

| Maximum discrepancies per pair | Matched by array | Shifted |
|---:|---:|---:|
|0|1,000|0|
|1|1,304|0|
|5|1,409|0|
|25|1,415|0|

Two pairs failed the molecular screen despite matching keys. We exclude them. The shifted check tests gross misalignment and does not estimate a population false-match rate.

## What this means for reported performance

The two columns contribute 2,835 of the paper's 2,860 gastric entries. If both columns were included as tabulated, **2,830 of 2,860 entries (99.0%)** belong to matched pairs. A distinct accession measures a database record. It cannot establish that the model saw a new biological example.

Section 2.2 describes a 60/20/20 split. Under independent row assignment at those probabilities, a pair has probability 2 × 0.6 × 0.2 of straddling training and test. That gives about 340 expected training–test pairs among 1,415. **This is a scenario calculation. The actual count is unknown.** A split grouping linked profiles would give zero. The paper's separate external validation requires its own audit.

Section 2.2 directs readers to Supplementary Table 1 for identifiers. The [publisher deposit](https://doi.org/10.6084/m9.figshare.30496781.v1) and [PMC copy](https://pmc-oa-opendata.s3.amazonaws.com/PMC12578308.1/KRNB_A_2577433_SM0683.docx) yielded the same DOCX (SHA-256 dba2bd92d34513bef5f64a220c090d58763091c70888d4fc3e4b2cdf46bc8fbe). Its Table 1 caption concerns feature selection. We could not recover the split assignments there. A manifest mapping accessions to splits would resolve this. Repeating training with linked profiles kept together would measure any change in performance.

[Replay](gastric.py) takes the two compressed series matrices in the order above, the [processed matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE211nnn/GSE211692/suppl/GSE211692_processed_data_matrix.txt.gz), [GPL21263 annotation](FOURCODES.md) and [article XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC12578308.1/PMC12578308.1.xml). All five hashes are checked. This tests deposited profiles. It cannot establish donor identity, how the authors ran their code, intent or a corrected accuracy.
