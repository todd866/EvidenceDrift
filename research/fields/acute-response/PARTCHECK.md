# What did the error bars in these cancer tables measure?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPARTCHECK.md). Please use public evidence only.

[Yao et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5527481/) describe two RNA measurements in 102 people with liver cancer. The same patients are grouped 13 ways. Both columns say mean ± SD. **The averages agree across all 13 groupings. The spread of the measurements cannot agree under the printed label.** Interpreting those values as standard errors removes every detected spread conflict.

This matters to anyone reusing these numbers. A standard deviation describes variation among patients. A standard error describes uncertainty in a mean. For 87 patients an ordinary standard error of 0.092 would imply an SD near 0.858. Feeding 0.092 into a model as patient variation makes those people look far more alike than that interpretation permits.

## Two checks on the label

For each RNA, 13 groupings give 78 ways to compare two reconstructions of the same cohort. With reported values treated as sample SDs, 75 of 78 comparisons fail for ZKSCAN1 and all 78 fail for circZKSCAN1. Allowing a full last digit of rounding still gives 70 and 77 failures. With ordinary standard errors both counts fall to zero.

The authors report using Student's t-test. We also checked Welch's test as an alternative. Six of the 26 printed comparisons have P below 0.05.

| Interpretation of ± | Two-sided test | P below 0.05 | Disagreements with published side of 0.05 |
|---|---|---:|---:|
| SD | Equal variance | 20 | 14 |
| SD | Welch | 19 | 13 |
| Standard error | Equal variance | 5 | 3 |
| Standard error | Welch | 6 | 0 |

For standard errors the equal-variance test comes within 0.01 of 19 reported P values and Welch within 0.01 of 10. Taking the closer test after seeing each result gives 26 of 26, against 4 of 26 for SD. We count a value below a printed upper bound as matching that bound. Choosing a test afterwards is exploratory. The significance decisions alone do not identify the exact method. The evidence favours a labelling problem. It does not show that the authors claimed 20 significant results.

## How common was the discrepancy in the accessible tables?

We started with [Tan et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6497823/), references 8–31. Fifteen of 24 had PMC identifiers in Europe PMC. We retrieved 12 full texts and found seven with machine-readable subgroup means and spreads suitable for this check. The previous [Zhao finding](ZHAOCUT.md) motivated this selection. The other six provide comparisons. This convenience sample cannot estimate a field-wide rate.

| Paper and measurement | Complete groupings | Pairs | Mean conflicts | Spread conflicts as sample SD |
|---|---:|---:|---:|---:|
| [Zhao](https://pmc.ncbi.nlm.nih.gov/articles/PMC6817246/), tissue | 10 | 45 | 21 | 23 |
| Zhao, plasma | 8 | 28 | 23 | 9 |
| [Li](https://pmc.ncbi.nlm.nih.gov/articles/PMC5266807/), gastric | 9 | 36 | 0 | 15 |
| [Yao](https://pmc.ncbi.nlm.nih.gov/articles/PMC5527481/), linear RNA | 13 | 78 | 0 | 75 |
| Yao, circular RNA | 13 | 78 | 0 | 78 |
| [Huang](https://pmc.ncbi.nlm.nih.gov/articles/PMC5603500/), tissue | 7 | 21 | 0 | 0 |
| Huang, plasma | 7 | 21 | 2 | 7 |
| [Sun](https://pmc.ncbi.nlm.nih.gov/articles/PMC13078270/), tissue | 8 | 28 | 0 | 0 |
| Sun, plasma | 7 | 21 | 0 | 6 |
| [Wang](https://pmc.ncbi.nlm.nih.gov/articles/PMC6817158/), colorectal | 9 | 36 | 8 | 8 |
| [Fu](https://pmc.ncbi.nlm.nih.gov/articles/PMC5601662/), liver | 11 | 55 | 0 | 0 |

Wang's TNM grouping gives a mean of 0.37576 against 0.35441–0.35512 for the other eight groupings. All eight mean conflicts involve that one grouping. Li's printed spread of 01.8 was retained as written. Sun's plasma age counts sum to 845 in the HTML and fail the 45-person inclusion check. Huang's two plasma mean conflicts disappear with a full last digit of rounding. A zero means the checks did not rule out compatibility.

## What the checker tests

The [checker](partcheck.py) pins extracted numeric groups by digest. It takes the cohort size and measurement column as fixed and includes groupings whose counts sum to the cohort size. This assumes unweighted, mutually exclusive and exhaustive groups on one scale. Equal counts alone cannot verify membership.

For a fixed centre c, each grouping must yield the same sum of squared distances from c. A group of size n with mean m and sample SD s contributes (n−1)s² + n(m−c)². For ordinary standard errors replace the first term with n(n−1)s². We use the first grouping's weighted mean as a common centre and bound every term with rational intervals, allowing half a last digit at the coarser of cell and column precision. Disjoint intervals exclude a common total. Overlap does not prove the individual records exist.

For each measurement the code prints counts for means, sample SD, population SD and standard error. Each pair of counts gives incompatible comparisons and the minimum number of groupings to set aside to obtain a common interval for that quantity. The final list doubles the rounding allowance. Conflicts share inputs. They cannot be counted as independent errors, attributed to intent or extrapolated to patient outcomes.
