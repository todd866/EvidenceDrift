# What do nine cancer scores have in common?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCROSSCANCER.md). Please use public evidence only.

Every one of the **72 directed transfers** between different cancer types in [GSE106817](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE106817) yielded AUC above 0.93. Train a linear score to recognise one cancer against general non-cancer samples, then use it to rank a different cancer against held-out general controls. The range was 0.935–0.980.

A common direction dominates the fitted scores. Across five training folds, the largest eigenvalue of the Gram matrix of nine unit weight vectors accounts for 81.5–82.3% of its trace. This measures alignment of the fitted directions in the deposited assay coordinates. It does not measure the intrinsic dimension of cancer.

## What if we remove that direction?

For each target cancer we estimated a shared direction by summing the unit weight vectors for the other eight cancers. We projected the target weight vector orthogonally off that sum. This uses other cancer labels during training and was devised after seeing the transfer results. No new assay measurements were added.

| Target cancer | Original vs general controls | Residual vs general controls | Original vs other cancers | Residual vs other cancers |
|---|---:|---:|---:|---:|
| Breast | 0.962 | 0.864 | 0.564 | 0.973 |
| Colorectal | 0.974 | 0.978 | 0.740 | 0.909 |
| Oesophageal | 0.970 | 0.911 | 0.606 | 0.835 |
| Gastric | 0.979 | 0.882 | 0.710 | 0.882 |
| Liver | 0.956 | 0.921 | 0.446 | 0.797 |
| Lung | 0.981 | 0.434 | 0.726 | 0.837 |
| Ovarian | 0.951 | 0.774 | 0.419 | 0.824 |
| Pancreatic | 0.959 | 0.409 | 0.445 | 0.744 |
| Sarcoma | 0.961 | 0.961 | 0.640 | 0.744 |

The same change improved the ranking against other cancers in all nine tasks. For lung and pancreatic cancer, discrimination against general controls fell below chance in the original orientation. Scores were not flipped after testing.

Against the 29 benign ovarian samples, the ovarian score went from 0.405 to **0.718**. These samples never entered fitting, but the [earlier audit](SERUMSPLIT.md) had already exposed the poor performance. This is a hypothesis for independent testing. No threshold or treatment benefit was established.

## Why the comparison matters

A shared direction could reflect a general cancer response, specimen collection, storage, batch, or several together. All models share the same reference group, which can itself align the weights. [Yokoi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6192980/) report different collection and storage histories. Grouping by array description cannot distinguish a cancer signature from a source signature when each disease is concentrated in a different source. Removing a shared direction can also isolate disease-specific technical differences.

[NumPy analysis](crosscancer.py) reads the [pinned compressed matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE106nnn/GSE106817/matrix/GSE106817_series_matrix.txt.gz). The 1,179 cancer samples span nine labels with 81–320 samples each. The general group contains 2,759 profiles. The 13 OV_others and 66 borderline samples were excluded. The code assigns whole description prefixes to five folds with seed 106817. Each weight is the difference of training means divided by the average within-class variance, replacing zero denominators with one. AUC pools within-fold pair counts with half credit for ties. The other-cancer comparison uses all held-out cases of the other eight types, so larger groups contribute more pairs. These tasks share records and are not independent replications.

A separate [two-score audit](FOURCODES.md) asks how much ranking information disappears when continuous measurements become binary calls.
