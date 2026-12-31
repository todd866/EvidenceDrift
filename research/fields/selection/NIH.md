# Which psychotherapy results stayed out of print?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FNIH.md). Please use public evidence only.

[Driessen et al. (2015)](https://doi.org/10.1371/journal.pone.0137864) traced US NIH grants for depression psychotherapy trials awarded in 1972–2008. Among 55 grants that started studies, 13 had no located publication under the authors' definition at the audit date. Investigators provided data for 11. Six of the 13 had never been submitted, two were submitted and rejected, and five had unknown submission histories. Reasons included competing obligations, practical problems and perceived lack of interest. These counts cannot apportion motive or establish today's rate.

## Does adding the missing evidence change the answer?

[Extraction](nih.py) reads [publisher XML](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0137864&type=manuscript). Table 2 gives post-treatment depression symptom contrasts in Hedges' g. These are reported random-effects results. Individual estimates for some unpublished trials are withheld, preventing a full independent refit.

| Comparator | Published g | Including recovered studies (95% interval) | Between-publication-group p |
|---|---:|---:|---:|
| All controls | 0.52 | 0.39 (0.08 to 0.70) | .07 |
| No treatment | 1.01 | 0.97 (0.62 to 1.32) | .60 |
| Treatment controls including usual care and placebos | 0.37 | 0.26 (0.02 to 0.51) | .06 |
| Other psychotherapy | 0.17 | 0.13 (−0.06 to 0.31) | .37 |
| Antidepressants | 0.01 | −0.05 (−0.25 to 0.15) | .21 |
| Psychotherapy plus medication versus medication alone | 0.22 | 0.24 (0.04 to 0.45) | .59 |

The first row contains the next two. Trials can contribute to multiple comparisons. The change from 0.97 to 0.26 across control types dwarfs the 0.13 publication shift for all controls. This comparison across trials mixes patient, study and comparator differences. It does not isolate a causal effect of control choice. The add-on result moves in favour of psychotherapy, with the published-only interval touching zero at displayed precision. The authors' −456% for the near-zero medication comparison illustrates why to report absolute changes. None of the six between-group tests clears .05. A change in the pooled estimate and evidence of systematic selection are distinct questions.

## What happens if we audit the audit?

Table 1 has 42 published grants and 44 rated published studies. Two continuation rows carry extra ratings. Nine unpublished studies are rated. Eight of 44 versus two of nine meet all four criteria. The striking difference concerns one criterion, whether an independent party performed randomisation. The original two-sided Fisher result reproduces (11/44 versus 7/9, p=.004629). This measures documented practice, with different routes to obtaining published and unpublished ratings.

| Published unit and rule | Passed | 7/9 rated | 7/12 three missing fail | 7/13 all missing fail |
|---|---:|---:|---:|---:|
| Study | 11/44 | .004629 | .040032 | .086576 |
| Grant, any rated study passes | 11/42 | .006014 | .078765 | .092020 |
| Grant, all rated studies pass | 10/42 | .003866 | .035386 | .082210 |

Cells are exploratory two-sided Fisher p-values, independently checked with SciPy. The study row assumes one study per added grant. The review identifies three missing ratings. The fourth is a started grant without shared data or a rating. Treating every missing rating as a failure tests an extreme assumption. It is not evidence that randomisation was inadequate. The 12-grant sensitivity with any-study versus all-study coding changes the .05 verdict even with identical unpublished counts.

[Lean](Real.lean) proves that even the minimum unpublished fraction 7/13 exceeds twice the maximum published grant fraction 11/42. The direction and magnitude survive these choices while the conventional significance verdict does not. No evidence here links this one method criterion to why investigators published or to patients' later functioning.

[Does the comparator pattern extend to the larger Metapsy database?](CONTROL.md)

[Registry linkage audit](DEPLINK.md) compares two routes to finding results in 1,991 depression-related randomised trial records.
