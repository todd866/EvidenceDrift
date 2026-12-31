# What did the disability scores measure?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FDATES.md). Please use public evidence only.

In the [PM+ review workbook](https://osf.io/download/ta9p2/), rows 213–218 name six domains of the 12-item WHODAS. Each domain has [two items](https://www.nature.com/articles/ejhg201511). Under [simple scoring](https://www.who.int/classifications/international-classification-of-functioning-disability-and-health/who-disability-assessment-schedule), even allowing 1–5 coding, the ceiling is 10. **16 of 24 displayed arm-by-visit means exceed 10**. Participation alone reads 22.1 and 10.2 versus 23.6 and 22.4.

Either the version, scoring convention or interpretation of the entries needs clarification. A transformed score or longer instrument could account for this. The [Zhang report](https://doi.org/10.1007/s00520-019-05289-9) table was unavailable for independent checking. All 67 date cells in rows 210–218 remain unverified. These observations concern workbook labels and displayed values. They establish no trial error. A shared positive linear rescaling alone would leave standardised differences unchanged. Combining six domains would also require knowing the weights and their covariance structure.

## How much did the review change?

The [review, Table 2](https://doi.org/10.1002/wps.21129) reports a post-intervention distress estimate of −0.45 (95% CI −0.56 to −0.34), with prediction interval −0.87 to −0.03. [Supplement SM26, page 34](https://osf.io/download/qv59a/) explicitly includes Zhang and Perera as outliers. The estimate becomes −0.52 (−0.75 to −0.29) and the prediction interval widens to −1.59 to +0.54. The average still favours intervention while the prediction interval now spans zero. That change bears on generalising to another setting. This joint sensitivity analysis cannot isolate Zhang or attribute the difference to spreadsheet handling. SM26 counts 16 impairment effects from 16 studies. The table does not tell us how the six rows were handled.

## What the date checks cleared

[Code](dates_pm.py) checks 15 entries against the sources below. With the [13 Nairobi checks](TRACE_PM.md), 28 of 95 match. All seven cells with padded month formats need their zero preserved. For example, the de Graaff follow-up SD is 10.05. Reading it as 10.5 would introduce an error.

* [Acarturk Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8728921/) and [de Graaff Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7443797/). Europe PMC fullTextXML, three and five matches.
* [Knefel Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9359165/). PMC open data XML version 1, two matches. The workbook's DOI ending [2068912](https://doi.org/10.1080/20008198.2022.2068912) identifies an unrelated article. The title and article number lead to [2068911](https://doi.org/10.1080/20008198.2022.2068911).
* [Khan Table 2](https://research.vu.nl/ws/files/462625432/evaluating-feasibility-and-acceptability-of-a-group-who-trans-diagnostic-intervention-for-women-with-common-mental-disorders-in-rural-pakistan-a-cluster-randomised-controlled-feasibility-trial.pdf). University repository PDF, five matches.

Counts concern date cells only. The source checks do not reconstruct the review authors' analysis input.
