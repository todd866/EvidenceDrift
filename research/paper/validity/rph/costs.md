# How many IVF patients paid for an add-on?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcosts.md). Please use public evidence only.

In a [2020 Australian survey, Tables II and III](https://medicine.unimelb.edu.au/__data/assets/pdf_file/0011/3791324/deab098.pdf#page=4), six selected categories account for **725 reports of paying extra**. Anywhere from **302 to 725 distinct people** could account for those reports. Both extremes fit all 24 category totals for use and payment, the total number of payers assumed below and the same distribution of how many categories each respondent used.

## What the money question measures

The survey covers treatment in Australia since 2017. Of 1,590 eligible respondents, 63 lack add-on responses and 274 reported no use. That leaves 1,253 users among 1,527 valid responses (82.1%). Each person can appear once in each of 24 categories. Table II gives 3,954 extra-payment entries in 5,003 uses (79.0%). Averaging the 24 category-specific fractions equally gives 72.84%. The paper reports 72%. The intended weighting is unclear. Table III lists 1,127 respondents for the question restricted to people reporting payment. Treating that as the full payer count gives 73.8% of valid respondents and 89.9% of users. Those percentages answer different questions. The survey gives no invoice totals here.

We selected categories named in [NICE NG257](https://www.nice.org.uk/guidance/ng257/chapter/Procedures-used-during-in-vitro-fertilisation-IVF), including the [pretreatment and immunological recommendations](https://www.nice.org.uk/guidance/ng257/resources/fertility-problems-assessment-and-treatment-pdf-66144022104517#page=46). This is a retrospective comparison to UK guidance published in 2026. It cannot establish that any Australian clinician breached guidance, that every use had the specified purpose or that the clinic received the payment.

| Survey category | Used | Paid extra |
|---|---:|---:|
| Prednisolone / corticosteroids | 334 | 302 |
| Endometrial scratch | 264 | 192 |
| Intralipid infusion | 125 | 116 |
| Assisted hatching | 120 | 54 |
| Endometrial receptivity array | 53 | 47 |
| Intravenous immunoglobulin | 18 | 14 |
| Separately, PGT-A | 422 | 397 |

NICE qualifies its PGT-A recommendation by the objective of improving live birth. Including the category regardless of indication expands the range to 397–1,122 people. The six-category comparison alone spans 26.8–64.3% of assumed payers. Neither range estimates spending or inappropriate care. The selection is illustrative and excludes several other interventions.

## How we know the extremes are possible

The largest paid column bounds the union below. The sum of the columns and total payers bound it above. Those bounds can be too loose when other margins constrain the assignments. Under the [plan](costs_plan.md) the [solver](costs.py) found integer allocations by use count and payment group. A second step expands them into synthetic records with at most one entry per category. The verifier recomputes the constraints directly. No respondent records are recovered or exported.

All four constructions use this same invented histogram, compatible with the reported median of two, quartiles one and five and range zero to eighteen.

| Categories used | 0 | 1 | 2 | 5 | 7 | 8 | 18 |
|---|---:|---:|---:|---:|---:|---:|---:|
| People | 274 | 300 | 300 | 300 | 231 | 121 | 1 |

The bounds are sharp for these inputs. Other questionnaire fields could narrow them. In particular, 320 people reported moderate or strong regret about the most recent paid add-on. On those margins alone, anywhere from zero to all 320 could have paid for at least one of the six at some time. Even membership in both groups would not identify the purchase they regretted.

## Follow one add-on

An [Australasian website audit](https://pubmed.ncbi.nlm.nih.gov/33594674/) found assisted hatching advertised on 28% of 40 clinic websites in 2019–20. The Australian survey records 54 extra payments among 120 users. A [Cochrane review](https://www.cochrane.org/evidence/CD001894_assisted-hatching-fertilised-eggs-assisted-conception-ivf-and-icsi) found 39 trials reporting clinical pregnancy but only 14 reporting live birth. The latter gave OR 1.09 (95% CI 0.92–1.29), with low certainty. NICE recommendation 1.49.1 dates to 2004.

These are different populations and units. The records do not link advertising to purchases. To test that mechanism, record the offer and its date, who initiated it, the stated endpoint, indication, price and recipient, whether declined, and cumulative live birth per started course including cancellations. Retain a patient-level linkage across purchases. Even before estimating any effect, that linkage directly resolves the 423-person ambiguity in the six-category count.

[Assisted hatching](hatch.md) separates changing the outcome from changing the contributing trials.
