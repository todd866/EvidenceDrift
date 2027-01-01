# Which students did the seven-year alcohol result describe?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCEBCTIME.md). Please use public evidence only.

The [California Evidence-Based Clearinghouse entry for PreVenture](https://www.cebc4cw.org/program/preventure/) pairs the citation for a high-risk subgroup with the population, interventions and results of a larger analysis. Both papers exist. Checking that the DOI resolves would miss the error.

| Seven-year analysis | Sample at entry | Hazardous alcohol use |
|---|---|---|
| [JAACAP, PMID 34823025](https://doi.org/10.1016/j.jaac.2021.10.023), matching the summary | 2,190 students in 26 schools across four arms | PreVenture schools versus control schools, reported odds ratio 0.17 holding baseline levels constant |
| [JAMA Network Open, PMID 36394873](https://pmc.ncbi.nlm.nih.gov/articles/PMC9672969/), cited by the summary | 438 high-risk students in 14 schools across two arms | Intervention × time OR 0.87 (95% CI 0.59–1.27). The separate seven-year point contrast was also uncertain, OR 0.37 (0.03–5.22). |

A school deciding whether to offer selective prevention and a clinician asking about outcomes among high-risk students are asking different questions. The larger analysis includes classmates outside the target group. The two papers share a trial, and their models and populations differ. Dividing the odds ratios would have no useful interpretation. The high-risk analysis did find evidence of reduced alcohol-related harm over time. It did not establish a reduction in hazardous drinking at seven years. Only 216 participants took part in the long-term follow-up.

The immediate repair is to attach the four-arm summary to the first paper, describe the second separately, and link both to the same randomization. The public record cannot tell us whether this mismatch influenced the rating.

## How the discrepancy surfaced

We screened all nine programmes rated 1 among 25 distinct listings in [child and adolescent mental health prevention and early intervention](https://www.cebc4cw.org/topic-area/mental-health-prevention-and-or-early-intervention-child-adolescent-programs/). The [rating scale](https://www.cebc4cw.org/ratings/scientific-rating-scale/) requires a controlled effect sustained at least one year beyond treatment in at least one qualifying randomized trial. We counted what the programme pages say about observation time before judging any effect.

| Programme | Study summaries | No controlled follow-up listed | Under a year | Potentially a year or longer |
|---|---:|---:|---:|---:|
| Body Project | 6 | 2 | 0 | 4 |
| Coping Power | 9 | 4 | 0 | 5 |
| Early Risers | 10 | 6 | 0 | 4 |
| KiVa | 11 | 11 | 0 | 0 |
| PAX Good Behavior Game | 13 | 6 | 0 | 7 |
| ParentCorps | 3 | 1 | 0 | 2 |
| PreVenture | 10 | 1 | 2 | 7 |
| RAP-A | 5 | 0 | 2 | 3 |
| PATHS | 10 | 6 | 0 | 4 |
| Total | 77 | 37 | 4 | 36 |

The [screen](cebctime.py) collapses repeated page markup by programme URL and identical study text within each programme. These are report summaries, often from overlapping samples. The last column includes approximate durations and uses the longest listed visit. It does not verify the time origin, continued exposure, comparator, outcome or statistical result. Only selected citations received a source comparison. No error prevalence follows from these counts.

**Eight of nine** pages show a candidate interval. [ParentCorps](https://doi.org/10.1001/jamapediatrics.2016.1891) is a useful positive example, with better teacher-rated mental health outcomes in second grade after enhanced pre-K. [RAP-A](RAPDURABLE.md) shows why having long follow-up alone cannot establish lasting symptom benefit.

**[KiVa](https://www.cebc4cw.org/program/kiva-antibullying-program/)** lists no controlled postintervention follow-up in any of 11 summaries. The programme runs year-round. A school may reasonably want to know whether bullying falls while staff keep delivering it. A claim that effects persist after delivery stops needs different evidence. The [clearinghouse describes its summaries as selective](https://www.cebc4cw.org/ratings/relevant-published-peer-reviewed-research-section/). The public page leaves open which trial or interpretation of ongoing delivery satisfied the duration rule. It cannot establish that the rating was wrong.
