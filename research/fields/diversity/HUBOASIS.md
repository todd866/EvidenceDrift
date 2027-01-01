# How much does one family influence the Gulf gateway comparison?

> **Working reanalysis · open for review.** AI-assisted comparison of two published datasets. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Oasis%20groups). The key missing measurement is an allele-sharing estimate for each source subgroup with its sampling uncertainty.

[How reliable are the rankings near the ancestry cutoff?](HUBERROR.md)

**The two people representing Kashkarchi were relatives. Their group alone contributes more than the entire net advantage of the upland model when we use direct distances.** Removing that one group reverses the result. With [eight-direction travel on a grid](HUBCONTRAST.md) the inland advantage survives its removal. Both comparisons depend on how we handle age.

This matters because we are using a much later distribution of ancestry to investigate a possible population hub around 70,000–45,000 years ago. A burial place can record where family members ended up after many generations of movement. Even a reliable ancestry measurement there leaves the location of their distant ancestors uncertain.

## Following the samples back to the source

We matched all 22 selected records by master ID in [Vallini et al., Supplementary Data 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx) to the genetic classifications in [Narasimhan et al., supplement](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/2019_Science_NarasimhanPatterson_CentralSouthAsia_Supplement.pdf). BMAC refers to the Bactria–Margiana Archaeological Complex. The genetic categories below describe how the source study grouped its samples. They cannot establish where any individual grew up.

| Later group | Selected / described | What the 2019 study reports | Pages |
|---|---:|---|---|
| DashtiKozy | 3/3 | All three intermediate between steppe and BMAC clusters | 72–73 |
| Dzharkutan (Jarkutan) | 8/10 | Six of eight main BMAC and both with elevated Central Steppe ancestry | 128–129 |
| Kashkarchi | 2/2 | Central Steppe cluster, a second- or third-degree relative pair, both dated by context | 78–80 |
| SappaliTepe | 9/14 | Seven of eleven main BMAC, both with additional Anatolian farmer affinity, zero of one with elevated Central Steppe ancestry | 130–132 |

These counts describe membership. The later study measures a corrected allele-sharing statistic, KB, for the pooled group. Its [ancestry correction](HUBPROXY.md) may absorb some later movement. We cannot recover the corrected scores of the separate subsets from a pooled estimate. A kin pair also enters our baseline regression comparison as **one** held-out observation. Its influence comes from its location and score, with no extra weight for having two people.

## Where the prediction difference comes from

We fitted the same upland distance and log age regression to the 50 ancient groups for which opening Hormuz changes no distance. All four other groups were held out. The table gives the change in squared prediction error from allowing the nearer of the two departure points, multiplied by one million. Positive means the upland-only prediction was closer.

| Group | Direct | Grid |
|---|---:|---:|
| DashtiKozy | +0.282 | +3.662 |
| Dzharkutan | +0.403 | +1.767 |
| Kashkarchi | +1.972 | +7.153 |
| SappaliTepe | −0.912 | −3.055 |
| **Sum** | **+1.745** | **+9.528** |
| Without Kashkarchi | −0.227 | +2.375 |

The two oasis sites together favour adding Hormuz under both metrics, although they disagree individually. Weighting all four errors by the number of people gives a slight advantage to two gateways for direct distances. Those counts are poor measures of precision where relatives and heterogeneous groups are present. We have no independent basis for dropping Kashkarchi.

How much would a later influence have to move KB to matter? Holding membership, ages and fitted predictions fixed, lowering the four KB values together by .001673 ties the direct comparison. Moving Kashkarchi alone requires a decrease of .004827. These are sensitivity thresholds. We have no estimate here of the direction or size of the effect of later movement.

## A check that favours the inland account

Ignoring age reverses the four-group result for both distance measures. We evaluated age adjustment separately on the 50 training groups, withholding one occupied geographical block at a time. With direct distances and 10° blocks the prediction errors (root mean squared KB) were .00412 for linear age, .00458 for log age and .00497 for no age term. Linear age also led at 5° and 15° and for all three grid comparisons.

For each distance measure both age-adjusted models favour the upland point on the four held-out groups in **all 46 regional refits** across the three block sizes. These overlapping fits reuse the same four outcomes. They show stability to changes in the training data. The test sample still consists of four later sites. The anchors were chosen in earlier work using overlapping data. This is a check on our proposed route comparison, separate from [the original geographic analysis](https://doi.org/10.1038/s41467-024-46161-7).

## Reproduce

Run `sh replay_huboasis.sh` with curl, uv and elan. The [script](replay_huboasis.sh) downloads the workbook, relief and source supplement temporarily. [Python](huboasis.py) checks source membership and computes the [reported values](huboasis.txt). [Tests](test_huboasis.py) verify the joins, direction and tie. [Lean](HubOasis.lean) checks the rounded direct-distance sign reversal and the change in loss when a fixed prediction residual shifts. It assumes the numerical inputs and cannot validate the source labels.
