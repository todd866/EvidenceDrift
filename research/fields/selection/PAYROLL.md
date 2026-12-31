# Does symptom improvement show up in payroll records?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FPAYROLL.md). Please use public evidence only.

Yes, on average in an earlier English cohort. The [ONS bulletin](https://www.ons.gov.uk/peoplepopulationandcommunity/healthandsocialcare/mentalhealth/bulletins/theimpactofnhstalkingtherapiesonmonthlyemployeepayandemploymentstatusengland/april2014todecember2022) links 2016–20 referrals to HMRC payroll through 2022. It covers linked census participants aged 25–60 at referral with clinical caseness, including depression and anxiety. These are published model estimates. [Our check](payroll.py) reads the [aggregate workbook](https://www.ons.gov.uk/file?uri=%2Fpeoplepopulationandcommunity%2Fhealthandsocialcare%2Fmentalhealth%2Fdatasets%2Ftheimpactofnhstalkingtherapiesonmonthlyemployeepayandemploymentstatusengland%2Fapril2014todecember2022%2Fdatasetnhstt.xlsx) and does not refit the restricted records or recover the 2024–25 employment transitions.

## Who counts as a success?

| Table 1 | Improved or recovered | Unchanged or deteriorated | Missing |
|---|---:|---:|---:|
| Completed scheduled treatment | 518,335 | 73,759 | 1,206 |
| Dropped out or refused offered treatment | 127,046 | 117,987 | 3,794 |

These columns reproduce the Table 31 groups exactly after excluding 5,000 missing labels. Completion used as a classifier for symptom response disagrees on 200,805 of 837,127 classified people (24.0%). [Lean](Real.lean) bounds the full-cohort discrepancy between 23% and 25% under every assignment of missing labels. This is a hypothetical substitution. ONS distinguishes the two questions. People in both groups had attended therapy. Noncompletion is a poor substitute for an untreated control.

Tables 32–33 compare reliable improvement or recovery with no change or deterioration. In year three the estimated differences in change were **£49.70/month** (reported interval £43.20–£56.20, 2023 prices) and **2.7 percentage points** (2.5–2.9) in receiving any employee pay. Both intervals lie above zero in all seven post periods. Two of four earlier employment intervals also exclude zero. Response is observed after starting therapy. Changes in work can affect symptoms, and common shocks can affect both. These estimates establish an association. They cannot identify a treatment mechanism or individual recovery.

## Which completion estimate deserves more weight?

Tables 2 and 29 estimate the completion contrast against the reference year including the first therapy quarter. In year two the monthly earnings estimate moves from −£8.50 (−£13.00 to −£3.90) without inverse probability weights to +£16.90 (£11.60 to £22.20) with them. All seven annual signs flip. For years one through six the respective intervals exclude zero in opposite directions. This is a comparison of correlated models, not a test of their difference.

The unweighted comparison already diverges before treatment. Across four earlier periods the mean absolute pay coefficient falls from £17.25 to £3.35 with weighting. Four earlier intervals exclude zero before weighting and one afterwards. That favours adjustment on this diagnostic. For paid employment (Tables 3 and 30) three earlier weighted intervals still exclude zero. Counts use displayed limits, with zero treated as included. Follow-up varies by entry date and the annual estimates share participants.

[Lean](Real.lean) illustrates a conditional sensitivity calculation. Treat £16.90 as exact and suppose upward residual bias stays below or equal to the largest absolute earlier weighted coefficient (£5.70). At least £11.20 remains. Earlier coefficients cannot guarantee that bound after therapy. This is point-estimate arithmetic, excluding sampling uncertainty. ONS published both specifications. A sign reversal alone supplies no evidence of suppression.

The missing decision-relevant comparison is a joint trajectory of symptoms, payroll, patient-chosen functioning and reasons for stopping, with an independently assigned treatment offer or other justified causal design. PAYE misses unpaid activity and self-employment. The published positive association weighs against a blanket claim that symptom gains have no external correlate.

[Does random assignment to therapy change work outcomes in Norway?](NORWAY.md)
