# What counts as remission if the patient still needs care?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTEN_YEAR.md). Please use public evidence only.

[Helsinki ten-year report](https://iaap.org/wp-content/uploads/2023/04/Kenekt-et-al.pdf#page=10), Table 5, depressive symptoms only. The [methods](https://iaap.org/wp-content/uploads/2023/04/Kenekt-et-al.pdf#page=3) accept a 50% reduction or SCL-90-DEP below 0.9. For the narrower outcome they also require no substantial auxiliary treatment at assessment (at least six months of psychotropics, at least 20 psychotherapy sessions or psychiatric hospitalization counts as substantial). A response threshold can be met while symptoms persist. Neither definition measures patient-valued recovery directly.

| Assignment | In table / randomized | Missed symptom target | Met target with substantial additional care | Met target without it | Narrow % | Symptom-only % |
|---|---:|---:|---:|---:|---:|---:|
| Solution |49/97|18|8|23|46.9|63.3|
| Short psychodynamic |57/101|28|11|18|31.6|50.9|
| Long psychodynamic |85/128|25|16|44|51.8|70.6|
| Total |191/326|71|35|85|44.5|62.8|

[Python](tenyear.py) enumerates integer triples rounding to each arm's three printed percentages with the stated n. Each yields one compatible triple. The pooled percentages alone permit multiple solutions. These are inferred aggregates, separate from the modeled estimates in Table 4. The authors explicitly discuss the distinction for general symptoms. Here 35/120 (29.2%) meeting the depression criterion fail the additional care condition. The gap between long and short psychodynamic therapy stays close to 20 percentage points either way. The absolute success rate changes considerably.

## How much do the unobserved outcomes matter?

No change in ordering among respondents. Without restrictions on missing outcomes, all four strict pairs of rankings are possible for solution versus long therapy across the two definitions. Enumerating the possibilities assigns no probabilities. [Lean](TenYear.lean) verifies one example and the exact inequalities for that direction. Among 48 missing solution patients, assign 26 symptom successes without substantial additional care and four with it. Among 43 missing long patients assign 20 and four respectively. Other missing patients miss the target. Now the same hypothetical cohort gives 49/97 versus 64/128 on narrow remission (+0.52 points for solution) and 61/97 versus 84/128 on symptoms alone (−2.74 points).

These are bounds from the table alone. They do not refute the authors' longitudinal models. [Page 4](https://iaap.org/wp-content/uploads/2023/04/Kenekt-et-al.pdf#page=4) reports registry medication use differed between respondents and nonrespondents in the combined brief arms (p = 0.02). That makes selection worth investigating. Registry use alone cannot identify missing symptoms or substantial auxiliary treatment status. Record symptom course, treatment exposure, patient goals and reasons for follow-up loss separately.

## Which therapy does the guideline describe?

The [New York guideline, pp. 344–346](https://www.wcb.ny.gov/content/main/hcpp/MedicalTreatmentGuidelines/DepressionMTG2021.pdf#page=345) links both the three- and ten-year reports to the original study. In the Lindfors row it describes all 198 brief participants as receiving 20 weekly psychodynamic sessions. [Lindfors 2014](https://pubmed.ncbi.nlm.nih.gov/24508367/) includes both brief treatments. The adjacent rows distinguish 101 assigned to that psychodynamic schedule from 97 assigned to solution-focused therapy. Thus 49% of the comparator is misdescribed. For any binary total k in the 198, Lean bounds the psychodynamic count by max(0,k−97) and min(k,101). The actual symptom index is continuous. The count theorem illustrates the information lost in merging arms.

The guideline also lists Knekt 2004 under problem-solving therapy (p. 359) and a matching Lindfors 2014 entry under peer support (pp. 371–372). Baseline support was a predictor in Lindfors, never a randomized peer intervention. The latter entry is abbreviated and marked low quality. These five appearances across three tables do not establish repeated statistical weighting. The guideline explicitly identifies follow-ups. No evidence here shows a recommendation changed.

Source DOI 10.1017/S0033291715002718. PDF SHA-256 f86f32752ef51bd5c9223367cb753a873075c33d6b7aeb5e8fe3705f0e37b220.

What did the peer-support table actually test?
