# Which trial results reach readers?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FREADME.md). Please use public evidence only.

[Study 329](STUDY329.md) reconstructs which improvements disappear under a stricter response criterion and checks the publication timeline.

[Can better records make a field look worse?](VISIBILITY.md) examines 514 depression psychotherapy trials and the limits of historical comparisons.

[Within-product comparison](WITHIN.md) checks whether trial visibility depends on the result even for the same antidepressant.

[Turner et al. 2022](https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1003886) released [104 trial classifications](https://doi.org/10.1371/journal.pmed.1003886.s012). We counted each trial once using their coding of regulator outcomes and journal portrayals. A trial is positive here by the authors' efficacy classification. These fractions do not measure the proportion of patients helped.

| Approval cohort | FDA-positive among eligible | FDA-positive among published | Portrayed positive among published |
|---|---:|---:|---:|
| Older | 37/74 (50.0%) | 36/51 (70.6%) | 47/51 (92.2%) |
| Newer | 15/30 (50.0%) | 15/24 (62.5%) | 17/24 (70.8%) |

In the newer cohort six nonpositive trials were absent under the study definition. Two more, desvenlafaxine 309 and 317, appeared together in a positive pooled analysis. That is one article and two trials. Pooling can increase power even when neither component reaches significance. The authors' classification concerns how the separate findings were presented. It does not establish that the pooled calculation was wrong.

The older cohort has a source discrepancy. The [2008 abstract](https://pubmed.ncbi.nlm.nih.gov/18199864/) implies 38 FDA-positive trials, 37 published, and three transparent nonpositive reports. The 2022 file gives 37, 36 and four respectively. Both imply 40 agreements among 74 eligible trials. Agreement alone misses this difference. The net change does not identify a particular trial or explain the change.

[Python](verify.py) checks the pinned Stata file against both six-cell tables, including the publication and agreement flags. [Lean](Real.lean) verifies totals, percentages and the ambiguity that remains when only published labels, eligible counts and the agreement percentage survive. Changing one missing label gives the same record with a different FDA-positive count. This hypothetical alternative is ruled out by the authors' detailed file.

The counts describe two stages of selection. They cannot assign responsibility to authors, sponsors or editors or establish the effect of a policy change. They use the authors' FDA coding. Independent adjudication remains open. For treatment effect sizes, the [separate reanalysis](../../paper/validity/RESULTS.md) uses the effect-size supplement with different coverage.

## Do both versions cover the same trials?

[The 2008 appendix](https://www.academia.edu/26859763/Supplementary_Appendix_N_Engl_J_Med_2008_Turner_) gives 73 effect-size rows in Table C. One row combines paroxetine CR 448 and 449. [Matching](roster.py) by formulation and trial code, with explicit aliases for leading zeros and fluoxetine severity, recovers all 74 older keys in the 2022 file. The two paroxetine trials have opposite FDA classifications in that file, despite sharing a positive publication. Keep one effect estimate for the pooled report and two keys when counting trials.

A separate linkage hazard appears in the accessible appendix transcription. Table A identifies number 23 as mild fluoxetine 62-a ([PMID 2236453](https://pubmed.ncbi.nlm.nih.gov/2236453/)) and 24 as moderate 62-b ([PMID 3496625](https://pubmed.ncbi.nlm.nih.gov/3496625/)). Table C instead puts moderate at 23 and mild at 24. Its FDA effect sizes are approximately 0.366 for moderate and 0.118 for mild. A join by row number reverses the severity contrast. [Lean](Real.lean) checks the swap and shows that reordering two unchanged labels cannot change their total. The appendix copy still needs a visual check against the publisher original.

The 2022 file codes the mild trial as nonpositive on both axes. The 1990 abstract reports little mean separation but highlights favourable response patterns. A title classifier would miss that distinction. Matching the roster rules out a simple change of trial membership under this crosswalk. The source of the net one-trial classification difference remains unresolved.

## Which fluoxetine linkage reproduces the standard errors?

We compared every Table A fluoxetine sample with every Table C estimate, separately for FDA and journal columns. For each multi-dose trial we summed the active groups and counted placebo once. The test assumes SE² = 1/a + 1/b + g²/[2(a+b−2)], where a and b are the active and placebo sample sizes. [Lean](Real.lean) uses exact integer inequalities for the printed SE rounding intervals and treats the displayed g as fixed.

| A number | FDA active/placebo | Journal active/placebo | Only C number fitting FDA | Only C number fitting journal |
|---|---:|---:|---:|---:|
| 21 | 22/24 | 22/26 | 21 | 21 |
| 22 | 181/163 | 185/169 | 22 | 22 |
| 23 mild | 309/56 | 299/56 | 24 | 24 |
| 24 moderate | 297/48 | 297/48 | 23 | 23 |
| 25 | 18/24 | 18/24 | 25 | 25 |

All ten matches are unique within their respective sets of five. Each column independently gives the same permutation, although the two columns draw on related evidence. This supports joining by severity in the available transcription. It cannot locate where the numbering discrepancy arose. Since the calculation squares g, it cannot verify the sign. Comparing these two trials also does not establish a patient-level treatment interaction with severity.

## Can precision identify a trial when its label is missing?

[The benchmark](precision.py) uses [Turner 2022 S7](https://doi.org/10.1371/journal.pmed.1003886.s018). We mask identifiers, reverse the order of candidate sample sizes and compare within each worksheet. The four sheets supply 29, 23, 12 and 12 usable estimates. These 76 rows reuse trials across analyses. This tests recovery within a workbook whose standard errors follow the assumed formula, not independent replication across publishers.

| Decimal places in g and SE | Unique by row | Forced by a one-to-one match | Exactly one wrong candidate if truth removed |
|---|---:|---:|---:|
| 6 | 76 | 76 | 0 |
| 5 | 76 | 76 | 0 |
| 4 | 74 | 74 | 2 |
| 3 | 46 | 49 | 17 |
| 2 | 4 | 10 | 12 |

A forced link appears in every complete assignment. We remove each selected edge and try matching again. No forced link contradicted the source order. The final column instead removes the true candidate separately for each query. At two decimals many queries have several wrong candidates, so fewer lone decoys do not imply better retrieval. A complete matching requires a closed roster. On an open corpus a unique hit alone cannot establish identity.

We rounded to nearest with ties to even, allowed both g and SE to vary over closed rounding intervals and added the original half-unit of six-place uncertainty when reducing precision. Without that last allowance the five-place test excludes one true match in each broad sheet. [The regression test](test_precision.py) preserves the FDA example, trial 223. With the allowance every true match survives at all five resolutions.

## Would a system that picked the largest placebo contrast give the same answer?

[The calculation](order.py) reuses the [existing random-effects estimator](../../paper/validity/turner.py) on the broad dose sheets in [S7](https://doi.org/10.1371/journal.pmed.1003886.s018). Each column gives a separate pooled Hedges’ g against placebo. These are different trial programmes. There is no head-to-head superiority test here.

| Input | Desvenlafaxine | Levomilnacipran | Vilazodone | Vortioxetine |
|---|---:|---:|---:|---:|
| All 29 available FDA estimates | .2420 | .3021 | .1582 | .2808 |
| FDA estimates for 24 represented trials | .2537 | .3021 | .2842 | .2808 |
| All 23 journal estimates | .3064 | .2928 | .2842 | .2920 |
| Journal except FDA-derived replacement for 309 and 317 | .2582 | .2928 | .2842 | .2920 |

Restricting FDA data to represented trials leaves levomilnacipran first. Starting with journal data, we replaced one publication unit at a time with its FDA counterpart (23 checks) or restored one missing FDA trial (five checks). Only restoring trial 223 or replacing the combined 309/317 estimate changed which drug came first. The latter moves desvenlafaxine from first to fourth. Restoring the two studies separately gives .2579 and the same order.

The [pooled paper](https://pubmed.ncbi.nlm.nih.gov/18545056/) used a repeated-measures model. [Turner et al.](https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1003886) describe the difference from the primary missing-data analysis and already report a post hoc synthesis of these trials. We reproduce the FDA pair at .1022 (95% CI −.0786 to .2829), compared with the S7 journal estimate .3532. The replacement changes several analysis features together. It does not establish which missing-data assumptions are preferable.

All four journal intervals include .30. The ordering is a stress test of a decision rule, not evidence to recommend a drug. These are deterministic perturbations, not 28 independent experiments. We have no evidence a deployed system actually used this rule.

## What survives all combinations of source choices?

[Joint sensitivity analysis](order_space.py) lets each of 23 journal units stand or be replaced by its corresponding FDA data. For 309/317 the replacement is the two separate FDA estimates. Each of five absent trials can be restored or left out. These 2²⁸ settings include repeated estimates and deliberately mixed sources. They are neither independent observations nor equally credible analyses.

| Pooling method | Attainable orders of four | Pairs that can reverse | Pairs reversible by ≥0.01 in both directions |
|---|---:|---:|---:|
| DerSimonian–Laird random effects | 10 of 24 | 5 of 6 | 3 of 6 |
| Fixed inverse variance | 7 of 24 | 4 of 6 | 3 of 6 |
| Equal weight per estimate | 18 of 24 | 6 of 6 | 1 of 6 |

For random effects, only levomilnacipran above vilazodone survives every choice. All three reversals that clear 0.01 involve desvenlafaxine. The cutoff was added after inspecting the ranges to distinguish near ties. It carries no clinical interpretation. Equal weighting is a stress test, particularly because pooling two trials into one report changes their weight.

The calculation enumerates the possibilities within each drug. Choices are independent across programmes by construction. For each proposed ascending order, choosing the smallest feasible next value leaves the most room for subsequent values. A [small brute-force test](test_order_space.py) checks this shortcut. [Lean](Real.lean) proves the pairwise extremum criterion conditional on independently attainable bounds. Python computes the numerical estimates from the released workbook. Sampling uncertainty and source rounding are outside this sensitivity analysis.

## How much of that movement clears sampling noise?

[The screen](order_noise.py) divides each difference in pooled placebo contrasts by the square root of the sum of the two estimated variances, assuming independent programmes. This is an indirect comparison with a normal reference, without adjustment for searching, trial populations or estimation of heterogeneity. The largest absolute z among six pairs under four uniform rules was as follows.

| Rule | Random effects (DL) | Fixed inverse variance |
|---|---:|---:|
| Journals only | 0.2781 | 0.5119 |
| Journals plus all missing FDA trials | 1.9592 | 2.1084 |
| FDA estimates for represented trials | 0.7449 | 0.9070 |
| All available FDA estimates | 1.9211 | 2.2586 |

Under DL, only desvenlafaxine versus vilazodone could reach an absolute z of 1.96 anywhere in the joint source space. Every crossing kept the journal analysis of 309/317 and included all four vilazodone dose-finding trials 245–248. Adding those four alone to the journal evidence gives 2.1623. Also restoring desvenlafaxine 223 yields 1.9592. The latter rounds to 1.96, so the comparison uses unrounded values. The four additions change the phase mix as well as reporting coverage ([FDA tables and prior checks](../../paper/validity/COVERAGE.md)).

These conditions are necessary within the DL grid, not sufficient or universal. Under fixed weighting two pairs can cross, including levomilnacipran versus vilazodone under the full FDA rule. No pair clears the cutoff in both directions under either method. Threshold crossings after searching are not confirmatory tests. This exercise establishes sensitivity to evidence assembly, without establishing intent or clinical superiority.

## How often can a search cross the threshold under equal effects?

[The paired null experiment](coverage_null.py) fixes the 23 journal estimates as reporting units and lets each of five additional FDA-only estimates enter or stay out. The two trials reported together stay together throughout. This isolates 32 coverage policies within the larger source space. It uses no alternative estimate for an already represented trial.

For each of 100,000 replicates per scenario we draw one independent normal contrast per unit with common mean zero and variance equal to its S7 squared standard error plus τ². The same draw follows that unit through every policy. We refit random effects in each programme using DerSimonian–Laird and screen the absolute indirect z. The named pair is desvenlafaxine versus vilazodone, chosen after viewing the real results and held fixed in the simulation.

| Assumed between-trial SD τ | Named pair, journals | Named pair, add all five | Named pair, search coverage | Six pairs, journals | Six pairs, search coverage |
|---|---:|---:|---:|---:|---:|
| 0 | 3.54% | 3.43% | 12.79% | 14.68% | 29.46% |
| .10 | 8.64% | 6.24% | 23.50% | 28.02% | 47.49% |
| .20 | 13.69% | 7.49% | 31.20% | 36.02% | 56.75% |

Entries are frequencies of at least one |z| ≥ 1.96 in each search. At τ = 0, varying coverage alone adds 9.25 percentage points for the named pair and 14.78 points when searching six pairs, relative to journals alone. The observed maximum in this restricted search was 2.16229. Equal-mean simulations met or exceeded that maximum in 20,006, 37,530 and 47,441 replicates respectively. Monte Carlo standard errors for individual proportions are at most 0.16 percentage points.

The fixed-policy columns matter. At larger τ the nominal screen itself exceeds 5% in these small programmes, before selection. This is a model-based stress test conditional on the observed standard errors, publication structure and hypothetical heterogeneity. Selection into publication is not simulated. Study phases and patient differences are not modeled. These frequencies cannot estimate how often researchers search, how often published findings are false, or a confirmatory p-value for a search chosen after inspecting the data.

## Does a search correction work on new data?

[The calibration check](calibration.py) uses the 32 coverage policies above. It sets a separate cutoff for each statistic and assumed τ from 20,000 independent null replicates. The cutoff is the 19,001st smallest value. Rejection requires a strictly larger value. For a continuous exchangeable next draw the unconditional exceedance probability is 1,000/20,001. This averages over calibration samples. A particular fitted threshold need not yield exactly 5%.

For the maximum over all six pairs and coverage policies, the observed 2.1623 falls below all three cutoffs. Each row below uses 40,000 fresh null draws. Columns change only the calibration assumption. Cells count at least one false alarm anywhere in the search.

| Simulated τ | Trained at 0 (2.741) | Trained at .10 (3.365) | Trained at .20 (4.120) |
|---|---:|---:|---:|
| 0 | 1,986 | 315 | 27 |
| .10 | 6,546 | 2,249 | 444 |
| .20 | 10,430 | 5,143 | 2,007 |

For a separate power check, we added 0.20 to every simulated desvenlafaxine contrast with all other means fixed at zero. This is an illustrative effect, not an estimate. We reused each test draw's noise across the alternative and null. The comparison with vilazodone was fixed for the simulation. Each strategy uses its own matched two-sided cutoff for that pair. The last column corrects for searching 32 coverage choices, without searching other pairs.

| Simulated τ | Journals only | Add all five | Search coverage |
|---|---:|---:|---:|
| 0 | 26,430 | 35,651 | 34,364 |
| .10 | 14,794 | 25,675 | 21,798 |
| .20 | 6,318 | 12,211 | 8,670 |

These are detections out of 40,000. For the same columns, matched null rejection counts were 1,990 / 1,924 / 1,932 at zero, 2,116 / 2,168 / 2,089 at .10 and 1,952 / 1,938 / 1,873 at .20. The complete-coverage rule wins in these simulations, which assign the same expected effect across phases within each drug. The advantage need not hold when dose-finding and confirmatory trials target different effects. The true τ is unknown. The simulated cutoffs are diagnostics for this workbook and model, not a correction for every choice made in this research project.

### Which vilazodone trials answer the question?

[Turner S7](https://doi.org/10.1371/journal.pmed.1003886.s018) stores trial 247's
dose as 20 May 2021 in broad FDA C18 and journal E17. The [FDA review, Table 2](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2011/022567Orig1s000SumR.pdf#page=9)
gives 5–20 mg/day. [The audit](phase_target.py) substitutes that text in memory
and verifies that both extracted effect tables remain identical.

For the broad FDA set, pooled Hedges' g (DerSimonian–Laird, nominal 95% CI)
is 0.158 (0.050–0.266). Dropping 247 as a parsing failure would give 0.156
(0.027–0.285). Restricting to the two phase III trials gives 0.284
(0.150–0.419). The four phase II studies represented here give 0.064
(−0.060–0.188). FDA also lists study 244, absent from this set.

The phase restriction changes the question. Dose and design also vary.
These contrasts cannot establish a causal phase effect, selective intent,
or which patients benefit. The six-trial estimate includes the two late
trials, so those estimates are dependent.

#### When does pooling hurt estimation of the phase III mean?

Compare the disjoint phases directly. Assume independent trial effects with
phase-specific means, known sampling variances and a common within-phase
between-trial SD τ. Fix τ by scenario. These are exploratory normal intervals
with no adjustment for selecting this comparison after seeing the data.

| Assumed τ | III minus II, g (95% interval) | Break-even absolute true gap | Pooled / III-only MSE if true gap = 0.20 |
|---:|---:|---:|---:|
| 0 | 0.220 (0.037 to 0.403) | 0.093 | 2.94 |
| 0.1 | 0.220 (−0.029 to 0.470) | 0.127 | 1.88 |
| 0.2 | 0.220 (−0.166 to 0.606) | 0.197 | 1.02 |

Let A and B sum inverse variances 1/(SE² + τ²) in II and III respectively.
For true phase difference δ, pooling gives mean squared error
1/(A+B) + [Aδ/(A+B)]² against the phase III mean. Phase III alone gives
1/B. Pooling hurts precisely when |δ| exceeds √(1/A + 1/B), the standard
error of the contrast. The code checks equality from individual trial weights.

Every interval includes gaps on both sides of its break-even point. Even
the first row, which excludes zero, leaves the better estimator unresolved.
The last column illustrates a hypothetical true gap. Substituting the noisy
observed gap for truth would inflate the expected squared bias estimate.

[PhaseRisk.boundary](Real.lean) verifies all three risk comparisons, including
ties, after clearing denominators. For integer precisions A,B and δ²=p/q,
multiply the two MSEs by B(A+B)²q. For rational precisions first multiply
both by a common denominator D and divide δ² by D, which scales both risks
by 1/D. The theorem checks the algebra conditional on the risk formulas.
It cannot verify independence, the choice of target or the assumed variances.

### Can eligibility move the estimate even with complete journal coverage?

[Enumeration](dose_visibility.py) uses [S7](https://doi.org/10.1371/journal.pmed.1003886.s018)
narrow-sheet membership only to choose trial IDs. Keep broad FDA effects and
standard errors throughout, refitting the random-effects model per subset.
All 12 narrow IDs have journal representation. For the rest, count the joint
309/317 report as covering both trials. The last column counts subsets of the
same size within drug giving at least the retained mean (tolerance 1e−12).

| Drug | Other IDs represented | Retained IDs | All g | Retained g | Same-size range | At least as high |
|---|---:|---:|---:|---:|---:|---:|
| Desvenlafaxine | 6/7 | 2 | .242 | .297 | .094–.362 | 6/36 |
| Levomilnacipran | none outside | 5 | .302 | .302 | .302–.302 | 1/1 |
| Vilazodone | 0/4 | 2 | .158 | .284 | .010–.284 | 1/15 |
| Vortioxetine | 6/6 | 3 | .281 | .381 | .062–.578 | 17/84 |

Vortioxetine shows a +.100 shift with all nine trials represented. This
particular shift requires neither missing reports nor changes to individual
trial estimates. For vilazodone the journal set and narrow set coincide at
the highest pair. Their contributions cannot be separated by these counts.
The reference subsets ignore clinical eligibility. Their ranks describe
sensitivity, without a random selection model or a test of intent.

### How much changes inside the retained trials?

[Turner et al., Methods and Discussion](https://doi.org/10.1371/journal.pmed.1003886)
disclose ambiguity in label wording and report both a broad primary analysis
and a stricter sensitivity analysis. They discuss selection on dose success.
The following calculation breaks down that published sensitivity.

| FDA estimates | All broad | Retained IDs, broad arms | Narrow arms | Change from g inputs | Change from SE inputs |
|---|---:|---:|---:|---:|---:|
| Vortioxetine | .28080 | .38102 | .45267 | +.07199 | −.00034 |
| Desvenlafaxine | .24204 | .29740 | .29612 | −.00151 | +.00022 |

In S7, vortioxetine 315 and 13267A drop 15 mg and 316 drops 10 mg.
All three keep 20 mg. Active counts fall from 894 to 446 and placebo
counts stay at 466. All three g values increase. Of the total +.17187,
+.10022 comes from changing trial membership first and +.07165 from
changing inputs within those trials. On the journal sheets the latter
step moves .39806 to .47538. The sources share trials.
Desvenlafaxine 332 and 333 drop 100 mg and keep 50 mg, with opposite
changes in g. Neither other drug changes inputs on retained IDs.

[decompose](dose_visibility.py) averages the two orders of updating effects
and standard errors on fixed IDs, refitting heterogeneity at every step.
Mixed inputs are arithmetic checks, not observed arms. This split depends
on the pooling method. It cannot establish comparative efficacy of doses
or show that the authors chose a rule because of its result.

### What would a system reading only the US efficacy table recover?

[US Trintellix label, sections 2.1 and 14, Table 5](https://www.dailymed.nlm.nih.gov/dailymed/getFile.cfm?setid=cb1e9df4-dd74-4073-9d78-bb55593dd000&type=pdf)
describes starting at 10 mg and increasing to 20 mg as tolerated.
The efficacy table includes other doses. The review's 20 mg sensitivity
subset and the table answer different questions.

[Matching code](label_link.py) compares dose sets, summed active N and
placebo N with [S7](https://doi.org/10.1371/journal.pmed.1003886.s018).
Studies 1–5 uniquely match 11492A, 305, 13267A, 315 and 316 respectively
within this workbook. Elderly study 6 has no match and stays outside the
comparison. These are inferred links, not shared registry identifiers.

| Broad FDA inputs | Trials | Pooled g (nominal 95% interval) |
|---|---:|---:|
| All workbook vortioxetine trials | 9 | .281 (.130 to .431) |
| Matches to Table 5 | 5 | .438 (.266 to .610) |
| Remaining 303, 304, 317 and 11984A | 4 | .086 (−.010 to .182) |

The smallest matched g (.202) exceeds the largest unmatched g (.164).
Holding the workbook effects fixed, a table filter raises the pooled estimate
by .157. These are our random-effects calculations. The label reports
scale-specific contrasts and explicitly mentions two unsuccessful US 5 mg
studies outside the table. It presents evidence establishing efficacy.
A system treating that table as an exhaustive trial census would lose
information already present in the surrounding text. The exercise does
not establish actual prescribing impact or intent.

### What can Table 5 alone estimate?

The 56% relative increase above requires S7 effects. It measures a change
in coverage and does not predict an AI's output. [Label-only calculation](label_only.py)
uses [DailyMed HTML Table 5](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=cb1e9df4-dd74-4073-9d78-bb55593dd000)
Studies 1, 3, 4 and 5. Studies 2 and 6 use HAMD-24 and stay separate.
Each included study gets equal weight and each of its two doses gets half.
The mean drug minus placebo change is −4.2875 MADRS points. The mean
higher minus lower dose difference is −1.025 points. Dose pairs vary.

| Assumed correlation of comparisons sharing placebo | SE of mean | SE of higher minus lower |
|---:|---:|---:|
| 0 | .432 | .863 |
| .25 | .483 | .748 |
| .50 | .529 | .610 |
| .75 | .571 | .432 |

For contrast SEs x and y approximated from rounded unadjusted interval
widths divided by 3.92, covariance contributes +2ρxy to the variance of
their sum and −2ρxy to that of their difference. The shared placebo
cancels in the difference. These scenarios hold the four studies fixed,
assume independent studies and omit between-study sampling variation.
The table does not give the exact covariance. A nominal normal interval
for the difference includes zero at .50 and excludes it at .75. Selecting
a correlation after observing this would be another analysis choice.
Neither the mixed dose pairs nor these assumptions support dose advice.

#### Does the shared placebo alone explain a significant dose difference?

Use the arm-specific SEs of adjusted changes from the same Table 5.
Under independent fitted arm means, two comparisons against the same
placebo have covariance equal to its variance. This implies contrast
correlations .500, .500, .441 and .470 in studies 1, 3, 4 and 5.
The placebo cancels when subtracting the two contrasts. The higher
minus lower estimate is −1.025 MADRS points (SE .630, approximate
normal 95% interval −2.260 to +.210).

Even allowing independent rounding errors of ±.05 on each printed
contrast and arm SE, the absolute z statistic cannot exceed 1.892 in
this model. [The check](label_only.py) increases the absolute sum of
differences by .40 and uses the smallest possible active-arm SEs.
The squared comparison with 1.96 uses integers. This is a conservative
bound because rounding errors need not be jointly attainable.

Randomisation does not guarantee independent fitted means when model
parameters are shared. With the displayed values, a common correlation
between the two fitted active means of about .311 would reach the 1.96
boundary. This differs from the correlation of placebo contrasts above.
The actual fitted covariance remains unknown. The .75 contrast scenario
is a stress test and would require more than just shared controls under
the displayed independent-arm benchmark.

#### Can the printed numbers rule out one of the two answers?

[Exact arithmetic check](arm_witness.py) constructs two positive-definite
covariance matrices per study for the fitted lower, higher and placebo
means. Both reproduce the printed adjusted changes, arm SEs, placebo
differences and unadjusted interval endpoints for the four MADRS studies
under a normal 1.96 multiplier and rounding to tenths. The unrounded
means are identical across constructions. Their small departures from
printed centres explain the difference from −1.025 above.

| Assumed correlation between fitted active means | Higher minus lower | Nominal 95% interval |
|---:|---:|---:|
| 0 | −1.01875 | −2.254 to +0.216 |
| .40 | −1.01875 | −1.976 to −0.062 |

Each placebo contrast constrains an active–placebo covariance through
Var(A−P) = Var(A) + Var(P) − 2 Cov(A,P). Neither contains Cov(A,B)
between the two active means. The script checks all leading principal
minors and compares squared statistics with rational arithmetic.
Only Cov(A,B) varies between constructions. Obtaining the SE of the
direct active comparison per study would resolve this variance ambiguity
for the specified independent-study average.

These examples establish ambiguity under summary-level constraints.
They do not establish that either matrix came from the trial models,
that both are equally plausible, or that a multiplicity-adjusted
comparison would pass. The label's significance markers concern placebo
comparisons. This exploratory mixed-dose question is ours.

[ArmContrast](Real.lean) checks the decision in units of 1/800 MADRS point.
Even granting the exact contrast magnitude and summed marginal variance,
the aggregate record permits opposite decisions. The Python checks above
connect both integer examples to the richer printed summaries. Lean proves
that the exact magnitude and direct contrast variance suffice for this
two-sided nominal test across the model (nonnegative summed covariance,
positive contrast variance). Rounded estimates alone need a rounding audit.
The formalisation does not infer model feasibility from a published table.

### Can two pooled placebo comparisons replace a published active comparison?

[PMID 34657638](https://doi.org/10.1017/S1092852921000936), Methods and
Results around Table 2, reports a week-eight comparison of 20 vs 10 mg
in a six-study programme selected for a 20 mg arm. The paper describes
study-level repeated-measures analyses and random-effects pooling.
It gives −4.32 and −3.11 MADRS points against placebo, respectively,
and −1.03 for 20 vs 10 mg (nominal P below .05). The latter resembles
the earlier label exercise numerically but concerns a different dose
question and study set. It supplies no missing per-study covariance
for our four mixed-dose comparisons.

[Contrast check](contrast_loop.py) subtracts the two placebo results.
The implied −1.21 differs from the reported active contrast by −.18.
Even allowing nearest-hundredth rounding on all three inputs, the signed
residual lies between −.195 and −.165. These three estimates cannot be
differences of one common set of fitted means with identical weights.

A synthetic two-study example reproduces all three values exactly by
giving just one study both doses. This proves a possible explanation.
Establishing the actual explanation requires contrast-specific study
membership and weights. Keep each contrast as a separate graph edge.
Do not substitute −1.21 for the authors' −1.03 or treat non-additivity
alone as evidence of error.

The authors use one point as a clinical relevance benchmark between
active treatments. Their point estimate clears it by .03. A test against
zero does not test whether benefit exceeds one point. The disclosures
identify Lundbeck and Takeda trial sponsorship and three Lundbeck
employees among the authors. These are provenance facts, with no
inference here about why a method was chosen.

#### Which studies actually compare both doses?

[Table 2](https://doi.org/10.1017/S1092852921000936) resolves membership
for the placebo analyses above. [Repooling](dose_margin.py) the rounded
contrasts with DerSimonian–Laird gives −3.108 for 10 mg (four studies)
and −4.318 for 20 mg (six). NCT01140906 and NCT01153009 lack 10 mg.
This explains why subtracting the two pools is unsafe.

Positive values below favour 20 mg. Subtracting within each study gives
1.45, 2.00, −.02 and .41 points in script order. Assuming correlation .5
between shared-placebo contrasts gives a pooled 1.023 (nominal normal 95%
interval .036 to 2.010). At .4 and .6, intervals are −.059 to 2.104 and
.069 to 1.956. All include one. These are sensitivity reconstructions
using rounded data, not the original model. At .5, omitting one paired
study at a time gives .894, .555, 1.338 and 1.220. Two of four estimates
fall below the benchmark. All studies remain in the main estimate.

The one-point rule cites [reference 21](https://pubmed.ncbi.nlm.nih.gov/19357527/)
and [reference 22](https://pubmed.ncbi.nlm.nih.gov/25650503/). The former
abstract describes escitalopram comparisons using at least two points
alongside response or remission. The latter tested noninferiority to
venlafaxine with a 2.5-point margin. Neither abstract validates one point
for this dose escalation. Full-text rationale remains to be checked.

#### Where did the one-point rule travel?

The abstract check above missed a rationale. The indexed discussion of
[Wang et al., p. 10](https://www.tandfonline.com/doi/pdf/10.1185/03007995.2015.1014028#page=10)
proposes one point in light of a drug–placebo separation around two.
The 2.5-point noninferiority margin answers a different question.
An [earlier review](https://pmc.ncbi.nlm.nih.gov/articles/PMC3056172/)
explicitly describes halving the drug–placebo benchmark as a proposal.
Its reference 44 points to Montgomery and Möller. Their full text remains
unchecked. These passages support precedent for a convention. They do
not demonstrate patient-anchored validation for a dose increase.

[Clinical benefits, p. 2](https://doi.org/10.1017/S1092852923002249)
attributes the 1.03-point result to the earlier analysis (ref 26) and
the one-point criterion to Montgomery and Möller (ref 33). Its Methods
list the same six NCT IDs as Table 2 of the earlier paper. Thus the
quoted result contributes zero new randomized trials. Separate outcomes
in the later publication may still add information. Matching identifiers
does not establish identical analysis populations.

[Claim links and overlap check](margin_chain.py) distinguish threshold
citations from estimate citations. Reference numbers were checked in
Crossref publisher metadata and the review XML. The Wang passage was
available as an indexed excerpt, not a complete review of the PDF.

### Does the caveat survive in material for clinicians?

The [US manufacturer page](https://www.trintellixhcp.com/clinical-data)
describes six short-term studies with at least one successful dose each.
Immediately before the table it acknowledges two additional unsuccessful
US 5 mg studies, as does [label section 14](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=cb1e9df4-dd74-4073-9d78-bb55593dd000).
A featured clinician quotation describes the six. It is accurate within
that scope. Retrieving the quotation alone misses the qualification.

[Retrieval fixture](scope_check.py) checks passage coverage and repeated
mentions of the same study groups. Six plus two describes what these
passages discuss. It is neither a census nor an estimate of the probability
a trial succeeds. This manually curated example tests downstream counting.
It does not measure how often a live retrieval system loses the caveat.

The [Canadian review, Table 56](https://www.ncbi.nlm.nih.gov/books/NBK564553/table/cl.app6.tab1/)
lists two points for MADRS. The [2020 reimbursement recommendation](https://www.ncbi.nlm.nih.gov/books/NBK563051/)
predates the 2021 online pooled paper. It cannot demonstrate adoption of
that paper's one-point criterion. Neither the clinical page's short-term
summary nor the earlier Canadian decision establishes guideline adoption
of the threshold. Repetition in research articles is the supported claim.

### Does lexical retrieval find the qualification?

[Six fixed queries](scope_rank.py) against the live HTML of the
[clinician page](https://www.trintellixhcp.com/clinical-data) and
[US label](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=cb1e9df4-dd74-4073-9d78-bb55593dd000).
Ranks are one-based. The target is the specific sentence reporting the
two unsuccessful studies. The two pages describe the same evidence.

| Query subject in script order | Clinician rank | Label rank |
|---|---:|---:|
| Short-term efficacy | 151 | 16 |
| Effectiveness in depression | 120 | 32 |
| Randomized studies versus placebo | 4 | 4 |
| Number showing superiority | 37 | 41 |
| Any studies failing to show effectiveness | 1 | 1 |
| US failures at 5 mg | 1 | 6 |

For the first four prompts across two pages, the top three retrieved the
target 0/8 times. Taking one neighbour on either side of each hit found
it 3/8 times, versus 2/8 using the top nine. For the last two prompts the
same strategies found it 3/4, 3/4 and 4/4 times. Budgets match in block
count for the expanded strategies, not token count.

BM25 (k1 1.2, b .75) ranks HTML text blocks separately per source, with
document order breaking ties. Images, table cells outside the specified
blocks and rendered layout are excluded. These are exploratory, deliberately
contrasting queries selected with knowledge of the caveat. They measure
retrieval of one passage, not factual accuracy of generated answers, whether
every question needs that passage, or a rate across medicines.

Normalized block SHA-256 at observation (source HTML may change)

* Clinician, 298 blocks, target index 21, `8e99dd17d400eef18b9c4c87bc8969c26956cd3ccb34da9b88994d22d5473b75`
* Label, 842 blocks, target index 531, `11a1abbfb2a1b7965458de6f9b4b1db3401b430ff02dfdb24590efa514528c2c`

### Was the loss directional?

[Paired check](scope_pair.py) reuses the same questions and top-three
budget. It also tracks the statement that at least one dose beat placebo
in each highlighted study. On the clinician page both the summary and
quotation count. On the label the statement about studies 1–5 and the
two-study qualification occupy one block. Only these anchor passages
are scored. Other text may address the question.

| Source and segmentation | Four general questions in order | Two failure questions |
|---|---|---|
| Clinician original | positive, neither, positive, neither | caveat, both |
| Clinician joined | neither, neither, both, neither | both, both |
| Label original | neither, neither, neither, neither | both, neither |
| Label split | neither, neither, caveat, neither | caveat, caveat |

The original 0/8 caveat hits therefore include six misses of both targets.
Only two searches returned the positive passage alone. Joining clinician
blocks 19–21 keeps the intervening adverse-reaction text. Splitting label
block 531 immediately before the two-study qualification separates the
claims. The script checks identical token sequences and reranks the whole
source. Lengths, document frequencies and the number of tokens returned
can change. The interventions use prior knowledge of the passages, so
they diagnose sensitivity to segmentation and do not estimate performance
of an automatic repair on unseen documents.

### Does the apparent direction survive equal text budgets?

[Boundary sweep](scope_offset.py) partitions the same normalized source
words into 80-word passages at every offset 0–79. Rank each partition
anew and take exactly 240 words per query, clipping the final hit as
needed. Score a target only when the union of retrieved source positions
contains its full anchor span. This permits adjacent retrieved fragments
to reconstruct an anchor and does not require them to be returned in order.

| First four general queries × 80 offsets | Positive only | Caveat only | Both | Neither |
|---|---:|---:|---:|---:|
| Clinician page | 70 | 67 | 80 | 103 |
| Label | 24 | 96 | 22 | 178 |

For the first efficacy question alone on the clinician page, 45 offsets
return just the positive anchor, 6 just the qualification and 29 both.
On the label those counts are 23, 46 and 11. The original positive-only
pattern does not generalize across partitions. This comparison changes
the retrieval unit and scoring rule from the HTML block test. The clinician
page has two positive anchors (19 and 11 words) and one 19-word caveat.
The label has one 11-word positive anchor and a 20-word caveat. Coverage
of those spans does not guarantee full context. Offsets are dependent
perturbations of two texts, not independent clinical observations.

### Can a dose qualification disappear before retrieval?

The [Pristiq label](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0f43610c-f290-46ea-d186-4f998ed99fce)
distinguishes efficacy against placebo from incremental benefit above
50 mg. The highlights put this qualification in a definition description
(`dd`). The original parser omitted that occurrence. Sections 2.1 and
14 still supply two related qualifications in ordinary paragraphs.

[Transfer check](pristiq_scope.py) changes the drug names in the first four
questions and adds two dose prompts. It compares the frozen parser with
a subclass including all dd elements on the same HTML. Each row covers
80 dependent offsets and exactly 240 words per search. Positive anchors
refer to general efficacy and caveat anchors to incremental benefit.
They can both be true. Complete anchor coverage is a retrieval diagnostic.

| Prompt group | Parser | Positive only | Caveat only | Both | Neither |
|---|---|---:|---:|---:|---:|
| Four general prompts | Original | 65 | 2 | 31 | 222 |
| Four general prompts | With dd | 71 | 2 | 41 | 206 |
| Increase from 50 to 100 mg | Original | 38 | 0 | 0 | 42 |
| Increase from 50 to 100 mg | With dd | 13 | 0 | 0 | 67 |
| Additional benefit at higher doses | Original | 0 | 16 | 64 | 0 |
| Additional benefit at higher doses | With dd | 0 | 17 | 63 | 0 |

The expanded parser recovers the highlights anchor in 67/80 searches
for the last prompt, zero for the numeric question. All three caveat
anchors together still miss every numeric search. Including dd changes
the indexed vocabulary and passage boundaries. The two dose prompts
also differ in drug name and wording, so this does not isolate a numeric
effect. The anchors were reviewed before the run. This is one more drug,
not a blinded prevalence estimate or evidence of a clinical decision.

Normalized word hashes for the two parser versions

* 12,550 words, `79816ee9be90166d0be54e3fc35c7338cb6ee240c0947f21fa760430056add4c`
* 14,838 words, `3b94187b7ce6d3b02ff2d1c1c44c0ad5ee7aa85f03c464a3e055b6cb8a4d10f7`

[How often do symptom and functional remission disagree?](REMISSION.md)

[Can an early setback and later functional recovery coexist?](PSYCHOSIS.md)

[How much does the recovery rule change the verdict?](NHS.md)

[Which psychotherapy results stayed out of print?](NIH.md)

[What can a change in circumstances tell us about depression?](AGENCY.md)
