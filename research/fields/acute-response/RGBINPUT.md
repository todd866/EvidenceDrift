# Did the breast cancer AI learn tumour grade or tumour size?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRGBINPUT.md). Please use public evidence only.

**The public BITES loader calls its second column grade. It matches tumour size in every one of 2,232 records.** This changes how to read the [paper's Figure 4 discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC9235492/), where the authors interpret model attributions in terms of grade 3 disease and hormonal treatment.

Of 686 test patients, 53 were in the largest size category and 161 had grade 3 tumours. Only 16 belonged to both groups. Of those 161 grade 3 cases, 145 were outside the category a reader might take for grade 3.

## Following the variable back

The [BITES instructions](https://github.com/sschrod/BITES/blob/2e176a4e651931bedf8bb96e6d99c16adc2729c2/examples/data/RGBSG/README.md) point to DeepSurvK and name the R cohorts as alternative sources. The [loader](https://github.com/sschrod/BITES/blob/2e176a4e651931bedf8bb96e6d99c16adc2729c2/examples/data/RGBSG/RGBSG_utilis.py#L40-L48) labels the column grade before encoding it. The linked [DeepSurvK file](https://github.com/arturomoncadatorres/deepsurvk/blob/7eea9cdae36a15019cb9ded3fc56074f1f1626f4/deepsurvk/datasets/data/rgbsg.h5) and [DeepSurv file](https://github.com/jaredleekatzman/DeepSurv/blob/41eed003e5b892c81e7855e400861fa7a2d9da4f/experiments/data/gbsg/gbsg_cancer_train_test.h5) are byte-identical.

We compared all seven fields together, counting repeated combinations and allowing different row orders. We kept hormone treatment, menopause, age, positive nodes and both receptor measurements fixed. For the seventh field we compared size (≤20, >20 to 50, >50 mm) with grade (1, 2, 3), each coded 0, 1, 2.

| Complete feature vectors matched | Size | Grade |
|---|---:|---:|
| [Rotterdam](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/rotterdam.html), node-positive training set | 1,546/1,546 | 409/1,546 |
| [GBSG](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/gbsg.html), test set | 686/686 | 334/686 |

The test match also holds after adding the event indicator and converting months back to days. The training comparison uses features only. Counts are multiset intersections, not identity linkages.

Renaming an input does not change the numbers a trained model produces. But an attribution to a size category cannot establish an association with histological grade. The public files do not establish which exact bytes generated the published figure or where the label first changed.

## What treatment was being compared?

The paper describes 339 training patients as receiving chemotherapy plus hormonal therapy and the remainder as receiving chemotherapy alone. The node-positive Rotterdam records that match the seven inputs give this cross-tabulation.

| Recorded treatment | Chemotherapy yes | Chemotherapy no |
|---|---:|---:|
| Hormonal therapy yes | 28 | 311 |
| Hormonal therapy no | 552 | 655 |

The benchmark retains the hormone flag and omits chemotherapy. In the source, chemotherapy was recorded for 8.3% of the hormone group and 45.7% of the other group. Interpreting the contrast as adding hormone therapy to a common chemotherapy background requires evidence beyond these files. These counts alone cannot quantify bias in treatment effects.

## Can prognosis alone produce a favourable recommendation score?

We fitted a Cox model on the 1,546 public training records using age, menopause, size indicators and log(1 + count) for nodes and receptors. It uses the supplied follow-up and event fields, Breslow ties and no treatment variable or interaction. The training outcomes can still reflect received treatment. We ranked the 686 test patients without using their outcomes, then compared agreement with actual treatment against disagreement by the [same log-rank criterion](GBAGREE.md).

| Number recommended hormonal therapy | Higher predicted risk first, P | Lower predicted risk first, P |
|---|---:|---:|
| 343 | 0.1700 | 0.1700 |
| 520 | 0.0142 | 0.5337 |
| 572 | 0.000353 | 0.2782 |

At the BITES treatment frequency, the high-risk-first rule separates the curves in favour of agreement despite never estimating differential treatment benefit. The published BITES P of 0.000016 is smaller. Comparing these P values does not test superiority. The analysis is exploratory, uses both ranking directions and does not rerun BITES. It cannot determine whether either policy would improve recurrence-free survival.

The [checker](rgbinput.py) pins both benchmark releases and the two source extracts by SHA-256. It reports aggregates only.
