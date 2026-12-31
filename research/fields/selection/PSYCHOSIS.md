# Can an early setback and later functional recovery coexist?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FPSYCHOSIS.md). Please use public evidence only.

After remission from first-episode psychosis, [the original trial](https://pubmed.ncbi.nlm.nih.gov/17503973/)
reported more relapses under guided reduction or discontinuation than
maintenance (43% versus 21%) during the 18-month comparison, with no
observed functional advantage then. This comparison concerns an assigned
strategy. Many participants did not stop medication. Subsequent treatment
was at clinicians' discretion.

[Seven-year follow-up, Table 2](https://doi.org/10.1001/jamapsychiatry.2013.19)
reports remission over the preceding six months among 103 participants.
The [author's thesis, p. 157](https://pure.rug.nl/ws/portalfiles/portal/1297627358/L.Wunderink_thesis.pdf#page=157)
gives the 65 and 63 denominators used here for the 128-person cohort.
The thesis also describes 27/65 early relapses, which rounds to 42%,
whereas the journal abstract reports 43%. We leave this discrepancy
unresolved and use no early relapse counts in the bounds.

| Year seven | Early reduction (52 seen) | Maintenance (51 seen) | Observed gap, pp | All 128, gap bounds, pp |
|---|---:|---:|---:|---:|
| Symptom remission | 36 | 34 | +2.56 | −17.63 to +21.42 |
| Functional remission | 24 | 10 | +26.55 | +2.00 to +41.05 |
| Both, defined as recovery | 21 | 9 | +22.74 | −1.03 to +38.02 |

[Enumeration](psychosis.py) and [Lean](Real.lean), namespace PsychosisFollowup,
ask how the descriptive ordering changes if every unobserved participant
can count as a success or failure. For recovery, only zero successes among
13 absent from reduction and all 12 absent from maintenance erase the lead.
These possibilities have no assigned probabilities. One nonparticipant
died. Counting death as failure rules out that reversal if the death was
in maintenance. We do not assign it to an arm. Functional remission remains
higher under every completion. These are finite-cohort bounds, not confidence
intervals or evidence that the population effect must have that sign.

The early relapse and later recovery outcomes are not complements.
Their margins cannot show whether an individual who relapsed later
recovered, whether relapse helped anyone, or whether a defensive mechanism
changed. At seven years all three observed differences point the same way.
A change in the preferred strategy across time also changes the outcome.

## Does a second trial settle the interpretation?

[HAMLETT](https://pubmed.ncbi.nlm.nih.gov/41032294/) randomized 347 people.
Early reduction again increased first-year relapse risk (OR 2.84, 95% CI
1.08–7.66) and reduced quality of life. Patient-rated functioning
(WHODAS-2, primary) showed no detected time-by-group interaction.
Researcher-rated functioning (GAF, secondary) favoured early reduction
at years three and four. The year-four estimate was +6.13 points
(95% CI 2.03–10.22). Doses were comparable from one year onwards.
There were three confirmed suicide deaths versus one, too few to
attribute the difference to the assigned strategy.

This supports an early risk signal and a later observer-rated signal.
It does not independently reproduce the seven-year joint endpoint.
Different scales and raters can capture different aspects of functioning.
A difference in significance alone cannot establish disagreement between
raters. A responsible decision record should keep primary and secondary
outcomes, time windows, patient perspective and treatment exposure separate.
No prescribing rule or institutional motive follows from this comparison.

## What must happen after year two to reverse the economic ranking?

[HAMLETT economic evaluation, Methods and Table 3](https://doi.org/10.1111/acps.70152)
uses the same trial. It compares **early** reduction against maintenance
over 24 months. A later clinical advantage on GAF falls outside this
window. EQ-5D-5L with Dutch tariffs defines the utility measure. The
authors explicitly discuss autonomy, side effects and subjective recovery
as potential omissions. Neither the clinical nor economic paper converts
the later GAF difference into quality-adjusted life years (QALYs) here.

At €50,000 per QALY, [the arithmetic check](hamlett.py) reconciles all
eight reported incremental net monetary benefits with the precision of
the printed costs and effects. This checks internal arithmetic only.

| 24-month analysis | Incremental net benefit per participant | Extra discounted QALYs after month 24 to tie if later costs equal |
|---|---:|---:|
| Societal | −€27,430 | 0.54860 |
| Healthcare | −€24,509 | 0.49018 |
| Winsorized costs | −€9,366 | 0.18732 |

All six whole-sample scenarios favour maintenance at the reported means.
The base estimate of incremental cost is €23,563 (95% CI −€28,682 to
€74,097). The authors estimate about a 9% probability of cost effectiveness
for early reduction at that price. The female subgroup's +€669 combines
estimated savings with lower QALYs, both intervals crossing zero.
This is no basis for a subgroup treatment rule.

[Lean, EconomicHorizon](Real.lean) gives the joint threshold. If q is
additional discounted milli-QALYs, c additional cost and r a downward
correction to the earlier incremental cost, the base ranking reverses
exactly when 50q + r > 27430 + c. Values are per participant in the same
price year and discount frame. These are point-estimate break-even
conditions, not forecasts or confidence limits.

The missing-data section assigns zero utility after death and describes
post-death costs for four reduction participants as four times the last
observed value to proxy end-of-life costs. Table 3 has no isolated toggle
for that assumption. In a simple unadjusted mean over 168 participants,
holding effects fixed, removing €1,152,060 **on average per affected case**
would be needed to tie the base result through those four cases alone.
This scale calculation cannot estimate actual influence under the paper's
adjusted regression, interpolation or imputation. A genuine test would
refit with documented terminal costs and zero subsequent costs, preserving
the deaths and utility losses. Do not conflate deaths in this economic
analysis with suicide counts at a different horizon.

The evidence here cuts against a simple story that changing the payer
perspective flips the decision. What changes sharply is the size of the
later benefit required when extreme costs are limited. There is no evidence
here that a payer chose the endpoint or changed policy because of this paper.

## What did the economic record preserve?

The [published HAMLETT protocol](https://doi.org/10.1186/s13063-019-3822-5)
specifies follow-up visits through month 48 and describes cumulative
economic outcomes over follow-up. It proposes **two** analyses, cost per
WHO-DAS functional recovery and cost per QALY. It does not give a separate
numeric economic horizon in that passage. [The economic article](https://doi.org/10.1111/acps.70152)
explicitly reports 24-month cost utility. Its patient-rated clinical
trajectory elsewhere cannot substitute for cost per functional recovery.
We have not located that separate analysis or established whether the
plan was amended. This is a coverage gap between documents, not proof
of selective suppression.

The economic Methods report incomplete forms for 55 reduction and 59
maintenance participants and use of a later utility carried backward.
Table 1 labels its values before imputation and lists only 18 and 28
missing at baseline respectively. If all 114 forms were missing baseline
utility, at least 68 would need reconciliation. The passage does not
establish that all were baseline forms. Resolving this requires visit-level
counts before and after that first replacement, separately from subsequent
chained imputation.

### Month 24 only

[Reconstruction](hamlett_record.py) combines utility missingness in Table 1,
observed costs in Table 2 and joint missingness in Methods. It assumes a
common participant frame and matching definitions of observation.

| Strategy | Both observed | Utility only | Cost only | Neither |
|---|---:|---:|---:|---:|
| Maintenance | 79 | 1 | 0 | 99 |
| Early reduction | 94 | 3 | 3 | 68 |
| Total | 173 | 4 | 3 | 167 |

These are visit counts, not permanent dropouts. The observed utility
difference is .792 − .877 = −.085. For a sensitivity check, assign
missing reduction utilities their arm mean plus d and missing maintenance
utilities their mean minus d. Using the printed means as exact and
steps of .001, the first positive difference occurs at d = .088 when
all missing values vary. If four reduction deaths are among the 71 missing
and held at zero, it takes d = .110. [Lean](Real.lean) verifies the
second threshold through d = .208. At d = .120 in that scenario the
difference is +.0104. The location of deaths in these counts is assumed.

This is a stress test of unobserved outcomes, with no probability assigned
to either scenario. It is not a reconstruction of the authors' imputation,
a refit of adjusted QALYs or a reversal of the economic decision.
