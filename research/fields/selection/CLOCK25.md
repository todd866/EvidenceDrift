# Does a prediction score refer to the future?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FCLOCK25.md). Please use public evidence only.

[Screen](clock25.py) and article ledger for the [338-paper frame](BIB25.md). Search the PMC version 1 abstracts for AUC, AUCs, AUROC, ROC, “area under” or “receiver operating”. Of 22 hits, exclude a treatment ranking and a review of prediction models. Classify the primary discrimination target in each remaining report. Current includes diagnosis, symptom classification and contemporaneous scale validation. Later requires an identifiable subsequent assessment, even when analysed retrospectively. This is a single-reader exploratory classification. The code checks the abstract frame and identifiers, not the human judgments.

| Evaluated target | All 20 primary reports | Abstract includes a word beginning with predict |
|---|---:|---:|
| Current state | 15 | 9 |
| Previous event | 1 | 1 |
| Later assessment | 3 | 3 |
| Timing unclear | 1 | 1 |

The lexical count includes words such as predictor and prediction in other contexts. It measures how ambiguous retrieval can be. It cannot measure misleading claims. Screening someone now may be exactly the intended clinical task. Papers mentioning ROC only in the body, including [the cortisol example](CORTISOLROC.md), are outside this denominator.

The three later targets differ. A [somatization cohort](https://doi.org/10.3389/fpsyt.2025.1555513) describes negative initial PHQ-2 screening then follow-up at 3, 6 and 12 months. A [stroke study](https://doi.org/10.3389/fpsyt.2025.1563289) used acute lipid measurements and assessed depression at two weeks. A [CBT study](STROKEGRID.md) describes post-treatment response among recipients. This timing classification does not establish external validation, actionability or benefit from choosing treatment.

## A prospective interview can have a backward-looking label

In the [adolescent inpatient study](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2025.1532828/full), nurses collected data prospectively. The dependent variable in the regression section is history of attempts. Table 1 splits 229 patients into 161 training and 68 test participants. Among the latter 35 had a history and 33 did not. A test AUC of .723 concerns discrimination of this history. The paper acknowledges limited generalizability. Testing the same label at another hospital would still leave future performance unresolved.

Hold the scores fixed. In ascending rank order assign past labels in blocks of 23 negatives, 5 positives, 1 negative, 30 positives and 9 negatives. That gives 835 correctly ordered pairs out of 1,155, reproducing the rounded historical AUC. This is a mathematical example, not a reconstruction of patient records. For any fixed future event count from 1 to 67, placing the events at the top or bottom yields a future AUC of 1 or 0 with identical observed history. The extremes show what the historical AUC alone leaves open. They are not clinical forecasts.

An evidence system should store the time at which inputs become available, the interval the label describes, the way it is ascertained and the intended action separately. A history classifier can be evaluated for identifying past events. It should not supply a future-event estimate without follow-up evidence.

The excluded review is examined separately in the [model comparison audit](PSDTARGET.md).

A randomised outreach trial traces the measured outcome into a national recommendation.
