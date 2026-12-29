# Does metformin work better in Taiwan?

A [2017 gastric cancer review](https://www.oncotarget.com/article/16973/text/) says people in Taiwan benefited more from metformin than people anywhere else. Look at what happened when the authors sorted their results by country.

| [Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC5589688.1/oncotarget-08-55622-g003.jpg) | Pooled ratio | What the rows compare |
|---|---:|---|
| Taiwan | 0.514 | Two user comparisons and two crude comparisons against other drugs, both using the same metformin group |
| Elsewhere | 0.903 | Two estimates for duration of exposure and an Italian estimate whose unit we could not verify |

A year longer on a drug and starting the drug answer different questions. Even the choice of time unit changes the number. If a constant effect gives a ratio of 0.88 per year, the identical model gives 0.989 per month. Sorting those two numbers by country could make one country look far better. **The review cannot tell us whether geography explains the difference.**

## Seven rows from six studies

The review reports 591,077 participants. Add up the rows and you get exactly that. But [Table 4 of study 32](https://pmc.ncbi.nlm.nih.gov/articles/PMC3374948/#tab4) uses the same 20 stomach cancers among 3,963 metformin users twice.

| Comparator | Cancers / people | Crude risk ratio against that group | [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC5589688.1/oncotarget-08-55622-g002.jpg) value labelled HR |
|---|---:|---:|---:|
| Sulfonylurea | 54 / 6,072 | (20/3963) ÷ (54/6072) = 0.567 | 0.567 |
| Insulin | 7 / 751 | (20/3963) ÷ (7/751) = 0.541 | 0.541 |

That leaves **at most 587,114 people** after removing the known repeat. Both comparisons can be useful. They share the same patients and sampling error. Ratios of event proportions also lack the timing information needed to calculate a hazard ratio.

In [study 31](https://pubmed.ncbi.nlm.nih.gov/24612291/), the review's Table 1 gives 0.73 (0.53–1.01) for use versus non-use among people without insulin treatment. Figure 2 takes 0.880 (0.808–0.958), matching the duration estimate to published precision. [Study 30](https://pmc.ncbi.nlm.nih.gov/articles/PMC3241334/) models cumulative exposure over time. The [Italian abstract](https://pubmed.ncbi.nlm.nih.gov/26275864/) discusses prescription counts. We could not establish the exact scale from the abstract.

## How much does that matter?

[Rebuilding the pool](gastric.py) from the printed log-scale intervals gives 0.763, the published point estimate, with I² of 92.5%. Here are the results under several choices. Each row after the first three builds on the previous change, starting again from all seven for the substitution.

| Analysis | Ratio | 95% interval |
|---|---:|---:|
| All seven rows | 0.763 | 0.643–0.905 |
| Keep only the sulfonylurea comparison of study 32 | 0.772 | 0.649–0.919 |
| Keep only the insulin comparison of study 32 | 0.783 | 0.657–0.933 |
| All seven, substituting use for duration in study 31 | 0.720 | 0.579–0.895 |
| Then drop both crude comparisons | 0.754 | 0.597–0.953 |
| Then drop the Dutch cumulative exposure estimate | 0.748 | 0.451–1.241 |
| Then set aside the unresolved Italian estimate | 0.631 | 0.389–1.025 |

Removing either duplicate comparison alone leaves the statistical result intact. Restricting the question moves the estimate **further** towards protection while making it much less precise. These exploratory fits use DerSimonian–Laird random effects and normal intervals. The last three studies still differ in adjustment and population. None of these fits establishes a causal effect.

## The same two cohorts turn up in another cancer review

A [2025 oesophageal cancer review](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0310687) gives the Dutch and Italian rows **47.5% of the weight** in its [incidence analysis](https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0310687.g002). Its Table 1 and [extraction sheet](https://pmc-oa-opendata.s3.amazonaws.com/PMC11706492.1/pone.0310687.s002.docx) report 109,255 people in Italy. The two groups total 138,521 (63,119 + 75,402), exactly the number the gastric review counted. Overlapping drug histories could explain this. The totals cannot describe mutually exclusive groups of those 109,255 people.

There is a way to test the interpretation even without the original records. In a conventional first-event Cox model with binary exposure, each event contributes at most ¼ to information about the log hazard ratio. A model-based standard error s therefore requires at least 4/s² events. We give each printed interval or standard error the benefit of rounding.

| Review and reference | Minimum events for that binary interpretation | Available |
|---|---:|---:|
| Gastric 30, Netherlands | 2,135 | 117 cases |
| Gastric 28, Italy | 743,697 | 138,521 summed group sizes |
| Oesophageal 26, Netherlands | 2,178 | 91 cases |
| Oesophageal 29, Italy | 165,011 | 109,255 reported people |

The [information bound](../findings/checks/cox_events.py) rules out that reading of the precision. A continuous exposure can carry much more information per event. The bound does not apply generally to other models, repeated events or arbitrary variance estimators. For the second review we used the printed log-scale standard errors 0.042855 and 0.004923 plus half a last digit.

## What did “stable” mean?

In [peer review](https://journals.plos.org/plosone/article/peerReview?id=10.1371/journal.pone.0310687), the authors said “removing any one study did not affect the results”. We [recalculated all twelve omissions](oesophageal.py) using the published random-effects method.

* The full estimate is 0.871 (0.764–0.994), p = 0.040.
* All twelve point estimates stay below one, ranging from 0.822 to 0.915.
* **Six of twelve intervals include one** when the omitted reference is 21, 26, 29, 30, 33 or 34. Removing the two high-weight rows together gives 0.792 (0.597–1.051).

The direction is stable. Statistical significance is fragile. [A second implementation](../tests/test_oesophageal.py) checks the fits against statsmodels. Rational bounds allow every printed log estimate and standard error to vary by half its last digit simultaneously. All twelve classifications survive that uncertainty.

The practical audit question is whether a reader could change the unit from years to months in one source and thereby change the pooled answer about taking a drug. A review of use versus non-use should give the same answer either way.
