# What counted as remission in the Pakistan depression trial?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHUS_VERSIONS.md). Please use public evidence only.

The same 154-person trial appears in a registry, a meeting abstract and a journal report. The reports disagree about the threshold for remission and the proportion who reached it. These differences affect how to interpret a claim about *when* recovery occurs versus *who is well at the end*.

| Source | Response | Remission | Reported week-24 remission, measurement-based vs standard care |
|---|---|---|---|
| [NCT05431374](https://clinicaltrials.gov/study/NCT05431374), record updated 10 December 2024 | 50% decrease | HDRS-17 <7 | Time to event specified |
| [ACNP meeting abstract, search NCT05431374](https://www.nature.com/articles/s41386-024-02011-0.pdf#page=97) | >50% decrease | <7 | 91.3% vs 71.2%, described as significant |
| [Trial protocol and statistical analysis plan](https://pmc-oa-opendata.s3.amazonaws.com/PMC12406064.1/jamanetwopen-e2529427-s001.pdf) | ≥50% decrease | ≤7 | Time to event specified |
| [JAMA Network Open, Tables 2–3](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2838317) | ≥50% decrease | ≤7 | 47/64 vs 42/67, or 73.4% vs 62.7%, p = .20 |

The posted protocol and analysis plan support the published inclusive rule. The plan lists creation in April 2022 and final sign-off in November 2024, after the trial. This comparison does not reconstruct registry amendment history or establish outcome switching. The plan specifies analysis of covariance for changes in Hamilton scores. The journal methods list independent t or Mann–Whitney tests for that comparison. The model output would help resolve the [published t and p discrepancy](PROMDEP.md).

## What can explain the change?

Holding people and visit fixed, tightening ≤7 to <7 can only *decrease* the numerator. Both conference percentages are higher. Even replacing the denominator requires care.

Assume the meeting percentages are ordinary counts rounded to one decimal, with one denominator per arm for response and remission, bounded by the assigned totals of 76 and 78. The [Lean proof](HusVersions.lean) and [integer search](hus_versions.py) give all solutions.

| Arm | Response and remission percentages | Possible counts (denominator, response, remission) |
|---|---|---|
| Measurement-based | 97.1, 91.3 | (69, 67, 63) |
| Standard | 90.4, 71.2 | (52, 47, 37) or (73, 66, 52) |

Neither journal denominator fits. Adding five people to the 64 observed intervention participants could raise 47 remitters to at most 52, short of 63. A simple expansion of the same endpoint sample therefore fails too. Possible explanations include ever reaching remission by 24 weeks, estimated survival probabilities, different analysis populations or revised data. The percentages do not identify which explanation applies. The count argument does not apply to model-based percentages.

## Could one point matter in the journal sample?

If g and c are counts scoring exactly 7, the stricter endpoint favours standard care precisely when 67g > 461 + 64c. With no controls scoring 7, seven intervention participants suffice. The raw gap then moves from +10.75 to −0.19 percentage points.

This reversal is compatible even with the published final means and SDs. In a synthetic score distribution replace seven triples (1,5,6) with (2,3,7). Both triples sum to 12 and have squared sum 62. The number at or below 7 stays fixed. [Python](hus_versions.py) constructs both arms, preserving sample sizes, rounded final means and SDs and the published ≤7 counts. A common hypothetical baseline of 23 also permits the reported response counts. The examples do not match actual individual baselines, changes or visit histories. They show possibility, not a reversal in the data. The primary time-to-event results require longitudinal records.

## What reached later papers?

The [Europe PMC citation query](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/40892412/citations?format=json&pageSize=150) returned six records on 31 December 2026. One was the [Table 1 correction](https://doi.org/10.1001/jamanetworkopen.2026.26785). I checked the directly linked paragraphs and table rows in four accessible reports. None repeated the disputed week-24 change statistic.

* A [treatment resistance review](https://doi.org/10.3389/fphar.2026.1819237) describes faster and higher remission. Its trial row gives survival tests and hazard ratios. Those support faster first remission. They cannot establish a statistically significant week-24 remission proportion difference.
* The other passages concern [a registry](https://doi.org/10.31083/ap51115), [pharmacotherapy](https://doi.org/10.2147/DDDT.S609327) and [older adults](https://doi.org/10.1038/s41386-026-02338-w). The [remaining report](https://doi.org/10.1080/09540261.2025.2597411) was outside this full-text check. This narrow search can miss indirect reuse.

[Supplement 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC12406064.1/jamanetwopen-e2529427-s003.pdf) offers deidentified data to researchers with an approved proposal. No participant records were used. The smallest useful clarification is a table per arm giving week-24 scores below, exactly at and above seven, missing assessments, and first versus current remission, alongside the conference denominators and the prespecified change model output.
