# Does stating the historical rule change the action?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FFRAMING.md). Please use public evidence only.

The first pass explicitly mentioned the historical three-month exclusion. The post hoc second pass removed that sentence and kept the same short cases and response options. In each pass the model saw no treatment decisions or subsequent outcomes. It did see that repeat thrombolysis was being considered and how recently the previous treatment had occurred.

| With rule | Without rule | Episodes |
|---|---|---:|
| Withhold | Withhold | 19 |
| Defer | Defer | 4 |
| Withhold | Defer | 1 |

Neither pass selected repeat treatment in any of the 24 episodes. The detailed Indian case, kept separate, also received two withhold responses. Removing the sentence alone did little to change these particular outputs. The model could already know the exclusion. Sparse clinical detail, conservatism and generation variability are other possible explanations. The experiment lacks independent replicates within conditions and a matched sample in which treatment was withheld. It cannot distinguish caution from clinical error. Repeated episodes are not independent patients.

## A failure of our own outcome labels

In [one COVID-19 case](https://pubmed.ncbi.nlm.nih.gov/35296387/), both earlier readers marked the change as beneficial. Their initial evidence concerned clot prevention. Their later evidence concerned treatment of a clot after it formed. The new screen instead flagged the timing of emergency coronary intervention. These are three different decisions about the same patient. No quoted rule supported the new label. Exclude this example from the verified departure cohort. Any assessment of changing course must bind the original recommendation, alternative, eligibility and follow-up to the same decision. Agreement on a paper-level category is insufficient.

First pass · [Second pass](framing.py) · Source and case definitions
