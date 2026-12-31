# Which studies counted as recent in antidepressant genetic testing?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FGUIDED_POOL.md). Please use public evidence only.

A [2024 umbrella review](https://doi.org/10.3389/fpsyt.2024.1276410) also pooled five reports in a new analysis. Applying its two descriptions of the date window to those same reports gives **zero of three** nominally significant outcomes under one reading and **three of three** under the other. The largest change is in how certain the result looks.

This is the update in [Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11289719.1/fpsyt-15-1276410-g003.jpg). The [earlier payer audit](GUIDED_POLICY.md) concerned the separate collection of reviews in Figure 2.

## Five rows, four trials

The introduction says “after 2020” and the search description says “from 2020”. The five reports, in plot order, are [Perlis 2020](https://doi.org/10.1002/da.23029), [Forester 2020](https://doi.org/10.1016/j.jagp.2020.05.005), [Oslin 2022](https://doi.org/10.1001/jama.2022.9805), [Thase 2019](https://www.psychiatrist.com/jcp/utility-of-combinatorial-pharmacogenomics-in-depression/) and [Tiwari 2022](https://doi.org/10.1038/s41398-022-01847-8). Crossref publication years agree. The Thase publisher dates the paper 31 October 2019. Figure 3 dates it to 2020. The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC11289719.1/Table_1.docx) uses both years.

Table 2 prints registration NCT02109939 for both Forester and Thase. The first selects older participants and the second selects by baseline medication interactions. People can meet both criteria. Combined, those reports get 32.4% of symptom weight, 34.3% of response weight and 35.4% of remission weight. We do not know their exact overlap or covariance. The [UnitedHealthcare summary, p. 15](https://ams-gateway.uhcprovider.com/content/dam/provider/docs/public/policies/medadv-mp/pharmacogenomics-testing.pdf#page=15) describes all five studies as published after 2020. Only two were.

## Same calculation, three sets of reports

Inverse-variance random effects with DerSimonian–Laird variance re-estimated each time. The first outcome is the difference in mean percentage improvement, in percentage points. Response and remission are risk ratios. Parentheses give normal 95% intervals.

| Reports retained | Symptom improvement | Response | Remission |
|---|---:|---:|---:|
| Published five | 3.29 (0.60, 5.98) | 1.20 (0.96, 1.51) | 1.41 (0.99, 2.00) |
| From 2020, four | 2.75 (−0.88, 6.38) | 1.15 (0.87, 1.53) | 1.34 (0.86, 2.09) |
| After 2020, two | 3.23 (0.46, 6.00) | 1.24 (1.05, 1.46) | 1.35 (1.06, 1.71) |

The authors disclosed the loss of significance on dropping Thase in their sensitivity analysis and graded the evidence low certainty. Our symptom p-value goes from .0165 to .1370. Removing Forester instead gives .0450 but retains the 2019 report. The strict cutoff also removes Perlis, the sole Genecept trial and only row favouring usual care, alongside Forester. Date, product, population and report selection change together. These comparisons cannot isolate a pure duplication effect or establish what search filters were actually applied.

## How much certainty comes from the interval method?

We kept the point estimates and fitted variances and used [modified Hartung–Knapp intervals](https://pubmed.ncbi.nlm.nih.gov/26573817/), with k−1 degrees of freedom and a variance multiplier floored at one. All nine intervals above then include their null. The symptom intervals become −0.65 to 7.23, −3.41 to 8.91 and −14.74 to 21.20 respectively. With just two studies the critical value is 12.71. This conservative check can produce very wide intervals. It does not resolve dependence or establish no benefit.

The product-specific comparison is informative too. All four GeneSight rows together still exclude the null for all three outcomes under this wider method. Remove the 2019 row and the remaining three give 3.59 (−2.26, 9.44), 1.27 (0.91, 1.79) and 1.61 (0.65, 3.96). The remission estimate actually rises. The strength of the conclusion rests on precision.

One discrepancy runs against an inflation story. The review prose gives p = .008 for the 3.95-point GeneSight result. Figure 3A gives .0008, agreeing with the reconstructed .00078. Both are below .05.

These are sensitivity checks within published rows. A new systematic search could recover different trials. No change in coverage or patient care has been demonstrated.

[Python with SciPy](guided_pool.py) reports outcome (0 symptoms, 1 response, 2 remission), row letters P/F/O/T/W in plot order, estimate, normal limits, normal p and modified limits. G denotes an optional historical [GUIDED](https://pubmed.ncbi.nlm.nih.gov/30677646/) replacement outside the date windows. The optional source checks use the [XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC11289719.1/PMC11289719.1.xml), Figure 3 and [GUIDED PDF](https://www.psychiatry.wisc.edu/wp-content/uploads/2026/01/Impact-of-pharmacogenomics-on-clinical-outcomes-in-major-depressive.pdf) named PMC11289719.1.xml, pg3.jpg and guided.pdf. The --live flag verifies publication years. [Lean](GuidedPool.lean) checks eligibility lists and proves that even rounding cannot keep the original symptom interval above zero under the specified minimum widening. R metafor independently reproduced all three modified symptom intervals.
