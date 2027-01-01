# Whose final symptom scores were available?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRETURNSTRATA.md). Please use public evidence only.

In a [computerised therapy extract](https://rdrr.io/cran/HSAUR/man/BtheB.html), eight-month depression scores were available for 27/52 programme participants and 25/48 receiving usual care. Overall availability differed by just 0.16 percentage points. The difference depended strongly on what had happened by month two.

| First BDI-II score compared with baseline | Programme observed at month eight | Usual care observed at month eight | Programme minus usual care |
|---|---:|---:|---:|
| Lower | 24/40 | 15/30 | +10.0 pp |
| Unchanged or higher | 3/12 | 10/15 | −41.7 pp |
| First score missing | 0/0 | 0/3 | Undefined |

The gap between the first two contrasts was 51.7 percentage points (descriptive bootstrap interval 9.2 to 92.5). These are small groups defined after treatment began. Neither a causal explanation for absence nor a differential treatment effect follows. The first split counts even a one-point reduction. Requiring 10%, 20%, 30% or 50% improvement kept the two contrasts on opposite sides of zero, with smaller separations.

## How much did the apparent response advantage move?

Among those assessed, 19/27 versus 12/25 had at least halved their starting score, a 22.37-point advantage. Weight the observed response rates in each early-change group by that group's share of its own arm at month two. The gap becomes 18.76 points. The four alternative thresholds give 18.39, 22.72, 25.87 and 23.97 points respectively. **None reverses the observed advantage.**

This calculation assumes the same response rate in observed and missing people within each arm and early-change group. It excludes the three without early measurements. For programme participants without early improvement, just three final observations inform the rate assigned to twelve people. The estimate is fragile. Across all 100 participants, if 10 of the 25 missing programme scores met the response threshold, at least 15 of the 23 missing usual-care scores would have to meet it to erase the lead. This is a boundary, not a prediction.

## Baseline severity gives a different picture

We also split each extract at its pooled baseline median, putting ties in the higher group. Values are active minus comparator differences in final score availability in percentage points. The last column subtracts the lower stratum difference from the higher.

| Extract | Median | Overall | Below median | At or above | Difference of gaps (95% bootstrap) |
|---|---:|---:|---:|---:|---:|
| Computerised therapy, month 8 | 22 | −0.16 | 0.00 | −2.31 | −2.3 (−41.4 to 36.7) |
| Antipsychotics, week 6 | 5.5 | +15.94 | +2.64 | +26.22 | +23.6 (4.0 to 42.8) |
| Masked antidepressants, week 6 | 18 | +2.33 | 0.00 | +5.23 | +5.2 (−20.6 to 31.1) |

The [NIMH schizophrenia data](https://hbiostat.org/data/repo/schizophrenia) include 434 people with baseline IMPS scores. At or above the median, 160/197 active and 33/60 placebo participants had a week-six score. Below it the counts were 103/130 and 36/47. The [masked antidepressant extract](https://rdrr.io/cran/rbmi/man/antidepressant_data.html) pools active arms and removes post-discontinuation observations. Availability is a feature of the released data and can differ from attending a visit. For the two medication extracts, the first visit was week one. The difference of availability gaps for early improvement versus no improvement was −16.9 and −21.4 points respectively, opposite to the computerised therapy pattern.

The [cited computerised therapy trial](https://pubmed.ncbi.nlm.nih.gov/12622301/) randomised 167 participants. Selection into the 100-person teaching extract is unclear. All three samples were previously used for [response trajectories](OBSERVED_PATHS.md). This exploratory follow-up uses 50,000 independent within-cell bootstrap draws with cell sizes fixed, no adjustment for site, median estimation or multiple comparisons. The [replay](returnstrata.py) checks the source hashes and prints only aggregate results.

For evidence summaries, preserve baseline severity, early trajectory and later observation status together. These observed examples show why the [school anxiety counterexample](OFBOUNDS.md) is worth testing. They give no estimate of missingness in that school trial or of how commonly this occurs across psychiatry.
