# Who got better?

Among 1,594 people seen at two follow-up visits, the number reporting symptoms fell by 107. **219 stopped reporting symptoms and 112 started reporting them.** The net change hides more than half the transitions.

| Symptoms at year two | Symptoms at year three | No symptoms at year three | Total |
|---|---:|---:|---:|
| Present | 70 | 219 | 289 |
| Absent | 112 | 1,193 | 1,305 |
| Total | 182 | 1,412 | 1,594 |

[Table 2 of the follow-up study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11331845/#T2) supplies all four cells. Of those reporting symptoms at three years, **112/182 (61.5%)** had reported none at two years. A single symptom-free visit cannot establish lasting recovery. These figures describe the returning participants. The study lost 270 people between visits.

## What the pooled estimates can tell us

A [French study of patients' experience of care](https://pmc.ncbi.nlm.nih.gov/articles/PMC13802322/) introduces its interviews by describing a fall from 42% to 20% in symptoms affecting daily life among people with long COVID. Its references 5 and 6 are [a two-year review](https://pubmed.ncbi.nlm.nih.gov/37288652/) and [a three-year review](https://pubmed.ncbi.nlm.nih.gov/40476637/). Both estimates concern any unresolved symptom among survivors of COVID-19. They do not require previous long COVID or impairment of daily life. The two pools do not establish a 22-point decline in a common population. This concerns the introduction. It leaves the interviews intact.

Even if the two percentages came from the **same 100 people**, anywhere from 22 to 42 could have gone from symptoms to none. At one extreme all 20 later cases are persistent. At the other all 20 are new relative to the first visit. Neither extreme is a reconstruction of the reviews.

In a closed cohort of size *N*, with *A* and *B* people symptomatic at two visits, the sharp bounds on the number going from symptoms to none are **max(0, A − B) to min(A, N − B)**. The [Lean proof](../lean/PrevalenceFlow.lean) constructs all compatible tables in [`feasible_iff`](../lean/PrevalenceFlow.lean#L24). For the real cohort, [`margins_alone`](../lean/PrevalenceFlow.lean#L53) gives 107–289. The observed 219 comes from the linkage.

A [prospective study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13822315/) cites the same three-year estimate and explicitly separates prevalence from prognosis. It tracks people with likely long COVID at 12 months and requires two consecutive visits below a symptom-index threshold for its primary improvement outcome. Two other studies repeat the 20% and its 8–43% interval [in India](https://pmc.ncbi.nlm.nih.gov/articles/PMC13010471/) and [in Ukraine](https://pmc.ncbi.nlm.nih.gov/articles/PMC13735309/). The [three-year plot audit](review_inputs.md) shows how one retracted contribution affects that estimate.

## Which calculation gives the two-year result?

The [two-year review, §2.4](https://ndownloader.figshare.com/files/44051849#page=3) describes random effects under significant heterogeneity. The paragraph also discusses group and time comparisons, so its scope for prevalence alone is unclear. We tested which model reproduces the published numbers.

| Outcome | Reported I² | Common effect, % (95% CI) | Random effects, % (95% CI) | Printed match |
|---|---:|---:|---:|---|
| Any symptom, 10 rows | 98% | 41.7 (40.1–43.2) | 41.9 (28.4–56.7) | Common |
| Did not return to work, 2 rows | 94% | 14.1 (11.3–17.5) | 20.6 (5.8–52.0) | Common |
| Breathlessness, 7 rows | 96% | 6.8 (5.8–8.0) | 10.1 (4.3–21.9) | Random |

For every row in [Figure 2](https://ndownloader.figshare.com/files/44051849#page=6) and the first panel of [Figure 3](https://ndownloader.figshare.com/files/44051849#page=7), the [calculation](two_years.py) searches denominators 2–5,000 for integer counts matching the rate, both confidence limits and Z. Each row has one match under a logit Wald model at three decimals, allowing rounding ties. Inverse-variance pooling on that scale reproduces the indicated summaries including Z. Cochran's Q is 620.87 on 9 degrees of freedom, 18.25 on 1 and 158.25 on 6 respectively. The alternative fit uses DerSimonian–Laird variance and normal limits. It measures model sensitivity under the same inputs. Two studies give very little information about between-study variation.

**The inferred counts can differ from the source counts.** Figure 2 symptom rows 4, 9 and 10 fit 654/1,190, 373/1,864 and 181/288. The primary reports give [650/1,190](https://pmc.ncbi.nlm.nih.gov/articles/PMC9094732/#tbl2), [370/1,864](https://pmc.ncbi.nlm.nih.gov/articles/PMC9478774/) and [163/261](https://pmc.ncbi.nlm.nih.gov/articles/PMC9514976/). Coarse rounding could explain small differences. In the last report, 288 people had at least two lung function assessments and 261 supplied the two-year symptom denominator. Neither the analysis files nor individual linkage across reports were available to us.

**What does “unable to return to work” measure?** The first work row fits 56/494. The [source appendix, printed page 20](https://pmc-oa-opendata.s3.amazonaws.com/PMC9094732.1/mmc1.pdf#page=22) counts non-return to the original job. It lists 21 citing reduced physical function, 10 unwilling to return, 14 unemployed and 11 other. The second fits 16/45. The [source, Figure 6 and text](https://www.mdpi.com/2077-0383/12/3/741) describes 45 people, five retirees excluded and 36% with no work. If all 40 remaining people answered, neither 14/40 (35%) nor 15/40 (37.5%) rounds to 36%. The exact denominator needs clarification. The pooled number cannot establish the proportion medically incapable of working.

## Where a number stopped

The [mental health review](review_inputs.md) gives 15.3% (10.8–20.2%) in prose and 13% (3–23%) in its plot. Sweden's SBU repeats the first result in [section 5.3.3](https://www.sbu.se/contentassets/b893dabc6d6e4317970e2781d8624dea/redovisning-av-systematiska-oversikter-med-fragestallningar-av-relevans.pdf#page=21). Its [appendix](https://www.sbu.se/contentassets/5c07b00fa9cb42d899134f4ccc4c802a/412/bilaga-3-tabellering-av-redovisade-systematiska-oversikter.pdf#page=13) specifies nine studies. SBU judged the review at moderate risk of bias and noted differences in participants, timing and outcomes.

The [national clinical guidance](https://www.socialstyrelsen.se/contentassets/3eaf9fbc6c934e4290a84fb6c08ee8a3/2026-11-10549.pdf#page=4) links the SBU collection. We found neither estimate in the 40-page document. [Page 33](https://www.socialstyrelsen.se/contentassets/3eaf9fbc6c934e4290a84fb6c08ee8a3/2026-11-10549.pdf#page=33) directs clinicians to assess symptoms and generally follow usual guidelines. We can document reuse in a national assessment. We have no evidence of a change in treatment advice.

These are selected citation paths. Two AI systems checked the key comparisons, with no human adjudication. The second worked from supplied source excerpts and figure transcriptions and independently implemented the Figure 2 calculation. Shared transcription errors remain possible. The formal proof checks the counting argument conditional on its assumptions.
