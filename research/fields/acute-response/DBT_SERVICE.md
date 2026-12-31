# Who gets counted as back in work or education after DBT?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FDBT_SERVICE.md). Please use public evidence only.

A [UK specialist NHS service evaluation](https://doi.org/10.1017/S1754470X23000211) reports improved engagement with work or education. Its published counts rise, but the paired test in [Table 2](https://static.cambridge.org/binary/version/id/urn%3Acambridge.org%3Aid%3Abinary%3A20231019021126894-0506%3AS1754470X23000211%3AS1754470X23000211_tab2.png?pub-status=live) cannot be reconstructed under the stated binary analysis and ordinary percentage rounding. This matters because competing work or education commitments were themselves a reported reason for leaving.

## Where the observation starts

The April 2015–April 2021 cohort predates [NICE NG225](https://www.nice.org.uk/guidance/ng225/chapter/Recommendations#interventions-for-self-harm). It shows how one specialist service operated before the recommendation. It cannot measure adoption of that guideline or national access.

* 182 began pre-treatment. The number of eligible young people never referred is unknown.
* 27 left before signing up. Of the 155 who started therapy, 39 left during treatment and 116 completed. Completion was 74.8% of starters or 63.7% of pre-treatment entrants.
* Conflicting commitments including work and education were reported for 37% of pre-treatment exits and 15% of treatment exits. Other reasons included perceived improvement, travel and admission. Counting every exit as treatment failure would erase these differences.
* Those leaving during therapy had higher baseline emotion dysregulation scores than completers. Only up to six of those 39 contributed sufficient secondary questionnaire data. This loss cannot be applied to all outcomes. Table 2 includes 140 for incident counts and 150 for emergency attendance.

The service reports that the average incident count fell from 7.31 to 1.59 in the first versus final eight weeks among the 140. There is no concurrent comparison group. The end of therapy is also a different elapsed time for early exits and completers.

## A paired result that needs clarification

Table 2 gives **124 (80%)** at assessment and **137 (89%)** at the end, with McNemar χ² = **13.64**. The methods specify a binary status, pairwise deletion and exclusion of pre-treatment exits.

If both counts describe the same people, let L lose engagement and G gain it. Then G − L = 13. The ordinary statistic is 169 / (G + L), at most 13. Continuity correction only lowers it. For 155 pairs there are 19 possible tables. With 13 gains and no losses the exact two-sided binomial p is 0.00024. With 31 gains and 18 losses it is 0.08543. Both produce the same net change. Neither example is asserted to be the observed pairing.

What if the percentages describe different available samples? With at most 155 starters, nearest whole-percent rounding implies 155 assessed at baseline and 154 at the end. The paired baseline then has 123 or 124 engaged. Across all 36 compatible tables neither the ordinary nor continuity-corrected statistic rounds to 13.64. Exact p values can again fall either side of 0.05.

A transcription error, different coding or another analysis set could explain this. The aggregate counts do not settle significance. The minimum clarification is a paired two-by-two table, the numbers missing at each time and the precise test. No individual records are needed. This check does not invalidate the separate self-harm results.

## What a service audit should retain

Starting with referrals, record whether treatment was offered and taken up, why people left, and work or study status at a common follow-up even after exit. Separately record participation intensity and whether the schedule displaced participation. The binary category treats staying in school, returning to school and switching from work to study as equivalent at the end. Only the transitions distinguish maintaining a role from recovering one.

[Guideline evidence](DBT_POOL.md) · [Exact enumeration](dbt_service.py) · [Lean proof](DBTService.lean)
