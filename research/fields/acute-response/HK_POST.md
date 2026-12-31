# How did one fewer positive questionnaire per 11 become one depression case per 25?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHK_POST.md). Please use public evidence only.

The [Hong Kong randomised trial](https://pubmed.ncbi.nlm.nih.gov/20884642/) reported a number needed to screen of **25**. The trial measured depression symptoms at follow-up with the Edinburgh Postnatal Depression Scale (EPDS). The estimate of cases prevented depends on how a separate interview study is applied.

## What the trial directly supports

The [Hong Kong Department of Health flowchart](https://www.fhs.gov.hk/english/archive/files/reports/DH_booklet_18-7-2013.pdf#page=32) follows 231 women per arm. At two months postpartum both groups received clinical assessment. One also received the EPDS. Both had access to the same management protocol. Follow-up care reached 55 versus 11 women.

| EPDS ≥10 | Added screening | Clinical assessment | Control minus screening among respondents |
|---|---:|---:|---:|
| Six months postpartum | 30/215 | 51/215 | +9.77 percentage points |
| Eighteen months postpartum | 34/166 | 31/167 | −1.92 percentage points |

At six months each arm lacked 16 results. Even if all 16 missing intervention results were positive and all 16 missing control results negative, screening would still have **five fewer positives**. The opposite extreme gives 37 fewer. This bounds the realised count difference, without addressing sampling uncertainty. The [Canadian guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC9328462/) also records a 1.36-point advantage on the continuous EPDS, with intervals spanning zero for general mental health and parenting stress.

At eighteen months the possible full-arm count difference ranges from −68 to +61. In addition, [the trial protocol diagram](https://doi.org/10.1093/pubmed/fdq075) includes follow-up services for positive six-month screens in both groups. No sustained advantage is apparent among respondents. Neither harm nor loss of all benefit follows.

## The step from a score to an interview

Using randomised denominators, 231/(51 − 30) = 11. The [systematic review](https://doi.org/10.1186/s13643-022-02022-2) describes the conversion to 11/0.44 = 25. The 44% is the proportion of positive screens meeting interview criteria in a [validation cohort of 145 women at six weeks postpartum](https://pubmed.ncbi.nlm.nih.gov/9747407/). The trial endpoint was at six months.

Even granting 44% in **both** trial arms, there were 164 negative questionnaires in control and 185 in intervention. Let c and i be the respective proportions of these women meeting interview criteria. The expected difference in interview cases among respondents, control minus intervention, is

    0.44 × 21 + 164c − 185i.

To translate this to a full-arm risk difference below, assume equal numbers of interview cases among the 16 missing in each arm. The published conversion requires the net contribution from negative screens to vanish under that assumption. Equal proportions alone do not ensure this.

| Assumed interview-positive rates among negatives, control / intervention | Expected cases fewer per 231 | Implied number needed to screen |
|---|---:|---:|
| 0% / 0% | 9.24 | 25 |
| 3% / 3% | 8.61 | 26.83 |
| 3% / 8% | −0.64 | No benefit in this scenario |

The [validation evidence table](https://mentalhealth.bmj.com/content/1/4/120.full.pdf) gives 97% negative predictive value. With 3% in controls the break-even intervention value is 7.65%. The last row is a mathematical counterexample. We have no evidence these were the trial rates.

## What if sensitivity and specificity travel instead?

Assume the same sensitivity and specificity in both groups. By total probability the difference in positive-screen rates equals the difference in interview prevalence multiplied by sensitivity + specificity − 1. If that multiplier is positive, the implied interview gap is at least as large as the questionnaire gap. This goes in the opposite direction from multiplying by 0.44.

The validation point estimates of 82% sensitivity and 86% specificity imply a 14% floor on expected screen positivity, just above the observed 30/215 (13.95%). Exact substitution produces a slightly negative prevalence. Sampling and rounding easily explain that discrepancy. With specificity set to 87% for illustration, the same calculation yields a number needed to screen of 7.59 given equal missing contributions. Neither scenario supplies a corrected clinical estimate.

The critical missing observation is an independent interview at follow-up in a representative sample of both positive and negative respondents in each arm, plus follow-up of nonrespondents. A teaching system should preserve the observed endpoint, the external conversion and its assumptions separately.

[Lean](HkPost.lean) proves the six-month count bounds, a reversal example and the inequality conditional on the common-test identity. [Python](hk_post.py) checks both waves and the alternative conversions from public aggregate counts. See [the wider screening review](../selection/SCREENMIX.md).
