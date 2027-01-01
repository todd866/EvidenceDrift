# How much of a treatment success is a mood response?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSOLUTIONJOINT.md). Please use public evidence only.

A [post hoc economic analysis of SOLUTION](https://pubmed.ncbi.nlm.nih.gov/31990207/) priced an additional patient who both responded and reported no new adverse events at CN¥13,938. A [later review](VORTFIVE.md) counted the paper as evidence of superior mood relief. **Under the treated-cohort reconstruction below, 6.11 of the 9.00 percentage points separating the drugs come from the difference in event-free rates** when the response rate among event-free participants is held at its two-arm average.

That is an arithmetic decomposition. Treatment can change who stays event-free. Comparing responders within that selected group cannot identify a direct effect on mood.

## Recovering the counts

The [sponsor synopsis, pages 2, 5 and 6](https://www.lundbeck.com/content/dam/lundbeck-com/masters/global-site/pdf/study-synopses/13926A%20-%20Integrated%20CSR%20-%20Synopsis_Redacted.pdf) gives the populations, week 8 responders and participants with treatment-emergent adverse events. The [economic paper](https://doi.org/10.1080/03007995.2020.1723072) gives two joint outcomes to one decimal place. Requiring one denominator for both outcomes in each arm, only the treated set among the randomized, treated and full analysis sets reproduces all four percentages with integer counts.

| Eight-week study | Vortioxetine | Venlafaxine XR |
|---|---:|---:|
| Treated | 211 | 226 |
| Mood response in the efficacy analysis | 139/209 | 132/215 |
| No reported treatment-emergent event across the study | 83/211 | 69/226 |
| Response and no event, reconstructed | 61/211 | 45/226 |
| Response and functional remission, reconstructed | 59/211 | 53/226 |

Other denominators outside those three sets fit the percentages. Unadjusted Pearson tests on the reconstructed rows give .02831 and .28046 versus the reported .028 and .281. The second rounds to .280. These are approximate checks. I could not verify the exact analysis code. The calculations assume the same event window as the sponsor's entire-study counts and the same carried-forward symptom response definition, with no extra responders outside the efficacy set.

## What drove the difference?

The event-free proportions were 39.34% and 30.53%. Among those event-free patients, the inferred response proportions were 73.49% and 65.22%. Each joint rate is the product of those two proportions. Splitting the product difference symmetrically gives:

* Difference in event-free proportions × average conditional response = **6.11 points**.
* Difference in conditional response × average event-free proportion = **2.89 points**.

The split depends on which outcome comes first. Factoring by mood response first gives a different allocation. The [registered response comparison](https://clinicaltrials.gov/study/NCT01571453?tab=results) used the efficacy population and reported 66.5% versus 61.4% (p = .272). Neither breakdown establishes superior antidepressant efficacy.

## What if success requires all three conditions?

The economic paper separately prices response with functional remission at CN¥27,876 per additional success. Neither price answers how much it costs to achieve mood response, functional remission **and** no new event together.

Among 139 vortioxetine responders, the groups of 61 and 59 could share anywhere from 0 to 59 people. Among 132 venlafaxine responders, the groups of 45 and 53 could share 0 to 45. Across all 2,760 possible overlap-count pairs, the difference in three-way success ranges from **−19.91 to +27.96 percentage points**. These are compatibility limits given the reconstructed margins, not a probability distribution or confidence interval.

The estimated drug cost was CN¥1,254 higher for vortioxetine over eight weeks. With the same published margins, it could buy more three-way successes, none extra, or fewer. A single cross-tabulation of the two success indicators by treatment arm would settle the observed comparison. No new trial would be needed.

[Reproduction code](solutionjoint.py) checks the source PDF hash, sponsor counts and abstract, enumerates denominator candidates, and calculates the decomposition and overlap bounds. Prices quoted above are from the paper. Reconstructed ratios differ slightly with rounding.
