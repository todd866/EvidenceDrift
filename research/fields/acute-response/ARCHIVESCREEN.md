# Which papers need a check for reused serum profiles?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FARCHIVESCREEN.md). Please use public evidence only.

A [Europe PMC query for GSE211692](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=GSE211692&format=json&pageSize=250) on 2 January 2027 returned 24 records. We examined the bodies of the 22 marked open access. Of those, 21 contained the exact accession and 13 also mentioned at least one of [eight series with documented molecular overlap](PANLINK.md).

**Thirteen is a count of papers to examine. It is not a count of failed validations.** A paper can legitimately pool series, discuss previous research or test a model trained elsewhere. The eight comparators were chosen during earlier investigations. One other series with overlap, GSE73002, falls outside that screen. A publication using only that series alongside GSE211692 would be missed.

## How the 13 papers use the archive

| Paper | What needs checking |
|---|---|
| [PMC13109054](https://pmc.ncbi.nlm.nih.gov/articles/PMC13109054/) | [miRBiT](MIRBIT.md) supplies accession-level training and test predictions, enabling direct comparison. |
| [PMC13286781](https://pmc.ncbi.nlm.nih.gov/articles/PMC13286781/) | [Glioma validation](HISTOLOGY.md) combines profile reuse and a wider tumour definition. |
| [PMC13299059](https://pmc.ncbi.nlm.nih.gov/articles/PMC13299059/) | [Ovarian validation](PANLINK.md) admits a lower bound on reuse from stage counts. |
| [PMC11031599](https://pmc.ncbi.nlm.nih.gov/articles/PMC11031599/) and [PMC11224052](https://pmc.ncbi.nlm.nih.gov/articles/PMC11224052/) | Both describe duplicate removal and use GSE211692 for external validation. The removal method and retained profiles need checking. |
| [PMC12578308](https://pmc.ncbi.nlm.nih.gov/articles/PMC12578308/) | Reports removal of duplicates between validation and original data. Check also for repetition within the combined source pool. |
| [PMC13743256](https://pmc.ncbi.nlm.nih.gov/articles/PMC13743256/) | Explicitly limits the interpretation of GSE211692 because it informed algorithm selection. The primary development series is GSE188232. |
| [PMC10753537](https://pmc.ncbi.nlm.nih.gov/articles/PMC10753537/) | Discovery used GSE108153. The issue to check is dependence among validation sets. |
| [PMC12885918](https://pmc.ncbi.nlm.nih.gov/articles/PMC12885918/) and [PMC11995330](https://pmc.ncbi.nlm.nih.gov/articles/PMC11995330/) | Multiple public cohorts contribute to analysis. Trace feature selection and allocation before inferring test leakage. |
| [PMC13129089](https://pmc.ncbi.nlm.nih.gov/articles/PMC13129089/) | Reports a separate clinical validation cohort of 50. Reuse among public series would not by itself invalidate that experiment. |
| [PMC11133711](https://pmc.ncbi.nlm.nih.gov/articles/PMC11133711/) and [PMC13381519](https://pmc.ncbi.nlm.nih.gov/articles/PMC13381519/) | The accessions occur in cohort tables. Model-specific roles remain unresolved. |

## Search boundary

The eight other exact body hits were PMC13632217, PMC13208496, PMC12006049, PMC11840149, PMC12046919, PMC10894035, PMC13546767 and PMC11496983. The source article PMC9825310 did not contain the exact term in its body. PMC12081678 and PMC11696521 were outside the open-access screen.

We used the version 1 JATS body from the PMC open archive, including tables and excluding the bibliography. We searched case-sensitive accession strings and reviewed surrounding passages. The query is live and may change. This targeted case finding cannot estimate prevalence in oncology.
