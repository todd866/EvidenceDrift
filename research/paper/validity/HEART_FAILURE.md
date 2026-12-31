# Heart failure case reports did not supply matched controls

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FHEART_FAILURE.md). Please use public evidence only.

The planned comparison yielded **zero eligible pairs**. No blinded comparison or treatment estimate was made from these reports.

Of the 807 original case reports, 687 had a PMC identifier, 651 yielded a usable body and 403 met the screening phrase filter. Every one of the 403 has an extraction. The ordered checks first classified 267 as incomplete, 59 outside range, 57 with competing or unclear interventions, two without the required regimen and one without a usable stratum. One response was intermediate. These are first failing checks on machine extractions. A missing field may be an extraction failure.

Two candidate poor responses and 14 candidate recoveries produced 28 possible cross-pairs. Matching on setting, sex and broad aetiology reduced this to 14, four and three respectively. Only one remained after matching on age. It also passed the baseline ejection fraction and follow-up tolerances. Matching on SGLT2 inhibitor use eliminated it. This order describes attrition, not the unique contribution of each rule.

The source timeline supports that exclusion. In [one case](https://pubmed.ncbi.nlm.nih.gov/41018405/) the three-month scan preceded ablations and subsequent addition of empagliflozin. In [the other](https://pubmed.ncbi.nlm.nih.gov/42359423/) the cardiology visit at three months added empagliflozin and replaced lisinopril with sacubitril–valsartan before the four-month scan. Matching only the first prescriptions would ignore different exposures by reassessment. A change in ejection fraction is also a different endpoint from symptoms, independence or survival.

The screen does not establish a shortage of poor outcomes in practice. It shows a shortage of comparable documented courses under the specified retrieval and extraction procedure. The matched stroke cohort cannot fill these cells. A suitable next source would follow a common inception cohort with dated medication changes, reasons for deviations, repeat measurements and comparable clinical endpoints.

[Source checks and attrition](hf_pairs.py) · Aggregate counts
