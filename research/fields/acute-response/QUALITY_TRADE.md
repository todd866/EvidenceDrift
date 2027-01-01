# When symptom and quality-of-life scores agree, who left treatment?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FQUALITY_TRADE.md). Please use public evidence only.

In 19 of 21 drug–placebo comparisons, depression scores and patient-rated quality of life pointed in the same direction. In 11 of the 13 comparisons with both a favorable direction on both scales and usable withdrawal data, **more participants left because of adverse events as a proportion of the active arm**. These are signs of point estimates. Some differences are tiny. The scores and withdrawals need not describe the same people.

## A correction to the scope of the earlier screen

Our [previous audit](GLOBAL_RATINGS.md) found nine patient global title matches in 246 records. A broader title search finds 103/246 (41.9%) with at least one of the following posted measures. Counts overlap.

| Screen | Any posted match | Primary match |
|---|---:|---:|
| Global patient rating | 9 | 0 |
| Selected symptom questionnaires including PHQ-9, BDI and QIDS-SR | 36 | 1 |
| Sheehan disability or SDS | 58 | 0 |
| Quality of life or health status including SF-12, SF-36 and EQ-5D | 37 | 0 |

The sole primary hit was [QIDS-SR](https://clinicaltrials.gov/study/NCT00896363?tab=results). The denominator already requires a posted Hamilton depression or MADRS title match. These figures cannot estimate how often patient outcomes are primary across psychiatry. Acronyms can be ambiguous, informants can differ, and the search misses other instruments and outcomes in free text. The distinction worth investigating is how much authority these outcomes carry when trials are summarized.

The broader screen matched 91/174 industry-led records and 12/72 others. Restricting the condition field to three literal major depressive disorder labels gave 81/144 and 7/46. This goes against a simple claim that industry records necessarily contain less patient-oriented information. Trial size, study type, reporting resources and era remain possible explanations. Sponsor class alone cannot establish bias in either direction.

## Matched comparisons

Eighteen records named enjoyment or the Q-LES-Q family and 13 had a primary Hamilton depression or MADRS match. We used the first reported total or general score for the corresponding treatment phase, excluding separate satisfaction items. The [Q-LES-Q short form](https://www.ncbi.nlm.nih.gov/books/NBK409740/) measures reported enjoyment and satisfaction. It can share content with depressive symptoms. We compared directions within each trial, without equating scale units or pooling different follow-up times.

| Direction of printed arm means | Dose comparisons |
|---|---:|
| Both favor active | 15 |
| Both favor placebo | 4 |
| Symptoms favor active, quality of life favors placebo | 1 |
| Symptoms tied, quality of life favors active | 1 |

The one opposite direction is fragile. In [NCT01153347](https://clinicaltrials.gov/study/NCT01153347?tab=results) the 4 mg twice-daily group improved by 0.1 MADRS points more than placebo, while quality of life improved by 1.88 points less. Neither comparison cleared .05. The apparent agreement elsewhere also does not imply significant benefit. A trial can contribute several doses sharing one control.

## Withdrawals tell a different part of the story

We matched adverse-event withdrawals to the corresponding randomized phase in 11 records. We omitted [a longer overall flow window](https://clinicaltrials.gov/study/NCT00406848?tab=results) and [a flow table without reasons](https://clinicaltrials.gov/study/NCT04479852?tab=results). Combining active doses within a trial counts each placebo arm once. We divide by phase starters and give trials equal weight. Positive differences mean more exits on active treatment.

| Trials | Higher adverse-event exit rate | Mean difference, percentage points | All noncompletion | Remaining noncompletion |
|---|---:|---:|---:|---:|
| All 11 | 10/11 | +1.90 | +1.20 | −0.70 |
| Exclude two fixed-dose TC-5214 studies | 8/9 | +1.26 | −0.41 | −1.67 |
| Exclude all four TC-5214 studies | 6/7 | +1.41 | −0.28 | −1.70 |
| Literal major depression subset | 9/10 | +1.77 | +1.42 | −0.35 |

The broad condition search admitted [a bipolar depression trial](https://clinicaltrials.gov/study/NCT03249376?tab=results), removed in the last row. In [one flexible-dose study](https://clinicaltrials.gov/study/NCT01157078?tab=results), six participants in each arm departed for adverse events. Denominators of 159 and 160 alone give a positive sign. The magnitudes matter. Fewer departures for other reasons can offset more adverse-event departures. Those remaining reasons include more than inadequate efficacy. The table does not measure net benefit or prove medication causation.

## Two fixed-dose trials

The [joint paper](https://pubmed.ncbi.nlm.nih.gov/25602163/) reports no significant improvement on MADRS or secondary outcomes. The registry also shows a dose-specific tolerability signal. These two trials were selected after inspection.

| Trial | Adverse-event exits at ascending doses | Placebo | Highest dose minus placebo |
|---|---|---|---:|
| [NCT01153347](https://clinicaltrials.gov/study/NCT01153347?tab=results) | 3/160, 9/160, 21/160 | 7/161 | +8.78 pp |
| [NCT01197508](https://clinicaltrials.gov/study/NCT01197508?tab=results) | 10/174, 13/174, 23/174 | 3/174 | +11.49 pp |

At 4 mg twice daily the crude combined rates were 44/334 (13.2%) versus 10/335 (3.0%). Lower doses differed between studies. We use the posted flow denominators throughout. The first table sums to 641 starters while the abstract says 640 randomized. That one-person discrepancy remains unresolved. The [flexible-dose studies](https://pubmed.ncbi.nlm.nih.gov/24507016/) cannot identify the same fixed-dose effect.

The 14-item quality-of-life summary excludes the separate medication satisfaction and overall life satisfaction questions. At the highest dose in the first trial, medication satisfaction favored placebo at nominal p = .033. In the second, overall life satisfaction favored placebo at nominal p = .033. These are different items among many comparisons, insufficient to establish replication.

Of the 44 high-dose adverse-event withdrawals, **at least 16 and at most 44** must overlap the quality-of-life total analysis sets if they share the posted starter rosters. The first analysis includes 144 of 160 starters and the second 162 of 174. For the medication satisfaction item, denominators of 124 and 151 permit zero overlap. Neither inclusion nor imputation proves a final rating was obtained after withdrawal. The missing information is the joint history of side effects, stopping, follow-up and perceived benefit.

[Executable audit](quality_trade.py) uses the ClinicalTrials.gov API snapshot timestamp 2026-12-29T10:00:05, checks the original 322-record identifier fingerprint and prints every matched comparison. It uses live data, so later edits can change results. [Lean](QualityTrade.lean) verifies the sharp overlap bounds under the common-roster assumption. Neither analysis uses participant records.
