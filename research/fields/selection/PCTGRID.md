# What does an impossible percentage tell us?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FPCTGRID.md). Please use public evidence only.

The [registry cohort](DEPLINK.md) contains 601 completed randomised records first posting results by 2023. The [screen](pctgrid.py) uses current outcome modules, not their historical first versions. It selects NUMBER cells with explicit participant percentage units, numeric values in [0,100] and a positive participant denominator. Of 601, 95 had eligible cells. This vocabulary misses alternative fields and labels.

For displayed p and denominator n take the nearest integer k to pn/100. Flag if |100k − pn| exceeds half the last displayed unit times n, allowing both tie directions. Repeat with a tolerance of half a percentage point. A text filter excludes likely modelling language in titles, definitions and population descriptions. It misses details confined to papers.

| Filter | Trials / outcomes / cells | Flagged at printed precision | Flagged with wider tolerance |
|---|---|---|---|
| All eligible | 95 / 415 / 2631 | 35 / 95 / 335 | 18 / 24 / 51 |
| No model cue | 86 / 376 / 2359 | 28 / 76 / 285 | 14 / 17 / 34 |
| Primary, no model cue | 19 / 45 / 330 | 7 / 10 / 15 | 3 / 3 / 5 |

## Review of every primary flag in the last column

* [COPES](https://clinicaltrials.gov/study/NCT00158054?tab=results). False positive. The [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC2882253/) explicitly says satisfaction percentages come from repeated-measures logistic regression. Integer counts are unnecessary.
* [Step Up](https://clinicaltrials.gov/study/NCT00644995?tab=results). The six-month depression outcome lists 23 controls and 24 intervention participants, exactly the four-month flow counts. Six-month flow gives 23 and 23. The [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC3072336/) specifies complete cases. With the flow denominators, four-month 6/23 versus 13/24 gives OR 3.35 and likelihood-ratio p=.04785. Six-month 3/23 versus 12/23 gives OR 7.27 and p=.00368. Both reproduce the displayed rates, odds ratios and rounded p values. The evidence supports a registry denominator mismatch. Its cause remains unverified.
* [Bipolar trial](LINKROLES.md). Three cells remain incompatible with raw percentages using listed denominators. Eligibility for two consecutive observations may differ. This trial motivated the screen and is included in the three.

## The more consequential choice in Step Up

The same pilot presents two summaries. At six months the fraction achieving a 50% symptom reduction differs substantially (Figure 2, p=.004). Mean symptom change differs by −0.36 points (Table 3, 95% CI −0.78 to 0.06, p=.09). Both are in the same direction. These answer different questions and neither establishes how many people regained valued activities. The article explicitly treats efficacy as preliminary and describes feasibility as its primary purpose. The current registry classifies several clinical outcomes as primary. Chronology is unresolved. A summary retaining only the smaller p-value would lose both the measurement choice and the study purpose.

Only the three indicated records have been adjudicated here. Cells within trials are dependent. No error prevalence or misconduct inference follows. The snapshot digest for outcome modules is a1234a016830a8a0aedda58bca23d659513bccdb77455b79a8816772df8b306d. Inputs include the [Step Up registry JSON](https://clinicaltrials.gov/api/v2/studies/NCT00644995) and the two archived PMC XML articles.

## What survived in citations to Step Up?

[Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/21414216/citations?pageSize=1000&format=json) returned 18 citation records, collapsing to 13 DOI families after removing terminal Cochrane version suffixes. Families are a bookkeeping device. Older review editions may predate the pilot. Neither count establishes independent use of its findings.

[steptrace.py](steptrace.py) resolves eight direct citation paragraphs from six full texts. Two papers use Step Up to discuss willingness to enrol ([2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10365568/), [2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11263889/)). A [mobile intervention paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7484775/) describes adapting its exercises. A [realist review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7291527/) classifies behavioural interventions and smoking outcomes. Two other papers cite multiple behaviours or home interventions ([lung cancer](https://pmc.ncbi.nlm.nih.gov/articles/PMC4729371/), [physical activity](https://pmc.ncbi.nlm.nih.gov/articles/PMC3568722/)). None of these passages repeats either numerical depression comparison. Separately a [Cochrane review, excluded studies table](https://ora.ox.ac.uk/objects/uuid%3A3e5fccb5-4993-442b-86a2-53dd2aba4072/files/rhq37vn74h#page=58) excludes the study because exercise could not be separated from other components. Incomplete coverage, citation ranges and references without direct links limit this check. No preferential propagation of the positive depression result was demonstrated here.

## Where do the arm labels break?

[Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3072336/#T1) labels usual care 25 and intervention 27. All 16 categorical arm percentages fail nearest-whole rounding under these denominators. Reversing them fits 15. The three smoking stages sum to 27 and 25 in printed order. The [registry baseline](https://clinicaltrials.gov/study/NCT00644995?tab=results) reports 18 women in usual care and 17 in Step Up, opposite to print. Mean ages match the printed order exactly. A universal column swap would break that agreement. The White row has a separate discrepancy, 20 + 16 versus 33 overall. Neither column order fixes this.

The evidence supports a partial column transposition as an explanation. It does not identify the original patient assignments. Leave the contested baseline fields unresolved and preserve the six-month outcome check separately. This is a test of internal consistency, not a demonstration that the effect changed.

[Does changing the endpoint change the apparent result across trials?](MADRSPAIR.md)
