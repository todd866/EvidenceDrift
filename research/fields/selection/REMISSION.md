# How often do symptom and functional remission disagree?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FREMISSION.md). Please use public evidence only.

[Sheehan et al.](https://pubmed.ncbi.nlm.nih.gov/21102344/) asked this question
directly. They pooled three depression and four anxiety trials of duloxetine
including placebo arms. Their report is a useful positive control for joint
reporting. The additional analysis here bounds disagreement under rounding.

| Population | Symptoms | Function | Both | Different verdicts | Function threshold missed among symptom remitters |
|---|---:|---:|---:|---:|---:|
| Major depression, 1,419 | 38% | 32% | 23% | 22.1–25.9% | 37.5–41.4% |
| Generalized anxiety, 1,847 | 30% | 45% | 25% | 23.1–26.9% | 13.8–19.5% |

The last two columns are arithmetic ranges conditional on the stated N
being the common denominator, unweighted individual proportions and
rounding to whole percentages. They are not sampling intervals.
[Enumeration](remission.py) retains every nonnegative integer table that
fits, including ties. With S symptom remitters, F functional remitters and
B meeting both, disagreement is S+F−2B and the conditional fraction is
(S−B)/S. The symptom thresholds are HAMD-17 or HAM-A ≤7 respectively.
Function means Sheehan Disability Scale ≤6. A person above that cutoff
may still have improved substantially. Neither cutoff measures the entire
life of the person, and the two diagnostic groups are not competing treatments.

## Can the same calculation be made for escitalopram?

[The open-label study in China](https://pmc.ncbi.nlm.nih.gov/articles/PMC6097511/)
reports 261 enrolled, 208 completers, a full analysis set of 241 (Table 1),
last observation carried forward and a per-protocol set of 219. The
per-protocol definition includes all five assessment visits. Reconciling
those visits with 208 completions needs a breakdown of treatment and
assessment completion. [Source check](remission_source.py) uses the [archived XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6097511/fullTextXML).

Week-eight MADRS ≤10, SDS ≤6 and joint rates were 61.7%, 59.2% and
48.1%. With 241 people the first two are impossible as simple rounded
proportions. With 240, 148 and 142 fit the first two but no count fits
the third. Among all denominators up to 261, only 206 fits all three
(127, 122 and 99). That is a mathematical candidate, not an inferred
analysis set. Endpoint-specific missingness, another denominator or a
reporting mistake could explain this. We withhold the joint table until
the denominators, missing-data flags and overlaps are established.

The paper discloses industry sponsorship and reports both outcomes.
The arithmetic does not establish selective suppression. Without a
comparison group the observed improvement cannot separate drug effects
from other time trends.

## Which result does an incentive reward?

[RemissionAudit in Lean](Real.lean) proves the two denominator exclusions
at 241. It also exhibits identical symptom and function margins with 23
or 32 joint successes per 100. Reporting overlap rules out the second
example for the depression summary above.

In a separate two-option model, A adds g symptom remissions but loses l
joint remissions relative to B for the same number treated. Let w be the
reward per symptom remission, v the additional reward per joint remission,
and c the extra cost of A, all in integer units. An institution maximizing
this net reward strictly prefers A exactly when **wg > vl + c**.
Replacing n identical positive-sized batches then increases total symptom
successes and decreases joint successes for every positive n if the
differences persist. This is a static incentive comparison. It assumes
the trade-off and constant returns. It does not show that drugs cause
defensive rigidity, that a real institution uses those weights, or that
a particular treatment pair reverses ranks.

A test of selection needs treatment-specific joint outcomes *and* a
decision trace. Compare preregistered outcomes with reported outcomes
and subsequent decisions under an independently documented reward rule.
Include cases where both outcomes agree and where the institution rewards
function. A fall in discordance when the reward changes would need controls
for patient mix, follow-up and missingness. A test of defence additionally
needs longitudinal evidence about restored activity after opportunities
return. A cross-sectional disagreement alone cannot identify its cause.

[Work and role eligibility](WORK_ROLE.md) checks how missing work scores change the population in five linked antidepressant trials.
