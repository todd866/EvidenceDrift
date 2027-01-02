# Who was on the other side of the ovarian cancer test?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMIRPOOL.md). Please use public evidence only.

A [review published online in November 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12781454/) specifies healthy comparators for pooling. **All four ovarian biomarker pools in [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12781454.1/13048_2025_1836_Fig2_HTML.jpg) include at least one comparison against people with ovarian disease.** Five of eighteen plotted entries come from two such studies. Removing them changes which marker has the largest point estimate in a reconstruction. It does not establish a superior test.

## Which comparisons went in?

* [Kim et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6548168/) supply miR-21 (AUC 0.585) and miR-200c (0.802). The review lists 39 cases and 9 controls. Those are two groups of carcinomas. The actual ROC comparison combines them as 48 cancers versus 10 benign and 10 borderline masses.
* [Meng et al., Figure 2C](https://pmc.ncbi.nlm.nih.gov/articles/PMC4941360/) supply miR-200a, b and c (0.914, 0.815, 0.655). Their [figure](https://pmc-oa-opendata.s3.amazonaws.com/PMC4941360.1/oncotarget-07-16923-g002.jpg) includes 32 healthy participants in panel B. The ROC panel explicitly compares cancer with benign disease. The study enrolled 163 cases and 20 benign comparators. The review lists 32 controls for each ROC.
* [Zhang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8975693/) describe 30 comparators with benign disease or healthy examinations. We retained these two entries because the split was unclear. We also retained the Zuberi estimates in Figure 2B and D, despite finding no matching author label in Table 1. The restricted analysis therefore still has unresolved inputs.

For a fixed case distribution and assay, if a fraction q of controls have benign disease, the AUC is (1−q) times the AUC against healthy controls plus q times the AUC against benign disease. This follows by conditioning the case–control comparison on the control type. It gives no way to recover both components from one mixed estimate. Differences between studies can also reflect assay, stage and sampling. Distinguishing cancer from another mass may be the more relevant clinical task for someone already referred with a mass.

## What changes in the synthesis?

| Marker | Published | Reconstructed | Excluding Kim and Meng | Entries left |
|---|---:|---:|---:|---:|
| miR-21 | 0.81 | 0.813 | 0.864 | 4 |
| miR-200a | 0.86 | 0.862 | 0.824 | 3 |
| miR-200b | 0.84 | 0.843 | 0.857 | 3 |
| miR-200c | 0.79 | 0.787 | 0.838 | 3 |

[Calculation](mirpool.py) uses random effects on the raw AUC scale with restricted maximum likelihood, taking approximate standard errors from 95% interval widths divided by 3.92. The plot and Table 1 were transcribed manually. We used the plotted widths for Song and Talaat because Table 1 gives an asymmetric interval and an upper limit of 1.97 respectively. The authors' exact inputs and estimator remain unverified. DerSimonian–Laird gives the same change of leader. The normal intervals are exploratory and can extend above one.

The new lead is only 0.007. Leave out [Talaat et al.](https://doi.org/10.1186/s43042-022-00342-5) as well and miR-21 falls to 0.819. The pools use different cohorts and share some studies. There is no paired test of superiority here. The review required three studies per pool. After the exclusions, setting aside Zhang would drop both 200a and 200b below that threshold. Setting aside Zuberi would do the same for 200a and 200c.

Two other checks matter for miR-21. [Pan Figure 4B](https://pmc-oa-opendata.s3.amazonaws.com/PMC6210043.1/MOL2-12-1935-g004.jpg) reports 0.740 where the review gives 0.704. Substituting 0.740 while holding the interval width fixed moves the restricted estimate to 0.874. [Mahmoud et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5844633/) report 60 cases and 30 healthy controls. The review reverses those counts. We preserved the printed interval width here too.

## Could the Song result describe one set of patients?

[Song et al., Tables II–IV](https://www.europeanreview.org/wp/wp-content/uploads/1697-1703.pdf#page=3) report 86 cases and 86 controls. Seven different partitions of the same cases each total 86. **None of the seven reproduce the overall miR-21 mean**, even allowing half a last digit on each reported mean. For example, 34 early cases at 1.623 and 52 advanced cases at 2.657 imply 2.248, versus 2.105 overall. Four of seven partitions also fail for miR-26b.

A separate check uses every possible case–control pairing. Assume the notation for mean ± s denotes standard deviation, the same scores underlie Tables II and III, and the ROC is empirical. Use case minus control for miR-21 and control minus case for miR-26b. Each difference D at or below zero contributes at least c² to (c−D)² for positive c. The mean of that square over all pairs equals the sum of the two empirical variances plus the squared gap between c and the mean difference. No assumption about normality or independence of the 7,396 pair comparisons is needed.

| Marker | Cases | Controls | Minimum fraction strictly ordered, rounded down | Published AUC |
|---|---|---|---:|---:|
| miR-21 | 2.105 ± 0.231 | 1.214 ± 0.156 | 0.910 | 0.826 |
| miR-26b | 0.645 ± 0.017 | 1.002 ± 0.023 | 0.993 | 0.753 |

[Lean 4.36.0](MarkerPairs.lean) proves the counting inequality and the two conclusions conditional on the squared-error bounds. The bridge from the paper to those bounds is analytic. In units of 1/2000, the miR-21 mean difference is 1782 ± 2, the SDs at most 463 and 313. With c = 1956 the mean offset is at most 176. For miR-26b use 714 ± 2, SDs at most 35 and 47, and c = 714. Sample variances upper-bound empirical variances. The argument scales to rational scores by clearing denominators. The proof does not verify the transcription or identify which field is wrong. The lower bounds cannot be substituted for measured AUCs.

A [2022 meta-analysis, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9059364/#Tab1) lists Song with 66 true positives and 74 true negatives, each out of 86. These imply 76.7% and 86.0%, versus 76.3% and 85.6% in the same row. Approximate conversion to counts is possible. Neither review establishes patient benefit. No change in clinical guidelines was traced.

Related [audit of thresholds and AUC](OVARIAN.md).
