# What survives when we put the trial back together?

A [cardiology review](https://doi.org/10.1186/s12872-025-05346-8) gives **p = .006** in its abstract for major adverse cardiovascular events after complete revascularisation guided by fractional flow reserve versus treating only the culprit artery. Its Results give **.060**. Both passages describe a nonsignificant difference.

We [recalculated the four comparisons](forest_pair.py) in the lower half of [Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12659027.1/12872_2025_5346_Fig1_HTML.jpg). The paper specifies DerSimonian–Laird random effects. That calculation gives **.0596**. The figure's Q test (13.65 on 3 degrees of freedom) asks whether the trial estimates differ from one another.

## The same events give opposite threshold decisions

| Between-trial variance estimator | Risk ratio | Normal 95% CI | Two-sided p | Hartung–Knapp 95% CI |
|---|---:|---:|---:|---:|
| DerSimonian–Laird | 0.7211 | 0.5132–1.0133 | .0596 | 0.4274–1.2168 |
| Restricted maximum likelihood | 0.7207 | 0.5209–0.9972 | .0481 | 0.4274–1.2155 |

Changing the estimator moves the ratio by less than 0.0004 and changes which side of .05 the normal test lands on. Both small-sample intervals include one. These are sensitivity checks with the same four log risk ratios, inverse-variance weighting and unmodified Hartung–Knapp intervals with three degrees of freedom. [Cochrane discusses these choices](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10). The calculations tell us nothing about how the authors chose a method.

An [infection review](https://doi.org/10.1186/s12879-025-12228-z) makes a useful comparison. The abstract and Results print an odds ratio of 0.53 (0.40–3.44) for trimmed fingernails and intestinal parasites. [Figure 10](https://pmc-oa-opendata.s3.amazonaws.com/PMC12751687.1/12879_2025_12228_Fig10_HTML.jpg) gives **0.40–0.71**. Both normal refits recover that interval from five rows. Both small-sample intervals round to 0.35–0.79. The association survives all four choices. This comparison concerns observational evidence and cannot establish causation.

## Which trial did the review mean?

The cardiology figure labels the 40/314 versus 68/313 row **DANAMI-3–DEFER**. [DEFER](https://pubmed.ncbi.nlm.nih.gov/27053444/) tested deferred versus immediate stenting. The counts, 27-month median follow-up, treatment comparison and reference 20 all identify [PRIMULTI](https://pubmed.ncbi.nlm.nih.gov/26347918/). Fixing the name leaves every number above unchanged. A citation system that trusts the label would retrieve the wrong trial.

The [ten-year PRIMULTI report](https://pubmed.ncbi.nlm.nih.gov/40392668/) illustrates what the row cannot tell us. The composite favoured complete revascularisation (HR 0.76, 95% CI 0.60–0.94). Deaths were 74 versus 78. Repeat procedures were less frequent. The interval for the difference in cumulative event counts included zero. The original abstract restricts the procedure component to ischaemia-driven procedures in other arteries, while the later abstract says any revascularisation. A first-event hazard, a death count and the burden of recurrent events answer different questions. We cannot infer a waning effect by comparing the two hazard ratios.

## How much could the endpoint ever tell us?

Suppose we retain only the counts and even know exactly who had a first event. With two possible time windows per case, the 108 events admit **2¹⁰⁸ labelled timing assignments**. Only 41 × 69 = **2,829** different early count pairs remain when we drop identities. Every pair has the same final totals. Early risk differences can run from −68/313 to +40/314. The construction ignores censoring and uses a hypothetical common horizon. The trial had variable follow-up. Its full survival data could rule out many of these histories.

Lean proves [`sameEndpoint`](../lean/EndpointHistory.lean#L22) and [`distinctHistories`](../lean/EndpointHistory.lean#L25) for any number of cases, and [`attainable`](../lean/EndpointHistory.lean#L8) for count differences. One extra early count per arm would identify the early risk contrast under complete follow-up. More digits on the final ratio never will.

A harder question concerns individual benefit. Suppose, generously, that the two observed rates are the exact population risks under each intervention. Among hypothetical populations with those margins, **0% to 12.74%** could experience the event only under complete revascularisation. The proportion experiencing it only under the alternative ranges from **8.99% to 21.73%**. Both extremes give the same average difference. These are logical bounds under an assumption, with no allowance for sampling error. No patient has been classified.

Lean proves every integer in the feasible range can occur ([`sharpHarm`](../lean/EndpointHistory.lean#L37)), the net difference is fixed ([`sameNet`](../lean/EndpointHistory.lean#L45)), and the specific range is 0 through 12,520 on a common denominator of 98,282 ([`rowRange`](../lean/EndpointHistory.lean#L52)). Observing event times would recover one lost dimension. It still would not reveal both potential outcomes in one person.

These examples were selected for accessible forest plots after [screening abstracts](signal_map.md). They do not estimate the frequency of changed conclusions. Two AI systems checked the discrepancies. Codex read the sources and refitted the models. Gemini independently assessed transcribed source passages and counts. The transcription is shared. No human verification has been recorded.
