# Did people live longer, feel better, or both?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRASOLUTE.md). Please use public evidence only.

In RASolute 302, a randomised study of previously treated metastatic pancreatic cancer, daraxonrasib improved survival. The answer for global quality of life depends on what counts as deterioration. The EU assessment team asked the developer to change that definition. The resulting comparison is unusually informative because the trial, population, instruments and cut-off are shared.

We matched the overall population in the [NEJM report](https://doi.org/10.1056/NEJMoa2605555) (patient-reported endpoints, [PDF p. 7](https://library.smh.com/sites/default/files/2026-10/NEJMoa2605555.pdf#page=7)) to PICO 3 in the [EU Joint Clinical Assessment, version 1.0](https://health.ec.europa.eu/document/download/a508743b-e642-40ad-b331-f52eaf93c614_en?filename=hta_jca_mp-202623_daraxonrasib_report_en.pdf#page=105), endorsed 15 December 2026. The analysis covers 248 people assigned daraxonrasib and 252 assigned investigator-selected chemotherapy, cut-off 10 February 2026. The narrower molecular and chemotherapy subgroups answer different questions.

## What happens when death stops counting as a symptom event?

| Outcome and rule | Median months, drug vs chemotherapy | Hazard ratio (95% CI) |
|---|---:|---:|
| Global health/QoL deterioration or death | 5.7 vs 2.6 | 0.60 (0.46–0.79) |
| Global health/QoL deterioration, censor death | 6.51 vs 3.71 | 0.73 (0.53–1.01) |
| Pancreatic pain deterioration or death | 9.2 vs 3.8 | 0.51 (0.37–0.71) |
| Pancreatic pain deterioration, censor death | 12.02 vs 8.48 | 0.57 (0.37–0.88) |
| Death from any cause | 13.21 vs 6.70 | 0.40 (0.30–0.53) |

The paper specified a ten-point deterioration or death and disclosed both components. That composite asks how long someone remains alive without a recorded decline. The assessors judged the composite inadequate for isolating symptoms. Across scales they report death as the qualifying event for roughly 10% on drug and 15% on chemotherapy (pp. 57–61). Their alternative censored deaths and applied missing-visit rules (table 37, note i).

For global health the reported p-value moves from below 0.001 to 0.0535. For pancreatic pain it moves from below 0.001 to 0.0098. The direction stays favourable for both. Crossing 0.05 does not demonstrate that the two estimates differ statistically. The original tests had multiplicity control. The requested analyses are exploratory. Censoring deaths can itself select different survivors as time passes, as the [REVEL example](REVELCLOCK.md) illustrates.

## Which results survive a second change of question?

The [checker](rasolute.py) matches all 15 QLQ-C30 and 17 QLQ-PAN26 scales between tables 37 and 63, checks event and censor counts, and aligns score directions. The first analysis asks about time to first ten-point decline with death censored. The second models mean change over repeated assessments, roughly cycles 2–9. We classified reported 95% intervals relative to the null. The counts are descriptive, with correlated scales and no family-wide correction.

| Interval pattern | Scales |
|---|---:|
| Both favour daraxonrasib | 11 |
| Both favour chemotherapy | 1 |
| Only average change favours daraxonrasib | 8 |
| Only time to deterioration favours daraxonrasib | 1 |
| Both include the null | 11 |

Pancreatic pain favours daraxonrasib both ways. Hepatic symptoms favour chemotherapy both ways (HR 2.59, 1.85–3.62 and 6.84 points more burden, 4.03–9.64). This is a questionnaire result and cannot diagnose liver injury. For global health the average-change difference is +6.20 points (2.83–9.57). That model includes 191/248 versus 154/252 people. The treatment groups contribute very different proportions of their original cohorts, and follow-up declines further over time.

The distinction matters for medical AI. A summary saying the drug doubles survival and halves the risk of feeling worse would conflate a median, a hazard and a composite that already counts deaths. The survival evidence stands on its own. Pain, global health and hepatic symptoms have different answers. This assessment documents a change in how evidence was evaluated. We have not established a change in prescribing guidance.

Source for the table extraction and our calculations: Member State Coordination Group on Health Technology Assessment, Joint Clinical Assessment Report of Daraxonrasib, version 1.0, European Union, Brussels, 2026. The checker pins that PDF. The two original composite estimates were checked manually against the paper.
