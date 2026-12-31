# What did the coercion review carry forward?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCOERCION_REUSE.md). Please use public evidence only.

The [2019 systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6673758/) puts chemical restraint above seclusion in its description of [Gowda et al.](https://pubmed.ncbi.nlm.nih.gov/29857265/). That matches discharge means (2.14 vs 2.02). The [clinician survey](https://pmc.ncbi.nlm.nih.gov/articles/PMC6425791/) gives the reverse order, matching admission (4.44 for isolation vs 4.25 for chemical restraint). The review mentions both waves while presenting one order. Neither order establishes an intervention effect. Both preserve the lowest ECT recipient mean. See [original contrasts and overlap demonstration](ECT_RANKING.md).

[Python](coercion_reuse.py) resolves review reference 63 and survey reference 24 to the same DOI and verifies the ordering in their text against transcribed means. It also searches pinned bibliography XML for the three publications by DOI, PMID or distinctive title fragment.

| Indian guidance examined | Reference entries | Direct matches |
|---|---:|---:|
| [ECT, 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10096214/) |33|0|
| [Aggressive and assaultive behaviour, 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10096211/) |45|0|
| [Restraint, 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6482694/) |23|0|

These are entries, not unique works. The screen establishes no direct link in these bibliographies. It cannot exclude uncited influence. Same-year publications need not have been available to the 2019 guideline authors.

## What ECT recipients actually discussed

[Interviews with 52 recipients and their relatives in Vellore](https://pubmed.ncbi.nlm.nih.gov/17143156/) found that over half of recipients still lacked detailed knowledge of ECT after treatment, even though they did not express dissatisfaction. All relatives signed consent. [Ten in-depth interviews](https://ijme.in/articles/voices-of-people-who-have-received-ect/?galley=html) elicited accounts of pressure and of having alternatives. Four expressed willingness to have ECT again. These samples may overlap and are not pooled. Consent signatures, informed choice, retrospective satisfaction and willingness to repeat answer different questions. Neither study supplies a direct comparison with restraint.

## A second example inside the same review

[Wallsten et al.](https://pubmed.ncbi.nlm.nih.gov/18569683/) compared patient reports of mechanical restraint with records. The primary abstract fixes the cells. [Lean](CoercionReuse.lean) checks the totals. The medical record is a comparator whose completeness remains an empirical question.

| | Record yes | Record no | Total |
|---|---:|---:|---:|
| Patient yes |11|8|19|
| Patient no |4|92|96|
| Total |15|100|115|

The review's Wallsten row gives 98 negative reports. That yields 117 patients when added to 19 positives. The discrepancy does not invalidate the two percentages given with it. Among positive reports 8/19 (42.1%) lacked record confirmation. Among negative reports 4/96 (4.2%) had a positive record. Conditioning instead on the record yields the conventional false positive rate 8/100 (8%) and false negative rate 4/15 (26.7%). Both direction and denominator belong in a machine-readable claim. These figures concern occurrence of a procedure, not the validity of a patient's experience of coercion.

[Would ECT responders choose another course?](ECT_RETURN.md)
