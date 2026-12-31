# How many independent cohorts support the review of involuntary care?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCOERCION_REVIEW.md). Please use public evidence only.

The [scoping review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12459180/) reports 112 papers and uses narrative synthesis. [Python](coercion_review.py) follows all 112 study-row references in the archived XML. They resolve to 110 distinct bibliography entries. Two plausible repairs yield 112 distinct references. That count still cannot be read as independent cohorts. No statistical double weighting has been demonstrated.

## Two crossed links and a country change

* Rows 57 and 58 both point to Lin reference 63 on [readmission](https://pubmed.ncbi.nlm.nih.gov/30251025/). The second describes [inpatient suicide, reference 98](https://pubmed.ncbi.nlm.nih.gov/30079449/). Both report 2,038 compulsory admissions and 8,152 matched controls in Taiwan. Flag probable reuse across outcomes. Matching counts do not prove identical membership.
* Row 69 points to reference 70, an Italian readmission study already listed in row 18. Its Irish authors, year and question instead match [reference 117](https://pubmed.ncbi.nlm.nih.gov/26189340/).
* Row 94 lists Portugal. [Silva et al., section 2.1](https://www.academia.edu/165220721/Perceived_fairness_as_main_determinant_of_patients_satisfaction_with_care_during_psychiatric_hospitalisation_An_observational_study) recruited 133 people across five hospitals in Vaud and Neuchâtel, Switzerland, from March 2020 to May 2021. This also rules out the same recruitment wave as the [2019 Swiss paper](https://pubmed.ncbi.nlm.nih.gov/31785727/) despite common authors.

## Which papers depend on shared recruitment?

The review's passage on subjective coercion cites 17 references (10, 11, 15, 18–31). Two of them explicitly draw on EUNOMIA. [Fiorillo, row 27](https://www.academia.edu/127410536/Patient_characteristics_and_symptoms_associated_with_perceived_coercion_during_hospital_treatment) reports 2,815 high-coercion participants at baseline. That equals 2,051 plus 764 in [Kallert, row 44](COERCION_OVERLAP.md), a third paper elsewhere in the review. [Sampogna, row 86](https://pmc.ncbi.nlm.nih.gov/articles/PMC6536685/) reports 294 participants from the Italian component in 2003–05. These reports share a programme and recruitment frame. Their threshold descriptions differ (>3 versus ≥3). Do not sum their patient counts or assume exact nesting without the inclusion records.

Two other references in that passage, [Gardner](NEED_CITATION.md) and [Hoge](https://pubmed.ncbi.nlm.nih.gov/9612714/), warrant a common-cohort check given the 433 admissions, sites and investigators. Rows 67 and 68 likewise describe two Dublin units over 30 months. These are leads. No exact independent-cohort count follows from this screen.

## What travelled into row 86?

The [Italian paper](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2019.00316/full) describes linear regression on a coercion ladder. Table 4 labels its estimates odds ratios, explicitly defining OR in the footnote. Seven of 14 are negative. The review repeats −0.2 as an odds ratio for treatment satisfaction and 0.7 with interval 0.9–1.4 for male sex. A signed linear coefficient is plausible. The printed model cannot safely be converted into odds.

* Four point estimates lie outside their displayed intervals (gender, age, negative symptoms and manic symptoms). The gender estimate is 0.8 in Table 4 and 0.7 in the prose. Under ordinary least squares with an intercept, 294 observations, 14 predictors and overall F = 9.619, adjusted R² should be about 0.292, versus 0.310 printed. A different F test could invalidate this diagnostic.
* Table 1 gives 155 men overall, but 92 + 45 = 137 by legal status. Table 3 gives 57 + 98 = 155 by use of coercive measures. Table 1 also gives 48 employed versus 20 + 31, and 204 with prior compulsory hospitalisation versus 57 + 77. The reported overall manic symptom mean of 3.7 exceeds both group means of 2.1 and 3.3. [Lean](CoercionReview.lean) checks the latter contradiction even with rounding.
* The Results describe higher coercion with coercive measures. Table 3 gives 6.9 with measures and 7.7 without, on a scale increasing with perceived coercion. This is a direction conflict. Table 1 separately gives 8.5 for compulsory admission versus 6.4 for voluntary admission. The two groupings ask different questions. The available reports cannot determine which values to repair.

Keep legal authority, actual measures used and patient appraisal distinct. Retain the study for provenance while withholding the printed odds ratios and disputed direction from decision support pending original data or clarification. The review's wider conclusions require their own assessment.

[Cross-table score distributions and downstream reuse](ITALY_MOMENTS.md)
