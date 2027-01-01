# How often did the three breast cancer tests of interest to Ireland disagree?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOPTIMATHREE.md). Please use public evidence only.

Ireland’s [rapid health technology assessment, section 4.4](https://www.hiqa.ie/sites/default/files/2023-02/HTA%20of%20GEP%20tests%20to%20guide%20treatment%20in%20early%20breast%20cancer_Full%20report.pdf#page=150) discusses three gene expression tests in OPTIMA prelim and says further results for the three together were unavailable. We can recover a range from the published pairwise comparisons. **Between 103 and 108 of 302 tumours (34.1% to 35.8%)** had observed calls on both sides of the binary risk threshold among Oncotype DX, Prosigna and MammaPrint, under the assumptions below.

## How the larger number travelled

The [trial report](https://www.ncbi.nlm.nih.gov/books/NBK343765/) describes 183 discordant tumours. The [journal abstract](https://pubmed.ncbi.nlm.nih.gov/27130929/) gives 60.6%. [Our five-test count](OPTIMACOUNT.md) distinguishes failure to obtain five matching calls from observed conflict. It finds 143 or 144 mixed tumours under the stated binary reading.

A [clinical review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10307886/) and a [later assay study](https://doi.org/10.1038/s41467-024-55583-2) both repeat 60.6% as disagreement. These are uses of one comparison. The Irish assessment attributes the percentage to six tests. The [source paper, Tables 3 to 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5939629/) compares five risk calls. MammaTyper appears in the separate subtype analysis. The assessment distinguishes the wider comparison from its three tests of interest. It does not claim that the three alone disagreed in 60.6%.

## Reconstructing the three-test comparison

Oncotype DX, Prosigna and MammaPrint had 54, 103 and 115 high calls, with 1, 3 and 4 missing respectively. We assumed ordinary unweighted Cohen kappa on each pair’s available observations, binary high versus low/intermediate, with rounding to the nearest hundredth including ties. Different missing-data conventions could change the result.

| Pair | Published kappa | Possible conflicting pairs |
|---|---:|---:|
| Oncotype DX and Prosigna | 0.44 | 66–67 |
| Oncotype DX and MammaPrint | 0.40 | 75–77 |
| Prosigna and MammaPrint | 0.53 | 64–65 |

Across all tumours this gives 205 to 209 pair disagreements. With three observed binary calls, a split generates exactly two pair disagreements. With one call missing, a split generates one. There are eight missing calls in total. So the count of tumours with observed conflict is at least the ceiling of 205/2 and at most the floor of (209 + 8)/2.

The [checker](optimathree.py) enumerates the possible two-way tables using exact fractions. An integer model over all 27 joint patterns attains both endpoints and checks the resulting kappas from the cell counts. These bounds use only the three marginal distributions and their rounded kappas. They are neither confidence intervals nor reconstructions of patient records. More detailed cross-tabs could narrow them.

The choice of assays and the handling of missing results both change the question. No estimate here identifies which assay is right, the number of chemotherapy decisions changed or whether a recommendation depended on this figure. The assessment also considers outcome studies and other evidence.
