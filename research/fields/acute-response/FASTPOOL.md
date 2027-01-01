# Which question did the four FAST-Forward P values answer?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FFASTPOOL.md). Please use public evidence only.

The [2026 Lancet Oncology paper](https://pubmed.ncbi.nlm.nih.gov/42134381/) in [appendix Figure D9](https://repository.icr.ac.uk/bitstreams/7abf3c6b-87fc-416b-874f-4a672f3c1070/download#page=37) labels its P values as tests of the overall effect. **None of the four fits the usual two-sided test of the displayed pooled hazard ratio, even allowing for rounding.** All four fit a test of disagreement between the main breast radiotherapy trial and its separate axillary substudy. A caption error is the simplest explanation we found.

These tests answer different questions. One asks whether the combined estimate differs from a hazard ratio of one. The other asks whether the two trial estimates differ from each other. Neither directly tests whether five fractions are non-inferior for patients requiring axillary treatment.

| Outcome, 26 Gy versus 40 Gy | Printed P | P from pooled HR | Conservative rounding envelope for pooled P | Approximate nodal weight |
|---|---:|---:|---:|---:|
| Ipsilateral breast recurrence | .500 | .110 | .097–.125 | 12.0% |
| Any recurrence | .427 | .853 | .811–.893 | 18.4% |
| Any breast cancer event | .388 | .842 | .797–.885 | 16.3% |
| All-cause mortality | .618 | .465 | .423–.509 | 16.1% |

## Checking the label

We read the four panels and caption from the rendered PDF, printed page 36. Assume independent trial estimates, conventional log-scale 95% Wald intervals and fixed inverse-variance pooling. For interval [L,U], the implied standard error is log(U/L) divided by twice the 97.5th normal percentile. Divide the absolute log hazard ratio by that error to test the overall effect.

We allowed the pooled HR and each interval endpoint to vary independently by 0.005, even allowing combinations that could not come from one symmetric log interval. The table rounds bounds outward. No envelope overlaps the printed P even with 0.0005 rounding allowance.

For the second test divide the difference in log hazard ratios by the square root of the sum of their variances. With two trials the squared statistic is Cochran's Q. The [checker](fastpool.py) gives constructed inputs that reproduce all three HRs, their six confidence limits, zero I² and the displayed P in each panel to printed precision. This establishes compatibility. We do not have the original statistical output. Neither interpretation produces a P below .05 in these panels.

## What can be carried into a nodal decision?

For ipsilateral breast recurrence the main trial HR was 0.66 (0.42–1.05), the axillary substudy HR was 1.04 (0.30–3.60), and the pooled HR was 0.70 (0.45–1.08). The approximate ratio of the two HRs, nodal divided by main, is 1.58 with a 95% interval of 0.42–5.92. Substantial disagreement remains compatible with the estimates despite I² of zero. The populations and follow-up differ, so this contrast cannot isolate the causal effect of the radiation field.

**Locoregional recurrence is absent from these four pooled panels.** [Table D11](https://repository.icr.ac.uk/bitstreams/7abf3c6b-87fc-416b-874f-4a672f3c1070/download#page=36) reports five-year estimates of 4.1% and 4.2% in the nodal comparison, with intervals extending to 8.5% and 8.6%. These are time-to-event estimates. The adjacent 10/180 and 13/182 count events over available follow-up. The separate [five-year swelling comparison](FASTMISSING.md) addresses toxicity.

[NICE NG101, recommendations 1.13.13–16](https://www.nice.org.uk/guidance/ng101/chapter/recommendations#dose-fractionation-for-external-beam-radiotherapy) distinguishes five fractions without regional nodal treatment from 15 with it, with exceptions for the former. Those recommendations date to 2023. The [2026 authors, page 10](https://repository.icr.ac.uk/bitstreams/40d62e6a-a456-4083-8b20-f96f1f959385/download#page=10) discuss five fractions as an option for axillary treatment with uncertainty explained. They acknowledge limited power. The paper postdates these recommendations. We found no basis for attributing the guideline to this figure or changing clinical advice because of its label.

An evidence system should retain the treatment field, endpoint, follow-up and hypothesis tested. Assigning the pooled estimate to the axillary population would give a misleading impression of precision even after fixing the caption.
