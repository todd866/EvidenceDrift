# Can a defence mechanism tell us how long therapy should last?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FDBT_LINEAGE.md). Please use public evidence only.

A [2026 systematic review, Table 1](https://doi.org/10.56712/latam.v7i4.6326) summarises Euler and colleagues with “Defensas inmaduras requieren tratamiento estándar (12m) para mejorar.” Read as a duration rule, this implies that improvement requires twelve months in the presence of immature defences. The original study found opposite associations within that category. Even the outcome being improved needs naming. The study modelled self-harm frequency.

## What the category erased

[Euler et al., Table III and discussion](https://doi.org/10.1080/10503307.2024.2334053) used 60 Toronto treatment completers, 30 per arm, drawn from the 240 participants in the Canadian FASTER trial. The reported time × duration × predictor interactions are incidence rate ratios from separate models. Values below and above one describe opposite directions of interaction under the same coding.

|Measure|Interaction IRR (95% CI)|p|
|---|---:|---:|
|Overall defensive functioning|0.94 (0.83–1.08)|0.406|
|Major image distortion|1.13 (1.06–1.21)|<0.001|
|Minor image distortion|0.91 (0.85–0.97)|0.006|

The authors separately report a non-significant interaction for the immature-defence composite. In the six-month arm, higher major image distortion was associated with smaller reductions in self-harm, while higher minor image distortion was associated with greater reductions. Neither pattern establishes that a person with a given score would do better if assigned twelve months. The two scores can coexist. These are not mutually exclusive patient types.

The [Lean check](DBTLineage.lean) shows exactly what is lost. Even choosing any coefficient inside each of the two printed subtype intervals, a function receiving only their common label cannot recover which side of one each interaction lies on. This statement about reported estimates gives no guarantee about true effects or replication.

Two further problems arise at intake. Raters used recordings of early therapy, normally session six, with substitutions described under Procedure and Assessments. A score recorded during treatment cannot be read directly from an intake record. The analysis also selected people who completed their assigned course. Completion is unknown when choosing that course. A decision at session six would need its own comparison among those still in care then, including people who subsequently leave.

## How many independent comparisons are there?

The [review's results table](https://revistalatam.redilat.org/index.php/lt/article/download/6326/11522) contains 25 reports. It labels secondary analyses. Linking six rows to their parent trials gives the following accounting.

|Trial|Reports and sample sizes|Sum across rows|Originally randomised|
|---|---|---:|---:|
|Canadian FASTER|[McMain](https://doi.org/10.1159/000525102) 240, [Traynor](https://doi.org/10.1017/S0033291723003197) 240, [Euler](https://doi.org/10.1080/10503307.2024.2334053) 60|540|240|
|Oslo adolescent trial|[Dibaj trajectories](https://doi.org/10.1177/13591045231177374) 77, [Mehlum adult follow-up](https://doi.org/10.1007/s00787-025-02856-w) 61, [Dibaj adult follow-up](https://pubmed.ncbi.nlm.nih.gov/39470788/) 61|199|77|

These six rows trace to two randomisations with 317 enrolments. Adding across papers would yield 739. This is a [demonstration of counting risk](dbt_lineage.py). The narrative review does not present 739 as a participant total or pool these six as independent effects. Grouping just these rows leaves 21 report groups, not an estimate of the number of trials. One other row itself covers six trials.

The Canadian trial compares two durations of DBT. It cannot estimate the benefit of starting DBT versus no DBT. Traynor's pretreatment inhibitory-control analysis explicitly cautions against definitive clinical implications. Neither secondary paper independently replicates the other's moderator. The Oslo reports address a different population, comparator and time course.

## Following the NHS result forward

The review includes both the [182-person service report](https://doi.org/10.1017/S1754470X23000211) and a [five-year analysis](https://doi.org/10.1017/S135246582400016X) describing the same national programme, with 167 assessed as suitable and 112 completers in the latter analysis. The second paper explicitly identifies the programme and limits its clinical change analysis to completers. Shared service is established. Exact participant overlap remains unresolved, so these rows were left separate.

The review mentions educational and occupational improvement in its discussion of functional effects. Its row for the 182-person report does not repeat [the disputed work and education statistic](DBT_SERVICE.md). I found no attribution specific enough to trace that claim to this statistic, and no evidence here of a guideline changing because of it.

For a clinical evidence system, retain the parent randomisation, comparator, measurement time, selection on completion and the direction of each subtype result. A short summary that drops these details can turn exploratory findings into an apparently actionable rule.
