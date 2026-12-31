# When the guide contradicts its own numbers

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fclinic_advice.md). Please use public evidence only.

[IVF Clinic Data](https://ivfclinicdata.com/guides/how-to-read-cdc-ivf-success-rates) tells readers “Per-transfer rates are always higher” and links to a [second guide](https://ivfclinicdata.com/guides/ivf-success-rate-measures-explained). Under “Measures for all own-egg patients” that page repeats the claim and gives the national 2022 rates that disprove it. For patients under 35, live-birth deliveries were **49.1% per transfer versus 49.7% per intended retrieval**. Both guides display an update date of 30 September 2026. These are two pages on one independent website. The claim is the publisher's, not CDC guidance.

[CDC's 2022 summary](https://data.cdc.gov/d/xxba-k32n) gives 63,474 transfers and 62,780 intended retrievals. Some cycles never reach transfer, but one retrieval can contribute several transfers during [CDC's follow-up window](https://www.cdc.gov/art/success-rates/interpret.html). With a common positive numerator, the transfer rate is higher exactly when there are fewer transfers than intended retrievals. [Lean](RateAdvice.lean) verifies that rule and shows the national ordering survives rounding even if the delivery counts differ. Its integer witness is one possible count, not an observed total.

## How often does the advice point the wrong way?

| Age | Eligible clinic-age-year cells | Lower per transfer | At least 5 percentage points lower |
|---|---:|---:|---:|
| Under 35 | 1,492 | 759 (50.9%) | 447 |
| 35–37 | 1,229 | 189 (15.4%) | 59 |
| 38–40 | 1,017 | 25 (2.5%) | 3 |
| Over 40 | 526 | 1 (0.2%) | 0 |
| All | 4,264 | 974 (22.8%) | 509 |

The under-35 proportion ranged from 161/379 in 2023 to 205/372 in 2020. In 2022 alone, 197/373 under-35 clinics ran counter to the rule, including 102 with a gap of at least five points. In the [planned](clinic_advice_plan.md) 2023 example, 101 deliveries are compatible with 63.1% of 160 intended retrievals and 58.0% of 174 transfers.

These are repeated clinic observations with equal weight. They cannot estimate the probability of a patient being misled. Excluding ties from the count of strict reversals makes the test conservative. Requiring a common integer delivery count across three rates still leaves 947 reversals among 4,131 eligible cells. We added 2022 to that secondary check after reading the linked guide. The 2020 summary duplicates identical national rows in the selected fields. The audit collapses those rows and rejects conflicting ones.

## What the institutional evidence adds

The [Australian competition regulator](https://www.accc.gov.au/media-release/ivf-success-rate-claims-under-the-microscope) documented changes to clinic websites after investigating success claims, including pregnancy comparisons alongside baby photographs. A [California website study](https://oatext.com/Variations-in-internet-self-reporting-of-infertility-success-statistics-in-California-infertility-practices.php) found 34 of 62 practices published success data, and higher cycle volume predicted publication. Its Table 2 reports adjusted odds of publication multiplying by 2.33 per 100 additional fresh non-donor cycles (95% CI 1.31–4.14). Its historical fresh-cycle definitions differ from the cumulative measures here.

A [US physician survey](https://pubmed.ncbi.nlm.nih.gov/32071729/) found that 121/282 respondents said public reporting affected their own management. The survey response rate was 31.7%. Neither that survey nor the advertising studies establish the reach of these two guides, patient decisions caused by them, or the motives behind their wording.

Structured claims · [Analysis](clinic_advice.py) · All comparisons · [Denominator checks](clinic_path.md). The four pinned success-rate tables are [2020](https://data.cdc.gov/d/3x54-3thk), [2021](https://data.cdc.gov/d/ey8b-ejrf), [2022](https://data.cdc.gov/d/6b72-bttu) and [2023](https://data.cdc.gov/d/cchw-gdwa). F009 Q011 and Q019 must both be positive decimal percentages. Fraction-formatted and suppressed rates are outside scope. The linked claims were transcribed manually. The test binds the transcription to the saved CDC results and does not monitor future edits.

[Did clinic demand change specifically with the information patients could see?](report_card.md)
