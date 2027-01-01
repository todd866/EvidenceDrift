# Do eight antidepressant comparisons support a protective effect against glioma?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FGLIOMA.md). Please use public evidence only.

[Malmberg et al.](https://doi.org/10.1093/aje/kwae100) report pooled odds of glioma about 10% lower with antidepressant exposure. We reproduced their headline estimate. The printed counts contain an error, but fixing it does **not** explain the pooled association. The larger uncertainty is what the eight comparisons from three populations estimate together.

## A recoverable table error

In [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11538564/#TB3), the high-grade case row lists 73 exposed and 73 unexposed to non-SSRIs. Controls are 344 and 719. The rows sum to 146 and 1,063 instead of 792 and 3,960. [Supplement S4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11538564.1/web_material_kwae100.docx) gives **73 and 719** for cases and **344 and 3,616** for controls. Both totals reconcile. Those counts give a crude OR of 1.067, consistent with the reported matched OR of 1.07. Figure 1 uses the latter. This resolves the count issue for the reconstruction.

The initial [screen](BANKRUPTCY.md) had mistaken the adjacent counts for exposed cases and controls. They were actually two exposure categories in one row. We withdrew that statistical flag.

## How many independent observations?

The authors explicitly retained people using both classes. With their two-class definition and S5 totals, inclusion–exclusion gives:

* Higher-grade cases using both classes, 83 + 73 − 126 = 30.
* Lower-grade cases using both, 52 + 27 − 68 = 11.
* Controls using both, 426 + 344 + 263 + 183 − 1,000 = 216.

Thus 41 of 194 exposed cases and 216 of 1,000 exposed controls contributed to both exposure groups. Even participants taking neither drug class can recur as comparators. These counts do not identify correlations between fitted log odds ratios.

## What changes the result?

[Replay](glioma.py) uses the S4 estimates and upper limits, recovering standard errors using the paper's formula and estimating between-comparison variance by restricted maximum likelihood. The first row reproduces [Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11538564/#f1) to its displayed summary precision.

| Analysis | Pooled OR | 95% interval |
|---|---:|---:|
| Eight published comparisons | 0.901 | 0.834–0.973 |
| Replace four Swedish rows with the single any-use estimate from S5 | 0.895 | 0.826–0.969 |
| Substitute the more adjusted Danish estimates alone | 0.922 | 0.855–0.994 |
| Substitute the more adjusted UK tricyclic estimate alone | 0.890 | 0.808–0.981 |
| Make all three substitutions | 0.886 | 0.766–1.009 |
| Omit Denmark | 0.894 | 0.758–1.054 |

The Danish rows carry about 64% of Figure 1 weight. [Pottegård et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4891498/) also adjust for other prescriptions, diagnoses and education. Their SSRI and tricyclic estimates move from 0.92 and 0.85 to 0.95 and 0.89. In [Walker et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3039809/), adjustment moves the tricyclic estimate from 0.66 to 0.59. The UK SSRI estimate is retained throughout and concerns use without tricyclics. Adjustment therefore cuts in both directions.

An illustrative correlation of 0.25 between log estimates within each UK, Danish and Swedish grade pair gives 0.827–0.981 with the published inputs, or 0.848–1.002 with the Danish substitution. This varies variance at fixed fitted weights. It is not an estimate of the actual covariance. All three substitutions together change the exposure definition as well as the adjustment set. The table is a sensitivity analysis, not a preferred corrected model.

## What travelled downstream?

[Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/38825331/citations?format=json) returned three citing records on 1 January 2027. Two had accessible PMC text. [A later tissue study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12569211/) found lower serotonin associated with antidepressant use in glioma samples and cautiously interpreted the pooled result under the assumption that medication marks low serotonin. Measuring tumour tissue among people who already have glioma cannot establish that prescriptions measure pre-disease serotonin in the source population.

[A second article](https://pmc.ncbi.nlm.nih.gov/articles/PMC13319255/) cites the registry paper for more common antidepressant use among glioma patients. For the study's exposure window ending a year before diagnosis, the Swedish figures run the other way, 15.1% versus 15.6%. Medication use after diagnosis and comparison with an unmatched general population are separate questions. Neither citing text establishes that the erroneous Table 3 counts entered a later pooled calculation.

Source SHA-256 for the [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC11538564.1/PMC11538564.1.pdf) is `4fd3f3ad630ddccac593592127fb32af5d20474f6b841f2e2f9d0406b52c880d` and for the supplement `74f42dbfda24d855c9e91389f5d66fc482b2647d723d8beee539e7463efb82c1`. Counts and model inputs were transcribed manually.
