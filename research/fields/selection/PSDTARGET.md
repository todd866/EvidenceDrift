# How many independent comparisons support the post-stroke model ranking?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FPSDTARGET.md). Please use public evidence only.

The [review](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2025.1629023/full) reports 16 studies in the abstract and 20 in the selection narrative. [Supplementary Table 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12753921.1/Table2.docx) lists 16 reports. [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12753921.1/fpsyt-16-1629023-g002.jpg) contains 41 model rows and an overall heterogeneity test with 40 degrees of freedom.

## An input became the outcome

Four rows attributed to [Song et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9508242/) contribute three tree scores of .90 and a logistic score of .85. The supplement names the Beck Depression Inventory as outcome and lists 385 patients. The primary paper uses depression as a predictor of high versus low suicidal ideation. It screened 385 and modelled 304. Its text describes three boosting methods. I could not trace the fourth logistic score in the main text. Even if recoverable elsewhere, ideation and depression are distinct endpoints.

## The grand total assigned to one algorithm

The review's Results give K-nearest neighbours .80 [.76, .83]. Those numbers match the overall random-effects diamond, including its interval. The only KNN row is Ryu .70 [.56, .80]. [Ryu Table 9](https://www.mdpi.com/2077-0383/11/8/2264) gives .659 and .681 for control versus post-stroke depression under five- and ten-fold cross-validation, and .635 and .674 for improvement versus no improvement. None rounds to .70 at two decimals. The forest plot draws KNN from one source and does not establish a pooled KNN estimate of .80.

## Sensitivity to what gets counted

[Reconstruction](psdtarget.py) transcribes Figure 2 by report and model family. It uses the figure's family assignments because the supplement shifts some Gong labels. The plot labels the horizontal scale COR. A Fisher transformation with variance 1/(N−3) using listed sample sizes and random-effects REML reproduces the four multi-row family point estimates to two decimals and gives an overall .797 [.761, .827]. Overall Q is 1224.93 versus 1205.44 printed. This approximates the published analysis. The review does not specify all settings. Correlation variance is not a validated general sampling variance for cross-validated AUC.

| Analysis | Tree family | Logistic family |
|---|---:|---:|
| All rows | .827 | .786 |
| Remove Song alone | .796 | .783 |
| Average within report and family alone | .807 | .806 |
| Both changes | .784 | .801 |

Within each report and family, average the transformed scores and apply the original report-size variance once. This is a sensitivity analysis with unknown covariance. Equal weighting of reports on the original scale after excluding Song also puts the logistic family ahead (.784 vs .766). No inference of algorithm superiority follows. The original review itself describes performance as comparable and cautions about heterogeneity.

After excluding Song, six reports contribute tree scores and ten contribute logistic-family scores. Only Gong contributes to both of these groups **in this figure**. Other primary studies may have evaluated algorithms the review did not extract. Case mix, prediction horizon and validation procedures can therefore drive an apparent family difference. A defensible comparison would recover paired scores on shared test cases and distinguish timing and endpoints before synthesis. None of these calculations changes the two neural-network rows or establishes a downstream clinical decision.

The [decision analysis](PSDCOST.md) compares thresholds within the higher-scoring neural network report.
