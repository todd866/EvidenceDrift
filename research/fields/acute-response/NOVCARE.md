# Did the people who recovered also avoid sexual side effects?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNOVCARE.md). Please use public evidence only.

The [original six-month analysis](https://pubmed.ncbi.nlm.nih.gov/22121997/) reports new sexual dysfunction in 23.4% on duloxetine and 28.7% on SSRI monotherapy (p = .087). It also reports smaller quality-of-life gains with sexual dysfunction. A [later comparison](https://doi.org/10.2147/NDT.S159800) favours duloxetine on recovery. The reports available for this audit do not provide the joint count needed to say how many recovered without this adverse outcome.

## Three analyses of one observational study

The original study recruited 1,647 people. The [recovery analysis](NOVPATH.md) selected 1,297. The five-drug comparison included 1,246. These publications overlap. They cannot serve as independent replications. The original safety question also shaped who could enter the later analyses. Participants had to be sexually active and free of sexual dysfunction at baseline.

Four authors of the five-drug comparison disclosed employment by Eli Lilly and another reported conducting the analysis under contract. The investigators acknowledge the limits of observational comparisons. The drug was chosen by clinicians, and the repeated-measures analysis used observations while the initial medication was maintained. Neither the commercial relationship nor the direction of the estimates establishes manipulation.

## Which denominator describes recovery?

The five-drug paper reports 985 people available at week 24. Its Table 2 supplies 920 yes/no assessments for clinical remission, 922 for functional remission and **918 for recovery**. Thus 67 fewer recovery results appear than the availability count suggests. Of 1,246 initial participants, 301 are explicitly listed as lost in the recovery rows and another 27 are outside those rows. This is arithmetic. The table does not explain every missing classification.

We matched the treatment names across Tables 1 and 2, where the order changes, and combined escitalopram, fluoxetine, paroxetine and sertraline by adding counts. The same 300 and 272 documented recoveries give three different comparisons.

| Denominator | Duloxetine | Four SSRIs | Crude difference |
|---|---:|---:|---:|
| All starters | 300/555 (54.1%) | 272/691 (39.4%) | +14.7 points |
| Table 2 including its lost category | 300/546 (54.9%) | 272/673 (40.4%) | +14.5 points |
| Recorded yes or no | 300/415 (72.3%) | 272/503 (54.1%) | +18.2 points |

The first row measures documented recovery per starter. The last conditions on outcome availability. None reproduces the adjusted longitudinal model. Assuming the recovery assessment requires both component scores at the visit, the component counts also imply 168–170 people met only the symptom criterion and 31–35 met only the function criterion among those with both measured.

## Could missing outcomes alone reverse the ranking?

Yes, but it takes a large imbalance. Let x be additional recoveries among 140 unclassified duloxetine starters and y among 188 unclassified SSRI starters. Catching up requires 555 × (272 + y) ≥ 691 × (300 + x).

* If x is zero, at least 102 of 188 SSRI starters must recover.
* If x reaches 70, even 188 of 188 cannot catch up.
* Across all integer completions, the smallest difference in missing-group recovery rates that closes the gap is **50.55 percentage points**, at 185/188 versus 67/140.

This calculation tests missingness alone. It leaves selection into treatment, discontinuation, outcome definitions and sampling variability untouched.

## Why the original safety question still matters

Suppose, solely as a sensitivity test, that the original sexual dysfunction rates applied to the people with observed recovery outcomes in the later comparison. If R is recovery and H is new dysfunction, the proportion recovering without dysfunction can lie anywhere from max(0, R − H) to min(R, 1 − H). The lower limit puts as much dysfunction as possible among those recovering. The upper limit puts as much as possible elsewhere.

Under that assumption the ranges are **48.9–72.3%** for duloxetine and **25.4–54.1%** for SSRIs. Their overlap allows either ordering. These are hypothetical bounds under transferred rates. We could verify only the original report's abstract for this contrast, and its exact denominators and linkage to the later analysis remain unresolved. The required evidence is a same-visit cross-tabulation by starting drug of recovery and sexual dysfunction, including unassessed and switched patients. Sexual functioning is one additional outcome patients may value, not a universal definition of recovery.

[Python](novcare.py) reads the pinned comparison tables and searches all possible missing recovery counts. [Lean](NovCare.lean) checks the greater-than-50-point requirement and the joint-outcome bounds for integer counts on a common population.
