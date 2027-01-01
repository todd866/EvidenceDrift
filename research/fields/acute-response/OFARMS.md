# Who was still in the classroom when anxiety was measured?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOFARMS.md). Please use public evidence only.

The [OurFutures Mental Health trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC12702296/) reported a short-term anxiety benefit. Six of ten control schools and one of seven intervention schools withdrew after allocation and before baseline. Among students who reached baseline, three-month assessment rates were almost identical. These observations describe different stages of selection.

## The denominator changes twice

| [Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12702296.1/gr1.jpg) | Programme | Usual teaching |
|---|---:|---:|
| Students in allocated schools | 670 | 1,272 |
| In schools withdrawing before baseline | 102 | 890 |
| Others unassessed before baseline | 71 | 95 |
| Baseline | 497 (74.2% of allocated) | 287 (22.6%) |
| Three-month assessment | 274 (55.1% of baseline) | 157 (54.7%) |

The diagram reconciles internally to 1,942 allocated students. The abstract and results give 1,785, a gap of 157. The power section gives 793 at baseline. The diagram, results and Table 1 give 784. School rosters and consented participants can differ. The publication does not explain the competing counts at these stages. The 431 assessments at three months are distinct from the 556 students with complete primary outcomes on at least one follow-up. Neither count gives the number of paired observations on each scale.

## Two ways of reading the same tables

Subtract the control change from the programme change between baseline and month three. Negative symptom contrasts favour the programme.

| Outcome | Observed means, Table 1 | Fitted marginal means, supplement Table 5 | Reported interaction, Table 2 | Nominal p |
|---|---:|---:|---:|---:|
| Knowledge | +0.29 | +0.29 | +0.30 | .34 |
| Depression | +0.48 | −0.94 | −0.94 | .055 |
| Anxiety | +0.54 | −1.05 | −1.05 | .024 |

For anxiety, the observed programme mean fell from 5.56 to 5.35 and the control mean from 7.51 to 6.76. Both fell. The contrast reverses after modelling. The authors used repeated observations with student and school random intercepts and adjusted for age and sex assigned at birth. At baseline the proportions identifying as boys were 72.7% and 37.6%. The observed means can represent different respondents at each wave. They cannot establish individual deterioration or invalidate adjustment. The published summaries cannot isolate how much each modelling choice contributed.

## What holds up?

The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC12702296.1/mmc1.pdf) supports the direction of the adjusted anxiety result under both baseline sensitivity models (Tables 3 and 4, p = .027 and .006). For depression those models give p = .061 and .022. Table 4 labels a covariate as baseline knowledge across all three columns although the caption describes outcome-specific adjustment. Model code would clarify what entered each fit.

The [protocol](https://www.sciencedirect.com/science/article/abs/pii/S2212657023000193) and trial report identify three primary outcomes. Treating the three month-three tests as one family gives a Holm-adjusted anxiety p of .072. This is an alternative rule for claiming any one success. The original p remains relevant for a separately specified anxiety question. Knowledge improved immediately after teaching but the three-month contrast was uncertain. The authors acknowledge limited power and school withdrawals.

The defensible claim is a short-term model-based anxiety signal among participating schools. Long-term protection, effects among the withdrawn schools and a reduction in diagnosed disorders remain open. [Replay](ofarms.py) checks the public source versions and reconstructs the aggregate arithmetic. It does not refit the participant model.

## A different programme and time horizon

The [provider's evidence page](https://ourfuturesinstitute.org.au/research-evidence/) explicitly ties its anxiety statement to **combined delivery** with the alcohol and cannabis module. The [older trial registration](https://www.anzctr.org.au/Trial/Registration/TrialReview.aspx?ACTRN=12613000723785) separates symptom measures from knowledge. The [30-month report](https://pubmed.ncbi.nlm.nih.gov/33334564/) found a smaller increase in anxiety symptoms with combined delivery. The [72-month report](https://pubmed.ncbi.nlm.nih.gov/38670742/) found no significant long-term anxiety or depression difference. Neither establishes the duration of effects for the updated standalone programme studied here.
