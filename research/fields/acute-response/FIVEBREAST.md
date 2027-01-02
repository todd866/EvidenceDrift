# Which controls produced the breast cancer AUC?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FFIVEBREAST.md). Please use public evidence only.

[Shimomura et al.](https://doi.org/10.1111/cas.12880) report a test AUC of **0.971** and describe comparing breast cancer with non-cancer controls. Table 3 lists the 54 benign breast samples separately from 1,343 non-cancer controls. Applying the printed five-marker score to [GSE73002](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE73002) gives three different answers.

| Test cancers held fixed | Comparators | AUC |
|---|---:|---:|
| 1,205 | 1,343 non-cancer controls | 0.98365 |
| 1,205 | 54 benign breast samples | 0.64764 |
| 1,205 | All 1,397 together | 0.97066 |

The third result rounds to the published value. It is a candidate explanation. We cannot infer the original ROC inputs from a numerical match. The first result actually exceeds the published AUC. The authors explicitly discuss poor discrimination of benign breast disease and position the index as an initial screening tool.

## The threshold and ranking checks give different answers

We used the Table 2 coefficients and classified scores at or above zero as positive. One of 1,206 test cancers lacks a required marker. We excluded that record from the direct replay. The printed coefficients give 1,169 positives among 1,205 complete test cancers, 212 among 1,343 controls and 49 among 54 benign samples. The paper gives 1,173, 230 and 49 respectively. Its reported specificity of 82.9% agrees with 1,113/1,343 and its accuracy of 89.7% agrees with (1,173 + 1,113)/2,549.

**The count differences are compatible with rounding.** We searched for coefficients within 0.005 of each printed value, including the intercept. The replay verifies two example vectors directly. One gives 1,172 positives among complete test cancers and the other 1,173, covering either outcome for the missing record. Both give 230 positive controls, 49 positive benign samples and 65 of 74 original training cancers. These constructed examples establish feasibility only.

**The controls-only AUC difference survives rounding.** For each cancer–control pair, the intercept cancels. Even if all five weights move against that particular pair, its score difference can change by at most 0.005 times the sum of absolute marker differences. Count only pairs guaranteed to stay positive for a lower bound. For an upper bound include every pair that could tie or win. Give the missing case every loss or every win respectively. The resulting conservative interval is **0.98175 to 0.98462**. This is a deterministic bound for the deposited values and ordinary empirical AUC. Different processing, samples or ROC estimation could change it.

## Does the failure of the later model recur?

On [the same 74 cancers missed by miRBiT](BREASTCOLD.md), the original printed score calls **64 positive**. Those 74 contributed to development of the original score, so this is an in-sample check. It demonstrates that the molecular measurements support a different ordering. It cannot establish superiority on new patients.

Among 1,204 test cancers with scores from both models, 1,164 were called positive by both, 35 by miRBiT alone, four by the original index alone and one by neither. Among the 54 benign samples, the original index called 49 positive and miRBiT called all 54 positive. The later model's target was pan-cancer. Neither comparison measures prospective screening benefit.

[Replay](fivebreast.py) takes the four pinned inputs from [the source-cohort check](BREASTCOLD.md), including the [GPL18941 annotation](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL18941&targ=self&form=text&view=full). The 1,205 complete original test cases and 1,205 miRBiT test cases differ by one record in each direction. AUC gives half credit for ties.
