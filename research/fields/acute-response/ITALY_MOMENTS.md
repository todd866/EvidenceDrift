# Could both Italian tables describe the same patient scores?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FITALY_MOMENTS.md). Please use public evidence only.

[Sampogna et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6536685/) partition 294 people by admission status in Table 1 (165/129) and by measures used during hospitalisation in Table 3 (84/210). [Python](italy_moments.py) checks every shared continuous measure. It allows rounding at displayed precision, combines within- and between-group variation, and encloses both sample and population SD conventions. The following ranges are rounding envelopes, not confidence intervals.

| Measure | Mean printed overall | Mean from legal groups | Mean from measures used | SD conflict too? |
|---|---:|---:|---:|---|
| Positive symptoms |3.15–3.25|3.201–3.301|2.593–2.693|Yes|
| Mania/excitement |3.65–3.75|2.577–2.677|3.179–3.279|No|
| Coercion ladder |7.25–7.35|7.271–7.371|7.421–7.521|Yes|

Age, negative symptoms, depression/anxiety and global functioning pass these necessary checks. The check assumes the same visit, patients and definition per variable. The Methods place the ladder at follow-up while the Results also describe a baseline ladder. A different visit or analysis subset could explain discrepancies but would change the interpretation.

## Why changing group sizes alone cannot repair the ladder

Table 1 gives SD 2.4. Its legal groups allow 2.323–2.457. Table 3 allows 1.539–1.659. Even without the group sizes, the Table 3 SDs are at most 1.95 and the means differ by at most 0.90. With group fraction w, the between-group variance is bounded by w(1−w) × 0.90² ≤ 0.2025. Thus the population SD cannot exceed √(1.95² + 0.2025) = 2.002 (rounded). For sample SD, within-group sums of squares have N−2 degrees of freedom, giving an equally decisive bound. [Lean](ItalyMoments.lean) checks the final inequalities conditional on these variance bounds. Reversing the labels would not resolve this. Excluding patients from only one table is a different possibility.

## What later papers used

The [Europe PMC citation query](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/31164841/citations?format=json&pageSize=200) returned 31 records. Eighteen had PMC identifiers. [Screen](italy_paths.py) fetched all 18 XML records and found the reference in all 18. It located structured citation contexts in 17. The remaining [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8057446/) cites a compressed range 38–42 containing reference 40, checked manually. The screen can miss other compressed ranges. Thirteen records were outside this full-text screen.

* The [involuntary treatment review](COERCION_REVIEW.md) repeats an impossible odds ratio in its study table. I found no second instance in the inspected passages.
* The [2025 scoping review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12345834/) cites the Italian study for associations with legal status and satisfaction. The paper provides other evidence for these directions, including a reported satisfaction correlation. An invalid odds ratio does not by itself refute that correlation.
* [Pathways to experienced coercion](https://pmc.ncbi.nlm.nih.gov/articles/PMC11295432/) lists the same Italian study as references 8 and 74. They occur in different citation groups (5–8 and 72–75). The duplicate bibliography entry supplies no additional independent sample. No repeated statistical weighting was established.

These findings attach to particular claims. A database should retain the source, disputed time point and conflicting numbers together, leaving the disputed score distribution unavailable for unqualified pooling.

[How combining admission and stay changes the Swiss network](SWISS_PROJECTION.md)
