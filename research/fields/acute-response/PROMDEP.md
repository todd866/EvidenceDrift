# Did recording a depression score change prescribing?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPROMDEP.md). Please use public evidence only.

[PROMDEP](https://pmc.ncbi.nlm.nih.gov/articles/PMC11221421/) randomised practices to a package including GP training, written patient feedback and requested PHQ-9 follow-up versus usual care. The paper asks whether recording a follow-up score might prompt treatment. The answer depends on which comparison we make.

## Restore the other two groups

The journal Results give arm totals and a post hoc comparison of monitored intervention patients against unmonitored controls. Subtract those counts from the corresponding totals. Use only people with records and distinguish follow-up by a GP from any recorded score, which can include researcher baseline measures.

Practice assignment | Recorded GP follow-up PHQ-9 | Patients | Antidepressant prescription | Mental health/social service contact
---|---|---:|---:|---:
Intervention | Yes | 106 | 71 (67.0%) | 48 (45.3%)
Intervention | No | 153 | 103 (67.3%) | 42 (27.5%)
Usual care | Yes | 18 | 10 (55.6%) | 11 (61.1%)
Usual care | No | 183 | 102 (55.7%) | 57 (31.1%)

Assumes identical event definitions and nesting within the record sets. The article discusses 209 control participants without a recorded follow-up, but only 183 contribute these outcomes. The other 26 lack records. Counts are patients with at least one such event over 26 weeks. A prescription need not be new or taken.

Comparison, percentage points | Prescribing | Contacts
---|---:|---:
Assigned intervention minus usual care, available records | +11.46 | +0.92
Monitored intervention minus unmonitored usual care | +11.24 | +14.14
Monitored minus unmonitored, pooling arms | +4.31 | +18.12
Monitored minus unmonitored, common practice-arm mix (259:201) | −0.27 | +23.13

The selected prescribing contrast is almost entirely present in the arm difference before selecting anyone. The selected contact contrast instead emerges largely through selection. [Lean](Promdep.lean) checks that every common nonnegative rational weighting of the two arms with positive total yields a negative prescribing difference and a positive contact difference. This is an arithmetic sign result. The tiny within-arm prescribing differences and 18 monitored controls cannot support an inference of reduced prescribing.

The paper's adjusted prescribing odds ratio is 1.83 (0.96–3.48) for the assigned arms and 2.80 (1.14–6.88) for the selected comparison. Crude percentage differences cannot reconstruct adjusted models. Neither monitoring nor documentation was randomised individually. Patients needing care might attend more, and a prescription could precede the repeat score. The authors acknowledge that real-time treatment plans were unavailable.

## Independent outcomes and missingness

The primary 12-week BDI-II difference was −0.46 (95% CI −2.16 to 1.26). At 26 weeks EQ-5D-5L favoured intervention by 0.053 (0.013 to 0.093). No clear work/social adjustment advantage emerged. These are patient reports outside the feedback instrument. Prescription and contact records describe care delivered, not recovery.

[Checker](promdep.py) verifies the source text against pinned journal XML. Of 302 and 227 enrolled, 43 and 26 lack records. Allow every binary completion and the crude prescribing difference ranges from −3.18 to +22.52 points. Erasing it requires at least 19 of 26 missing controls with prescriptions even when none of the 43 missing intervention patients had one. These are logical bounds, not cluster-adjusted confidence intervals.

## Could recording still have caused more prescriptions?

Yes. The near-zero differences within arms cannot settle this. The package included two hours of GP training, a researcher assessment, written patient feedback and a request for a repeat score. The following construction treats the observed proportions as exact hypothetical populations, ignoring sampling, practice clustering and missing records. It assumes the package never prevents recording and holds outcomes fixed for those who would always or never have a follow-up score recorded.

Scale each arm to 259 × 201 = 52,059 units. Of these, 4,662 always have a follow-up score, 30,753 never do, and the package changes recording for 16,644. These are arithmetic weights. They do not represent additional participants.

Among those whose recording changes, subtraction gives 5,715 prescription units under usual care and 11,681 under the package. The critical quantity is how many would receive a prescription with everything in the package **except** the repeat score.

* If 5,715 would, the repeat score accounts for the entire increase in this group, 35.84 percentage points. That is also the ratio of the arm differences in prescribing and recording.
* If 11,681 would, recording adds nothing. The rest of the package accounts for the increase.
* Any count from 0 to 16,644 in this unobserved condition preserves all four observed prescribing cells. The implied effect of adding the score ranges from −29.82 to +70.18 points within this constructed group. These are logical possibilities under the stated model, not plausible clinical limits or an estimated treatment effect.

The [proof](Promdep.lean) and [calculation](promdep.py) show why neither simply comparing monitored patients nor dividing two randomised arm differences isolates the effect of recording. Randomising score disclosure within otherwise identical consultations would help. Record consultation, prescription and disclosure times to distinguish decisions already made.

## Does acting on scores improve symptoms?

Different programmes gave different results. [Guo et al.](https://pubmed.ncbi.nlm.nih.gov/26315978/) reported 44 versus 23 treatment adjustments and remission rates of 73.8% versus 28.8%. That intervention included a medication algorithm. In [Husain et al.](https://doi.org/10.1001/jamanetworkopen.2025.29427), symptom and adverse-effect scores informed treatment changes. Table 2 shows more visits during weeks 5–8 and 9–12 and higher mean doses from week 8 in the intervention arm. Neither intervention is interchangeable with requesting a PHQ-9 in general practice.

The Pakistan trial randomised 154 adults. Median time to response was two versus four weeks and median time to remission four versus eight. Both reported primary log-rank statistics yield p = .001 to three decimals. These are checks of the printed statistics, without reconstructing survival curves.

**The claim of greater symptom reduction at week 24 fails an internal check.** The abstract and Results pair t = 0.71 on 129 degrees of freedom with p < .001. The two-sided p for that t is **.479**. Even allowing rounding, p stays above .47. A two-sided p below .001 requires an absolute t above 3.3675. The [July 2026 correction](https://doi.org/10.1001/jamanetworkopen.2026.26785) addresses income and time since diagnosis in Table 1.

Table 3 gives mean reductions of 18.1 (16.4–19.6) and 17.0 (15.6–18.5). Interpreting these as ordinary independent group t intervals with the 64 and 67 observations in Table 2 gives an approximate standard error of 1.08 for the 1.1-point difference. Even the most favourable one-decimal rounding under that convention gives |t| below 1.15. We cannot determine the intended statistic or p without the original output. Table 2's final scores and Table 3's change scores are different comparisons.

At week 24 the printed response and remission p-values (.79 and .20) match two-sided Fisher exact tests on the counts. Pearson tests give .66 and .19. At week 12 both methods give response p just above .001 despite a printed <.001. Those discrepancies do not cross .05. The central difference is between reaching a threshold earlier and retaining a symptom advantage at the end.

[Check the trial statistics](score_trial.py) with SciPy. Both scripts verify hashes for published XML. The trials are a purposive comparison. No prevalence or pooled treatment effect is inferred.
