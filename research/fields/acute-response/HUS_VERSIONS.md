# What counted as remission in the Pakistan depression trial?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHUS_VERSIONS.md). Please use public evidence only.

**Update after reconstructing Figure 2.** All four conference rates match the proportions who appear to have crossed the threshold at least once by week 24. The journal table reports who met it at week 24. These can both be correct. The difference matters to anyone asking whether improvement lasted.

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

Neither journal denominator fits. Adding five people to the 64 observed intervention participants could raise 47 remitters to at most 52, short of 63. A simple expansion of the same endpoint sample therefore fails too. The count argument does not apply to model-based percentages.

## What the survival curves recover

The starting risk sets in [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12406064.1/jamanetwopen-e2529427-g002.jpg) are 69 and 73. Those are exactly the two larger denominators identified above. The article describes full intention-to-treat analysis. The figure starts 7 and 5 below the randomized totals. The effect of any time-zero exclusions or censoring needs clarification.

| Outcome and arm | Reconstructed first events at weeks 2, 4, 8, 12, 24 | Ever observed / starting risk set | Conference | At week 24, Table 3 |
|---|---|---|---|---|
| Response, measurement-based | 35, 21, 7, 2, 2 | 67/69 | 97.1% | 57/64 |
| Response, standard | 30, 9, 12, 6, 9 | 66/73 | 90.4% | 58/67 |
| Remission, measurement-based | 14, 23, 16, 7, 3 | 63/69 | 91.3% | 47/64 |
| Remission, standard | 21, 10, 6, 8, 7 | 52/73 | 71.2% | 42/67 |

[Reconstruction code](hus_curve.py) enumerates integer events d at each visit using the plotted pre-visit risk n and survival multiplier (n − d)/n. It assumes no delayed entry, no unplotted events and censoring after tied events. Week 2 uses the starting risk. The conference percentages are checked only after fitting. Two AI readers separately recovered the same event counts. No human verification is claimed.

The vertical scale spans 800 pixels. Allowing 8 pixels of error at each reading gives two paths for measurement-based remission. The reported log-rank test selects one. Reconstructed response and remission χ² values are 10.21075 and 11.07987 against 10.21 and 11.08. At 10 pixels both solutions remain unique after matching the tests. At 12 pixels six pairs per outcome fit, and at 5 pixels no guided remission path fits. These are approximate image readings. The tests constrain the fit, so their agreement is partly by construction.

The crude first-event fractions reproduce all four conference percentages. Adjusting for censoring gives different estimates, approximately 96.8% and 73.6% for cumulative remission. This is strong evidence for an endpoint explanation. It cannot establish how the conference team coded scores of seven or reconcile every reported time summary.

### How many people improved and later missed the threshold?

Assume the reconstructed counts are correct, the final sample belongs to the starting cohort and the same remission rule applies throughout. Of 63 guided participants ever meeting it, 47 met it at week 24 and at most five lacked final scores. **At least 11 were assessed and no longer met it.** The corresponding lower bound in standard care is 52 − 42 − 6 = 4. [Lean](VisitStatus.lean) verifies the conditional bounds of 11–16 and 4–10. A score crossing alone cannot diagnose clinical relapse. Comparing these counts as a treatment effect would also ignore differences in how many people entered remission and how long they had to lose it.

## Could one point matter in the journal sample?

If g and c are counts scoring exactly 7, the stricter endpoint favours standard care precisely when 67g > 461 + 64c. With no controls scoring 7, seven intervention participants suffice. The raw gap then moves from +10.75 to −0.19 percentage points.

This reversal is compatible even with the published final means and SDs. In a synthetic score distribution replace seven triples (1,5,6) with (2,3,7). Both triples sum to 12 and have squared sum 62. The number at or below 7 stays fixed. [Python](hus_versions.py) constructs both arms, preserving sample sizes, rounded final means and SDs and the published ≤7 counts. A common hypothetical baseline of 23 also permits the reported response counts. The examples do not match actual individual baselines, changes or visit histories. They show possibility, not a reversal in the data. The primary time-to-event results require longitudinal records.

## What reached later papers?

The [Europe PMC citation query](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/40892412/citations?format=json&pageSize=150) returned six records on 31 December 2026. One was the [Table 1 correction](https://doi.org/10.1001/jamanetworkopen.2026.26785). I checked the directly linked paragraphs and table rows in four accessible reports. None repeated the disputed week-24 change statistic.

* A [treatment resistance review](https://doi.org/10.3389/fphar.2026.1819237) describes faster and higher remission. Its trial row gives survival tests and hazard ratios. Those support faster first remission. They cannot establish a statistically significant week-24 remission proportion difference.
* The other passages concern [a registry](https://doi.org/10.31083/ap51115), [pharmacotherapy](https://doi.org/10.2147/DDDT.S609327) and [older adults](https://doi.org/10.1038/s41386-026-02338-w). The [remaining report](https://doi.org/10.1080/09540261.2025.2597411) was outside this full-text check. This narrow search can miss indirect reuse.

[Supplement 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC12406064.1/jamanetwopen-e2529427-s003.pdf) offers deidentified data to researchers with an approved proposal. No participant records were used. The smallest useful clarification is a table per arm giving week-24 scores below, exactly at and above seven, missing assessments, and first versus current remission, alongside the conference denominators and the prespecified change model output.
