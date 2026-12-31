# Would another reviewer catch the same prescribing mistake?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FADVICE.md). Please use public evidence only.

[Jacobs et al.](https://doi.org/10.1038/s41398-021-01224-x) enrolled 220 clinicians in a web experiment. Each saw five vignettes unaided and twelve presentations with simulated advice. Eight recommendations were deliberately top-ranked and four bottom-ranked. Five psychopharmacologists supplied the modal score (0, 0.5 or 1) for 24 drugs per vignette. The investigators varied names and ages and described recommendations as coming from different models. No deployed AI performance, prescribing outcomes or patient recovery was measured.

## When the recommendation was wrong

Table 2 gives mean expert scores of .357 unaided, .384 with top-ranked advice and .299 with bottom-ranked advice. With incorrect feature-based explanations the score was .262 and confidence 3.67, the same printed confidence as baseline (Table 3). The comparison of accuracy with baseline passed the supplement's multiple-comparison threshold. Equal printed means do not prove confidence equivalence.

Holding conditional means fixed, a mixture with top-ranked fraction q scores .299 + .085q. Matching baseline requires q ≥ 58/85, about 68.2%. At the designed two thirds this gives .3557, close to the reported overall .356. This interpolation assumes fixed conditional behaviour and only two extreme types of advice. It is not a clinical deployment cutoff.

## Where the unit of analysis changes

[Supplement Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC7862671.1/41398_2021_1224_MOESM1_ESM.pdf#page=2) reports 893 of 1,100 baseline, 1,410 of 1,760 correct-advice and 710 of 880 incorrect-advice presentations scored. The other 727 include skipped questions and drugs outside the scoring list. Their composition is unknown. If one extended the rubric to all decisions, assigned omitted baseline questions .357 on average and used the printed means, omitted assisted decisions averaging .3611 would erase the .001 overall gap. This illustrates sensitivity, not an imputation.

The authors describe repeated-measures ANOVA and independent post hoc t-tests. All six pairwise degrees of freedom match adding the two question counts and subtracting two. In particular 893 + 2,120 − 2 = 3,011. Repeated clinicians and recycled cases matter for uncertainty. Within-person pairing could improve precision while clustering could worsen it. The published aggregates do not recover the covariance.

Familiarity with ML is a clinician attribute. The reported Pearson r=.129 for familiarity versus confidence has p<.0001 in the article. Holding r fixed and using 220 independent clinician pairs gives two-sided p=.0561. Averaging per clinician can change r. This sensitivity is not a corrected test. The authors make data available by request. [Checks](advice.py) verify source hashes, presentation counts, degrees of freedom and arithmetic.

## What the design cannot answer

[Lean](Real.lean) verifies that for n common cases and a and b individual misses, every joint miss count j satisfying max(0,a+b−n) ≤ j ≤ min(a,b) is attainable. For example, on 100 cases each reviewer could improve from 20 errors to 15 while joint errors rise from 4 to 12. This construction assumes that a single correct reviewer can stop the error. The experiment's graded scores cannot be substituted for binary misses.

Randomise independent reviewer pairs within cases to no advice, the same advice, or advice withheld from the second reviewer until an initial decision is recorded. Cross correct and incorrect recommendations with identical case mix. Predefine unacceptable actions and adjudicate disagreement blind to assignment, allowing several reasonable choices. Measure joint misses, correct challenges, harmful overrides and whether the final action changes. Keep the case and reviewer identifiers for crossed uncertainty estimates. Distinguish mistaken advice from ambiguity in the expert key and test patient outcomes separately.

[How much do self-reports and recorded changes overlap?](SHAREDCUE.md)
