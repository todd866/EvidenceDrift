# Four filename characters classified 3,905 of 3,924 lung samples

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLAYOUT.md). Please use public evidence only.

In [GSE137140](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE137140), a rule reading only a fragment of the supplementary filename classified 99.52% of records as control, preoperative or postoperative. It got 14 wrong and abstained on five. No molecular measurements, sample titles or GEO accession numbers entered the rule.

**This changes the interpretation of our [postoperative bound](SURGERY.md).** The measured score drop survives unknown patient pairings under the stated weight assumptions. The data also permit an explanation in which a systematic difference between processing groups accounts for the whole drop. Whether those groups actually introduced such a difference is unknown.

## Predict the label from the layout

In each filename take the seven-character SH code preceding the Cell number. Hold out every record with that entire code together. Among the remaining samples with the same first k characters, choose the most frequent label. Count ties and unseen prefixes as errors. Each study supplies its own labels. Prefix lengths were explored after inspecting the files. This tests how samples were organized within the archive and says nothing about prediction in a new laboratory.

| Series | Categories | Largest category | k=3 | k=4 | k=5 | k=5 balanced accuracy |
|---|---:|---:|---:|---:|---:|---:|
| [Ovarian](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE106817) |13|68.2%|68.2%|82.1%|94.4%|71.3%|
| [Bladder](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE113486) |14|40.3%|44.3%|74.6%|87.3%|82.6%|
| [Liver](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE113740) |21|18.9%|49.9%|69.0%|86.6%|69.7%|
| Lung |3|55.5%|68.5%|99.5%|99.1%|98.7%|

Balanced accuracy averages class recalls. The liver categories include title-based control subgroups and a catch-all category. These [overlapping series](SERUMLINKS.md) do not constitute four independent replications. The filename codes are observed identifiers. Their physical interpretation as particular lots, assay dates or instruments is unverified. There is no evidence here that the published predictors read filenames.

## What can the measurements resolve?

All 1,192 full lung codes were confined to one category each. Even after shortening to five characters, all 86 prefixes remained pure (57 control, 26 preoperative, 3 postoperative). Shorten to four and just one of 21 groups mixes labels. It contains 14 preoperative and 189 control samples. Neither of the two postoperative prefixes contains a preoperative sample.

That one mixed group gives a useful check. Using the [four markers](https://doi.org/10.1038/s41598-024-73783-0) with equal signed weights, preoperative samples outranked controls in **2,646 of 2,646** within-group comparisons. A constant shift shared by that whole four-character group cannot explain this separation. The finer five-character groups remain completely separated by label. This small, selected contrast is neither a new validation set nor a replay of the fitted model.

## Why adding more probes cannot fix this design by itself

Suppose a measurement vector is a sum of a class effect and an unrestricted prefix effect, plus noise. When each prefix determines class, add any vector to the class effect and subtract it from the corresponding prefix effects. Every fitted observation stays identical. This works simultaneously for every measured coordinate. The ambiguity concerns the decomposition, even if the observations are exact.

[Lean 4.36](LayoutAlias.lean) checks the coordinate identity for integer-valued effects and proves that a mixed group refutes perfect label decoding at that resolution. The [Python audit](layout.py) checks the actual group structure separately. Neither establishes that a technical effect exists. To distinguish a processing explanation from a biological one, re-assay paired aliquots with preoperative, postoperative and control samples interleaved across documented batches and blinded to the laboratory.

The script takes compressed series matrices in table order and checks their hashes. The separate molecular comparison uses the adjacent cone.py. Only aggregates are emitted.
