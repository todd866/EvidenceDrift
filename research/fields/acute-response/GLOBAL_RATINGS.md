# Whose global judgment enters depression trial results?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FGLOBAL_RATINGS.md). Please use public evidence only.

Of 246 randomized drug and placebo records with a posted Hamilton depression or MADRS title match, **133** had a posted clinician global title match and **nine** had a patient global match. This is a difference in what a search can recover. Patients can also report symptoms, functioning, quality of life and harms through other instruments.

## What the registry exposes

The [ClinicalTrials.gov API](https://clinicaltrials.gov/data-api/api) returned 807 records for the condition query Major Depressive Disorder with results, data timestamp 2026-12-29T10:00:05. We kept 322 marked randomized with a drug intervention and a placebo comparator arm. Those labels need not describe the same comparison. The broad condition search includes other indications and comorbidities.

| Outcome title screen | Any listed | Posted | Posted primary |
|---|---:|---:|---:|
| Hamilton depression or MADRS | 247 | 246 | 219 |
| Clinical global impression or CGI | 156 | 154 | 4 |
| Patient global terms or PGI | 12 | 11 | 1 |

Counts are distinct records per row, with overlap. The last row deliberately includes severity, change and domain-specific measures. Its one posted primary match concerns [fatigue](https://clinicaltrials.gov/study/NCT01254305?tab=results). Title matching can miss unrecognized names, embedded outcomes or outcomes available only in articles. A registry absence cannot distinguish noncollection from nonreporting.

## Where both judgments can be read

Six records give two-arm mean depression changes and patient global improvement or change means at corresponding nominal endpoints. Each cell lists active then placebo. Lower favors the active treatment when its number is smaller. The scales have different units, participants can differ by measure and some analyses carry earlier values forward.

| Registry and phase | Depression change | Patient global rating |
|---|---|---|
| [Duloxetine maintenance, week 86](https://clinicaltrials.gov/study/NCT00105989?tab=results) | HAM-D +1.40 vs +4.36 | 1.72 vs 2.34 |
| [Duloxetine, week 13](https://clinicaltrials.gov/study/NCT00406848?tab=results) | HAM-D −7.42 vs −7.15 | 2.74 vs 3.02 |
| [Trazodone, week 8](https://clinicaltrials.gov/study/NCT00775203?tab=results) | HAM-D −11.4 vs −9.3 | 2.6 vs 2.8 |
| [Duloxetine, week 8](https://clinicaltrials.gov/study/NCT01000805?tab=results) | MADRS −16.77 vs −12.73 | 2.56 vs 3.04 |
| [Duloxetine, week 8](https://clinicaltrials.gov/study/NCT01070329?tab=results) | MADRS −14.96 vs −10.77 | 2.48 vs 3.17 |
| [BI 1358894, week 6](https://clinicaltrials.gov/study/NCT04423757?tab=results) | MADRS −9.98 vs −13.36 | 2.8 vs 2.8 |

Five point comparisons favor active on both measures. One favors placebo on MADRS with a displayed tie on patient rating. No opposite directions. Four concern the same drug. This is a descriptive check, not an estimate of agreement across independent drug classes.

The six remaining title hits concern [severity](https://clinicaltrials.gov/study/NCT03227224?tab=results), [suicidality](https://clinicaltrials.gov/study/NCT02133001?tab=results), fatigue, [bowel symptoms](https://clinicaltrials.gov/study/NCT01337609?tab=results), missing results below and [four ketamine arms](https://clinicaltrials.gov/study/NCT01627782?tab=results). In the last record the PGI-C median rows carry full-range limits plus an extra API spread field. All four spreads reproduce the baseline MADRS SDs in order. The four PGI-S change spreads also match the day-29 MADRS change spreads, including an unavailable value. Use the declared range fields. The extra numbers may be a data export artifact and do not establish a problem in the underlying observations.

## Which finding reaches readers?

Of eight linked abstracts checked by the script, only the [trazodone abstract](https://pubmed.ncbi.nlm.nih.gov/19724732/) matched the patient global wording. It names the measure in Methods. [Table 4 and the discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC2719441/) report both outcomes. With last observations carried forward, HAM-D response was 109/202 versus 84/204 (+12.78 percentage points). Patient global response was 90/176 versus 80/183 (+7.42). The latter missed significance in the modified intention-to-treat analysis and reached it in a per-protocol analysis. Selection and observation rules matter. Unlike our [matched-person audit](OBSERVED_PATHS.md), these unequal denominators cannot identify who disagreed. The eight abstracts are a targeted check including secondary papers, not a publication census.

## When the significance threshold occupies the result field

[Registry definitions](https://clinicaltrials.gov/policy/results-definitions) distinguish the calculated p-value from comments describing the significance threshold. Eight of 807 records had at least two primary analysis entries written as less than .05 or .025. This flag can include entirely valid results. Two cases illustrate why a machine should check the test and source.

**Venlafaxine after spinal cord injury.** [NCT00592384](https://clinicaltrials.gov/study/NCT00592384?tab=results) has p < .025 for both primary mixed-model comparisons with Bonferroni comments. The [JAMA Psychiatry report](https://jamanetwork.com/journals/jamapsychiatry/fullarticle/2091662) gives p = .42 for the full HAM-D and .02 for the Maier core subscale. A literal registry reading turns one positive result into two. Both sources describe the 12-week treatment-by-time comparison. The cutoff may have been entered twice. The registry also marks all 12 secondary rows unposted, including patient global impression. The paper reports a disability benefit, so unposted here does not mean unpublished. The [spinal injury guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC7993020/) specifically cites core symptom improvement. That wording survives this check. We found no evidence the discrepancy changed the recommendation.

**Acamprosate added to escitalopram.** Three [registry analyses](https://clinicaltrials.gov/study/NCT00452543?tab=results) give p < .05 with comments describing a prespecified threshold. The entries also label noninferiority while describing no-difference null hypotheses. The [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC3794470/) reports no significant between-group drinking difference. The tests cannot safely be equated.

There is a second clue. The registry labels 61 ± 53 and 61 ± 86 as drinking days. Those four numbers match the paper’s **drinks per month**. For 11 placebo participants, even a change bounded by −85 and +85 days cannot give mean 61 and sample SD 86. Allowing rounding, a symmetric whole-day bound must reach at least 102, since 10 × 85.5² ≤ 11 × (bound² − 60.5²). This lower bound is necessary only. The registry also mentions variable recall periods, so longer windows could evade it. Verify units and recall windows before reuse.

## Verification

[Python](global_ratings.py) runs live queries, prints SHA-256 of sorted newline-separated identifiers, checks selected record fields and searches Europe PMC abstracts. Frame fingerprint 78e76ccb4c835ebe5a36fb0c0bb182199db196fbdaf0cf525b57e2564ecf0461. Results can change with registry edits. Article tables and guideline interpretation were checked manually. [Lean](GlobalRatings.lean) verifies the integer implication from the assumed moment inequalities. It cannot identify which variable was measured. No claim about intent follows from these findings.
