# How many retrievals ever reach transfer?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fclinic_path.md). Please use public evidence only.

The [clinic size comparison](clinic_growth.md) identified 218 same-state pairs of IVF clinics in the 2023 CDC release for ages 38–40. Each clinic led the other by at least five percentage points on one live-birth rate. R led per intended retrieval and T per transfer. In all 218 pairs, R recorded more transfers per actual retrieval. **Even with a two-transfer cap, the published counts allow either clinic to have reached transfer more often in 128 pairs.**

## Where the rankings split

The [prespecified comparison](clinic_path_plan.md) includes 136 clinics across 18 states. Write I for intended retrievals, A for actual retrievals and X for transfers. Then X/I = (A/I)(X/A). Taking mean log ratios of R versus T gives 0.033872 for A/I and 0.628668 for X/A. The geometric mean ratios are about 1.034 and 1.875. Only 132 pairs favour R on A/I. The second term accounts for about 95% of the mean log gap. This describes a sample selected for opposite rankings. The [common numerator identity](ClinicOrder.lean) already requires a difference in X/I in the absence of rounding. These comparisons cannot estimate the causal effect of clinic policy.

## Two different histories behind the same report

Consider 100 actual retrievals, 80 transfers and 20 live-birth deliveries. Forty retrievals could each supply two transfers, or 80 could each supply one. In either allocation, assign 20 deliveries to the last transfer of 20 different retrievals. The reported delivery rates are identical. The fraction reaching transfer is 40% or 80%.

The [first Lean proof](ClinicPath.lean) gives the exact range of possible numbers K reaching transfer with positive X, from 1 through min(A,X), using counts alone. Both strict orderings are possible in all 7,215 included pair comparisons across three years and four age bands with gaps of at least 0.1 point. Those comparisons reuse clinics. Counts alone allow extreme allocations.

The [second proof](CappedReach.lean) constructs a list of K positive transfer counts summing to X, each at most C, exactly when K ≤ X ≤ KC for positive C. In the exploratory sensitivity analysis, assume D deliveries each require a distinct reached retrieval. Mark D of those K entries as successful on their last transfer. The lower bound becomes max(1,D,ceil(X/C)). This assumes one retrieval origin for each transfer, with no extra constraints on timing, embryo availability or linkage. Caps are hypothetical. Lean verifies the allocation mathematics. It cannot certify those clinical assumptions.

| Maximum transfers per actual retrieval | Incompatible pairs | R necessarily higher on K/A | T necessarily higher | Either strict order possible |
|---|---:|---:|---:|---:|
| Unlimited with distinct successes | 0 | 22 | 0 | 196 |
| 4 | 0 | 23 | 0 | 195 |
| 3 | 0 | 27 | 0 | 191 |
| 2 | 0 | 90 | 0 | 128 |
| 1 | 41 | 177 | 0 | 0 |

For the same two-transfer scenario, both orders are possible in 392 of 456 compatible under-35 pairs, 259 of 324 at 35–37 and 1 of 17 over 40. The age dependence matters. All scenarios count pairs with an attainable tie at a boundary separately.

**What to collect.** Publish the count of distinct retrievals linked to at least one transfer within the same follow-up window, alongside A and X. That single extra count identifies K/A and the average transfers per reached retrieval X/K. Explaining why a retrieval did not reach transfer requires more information, including planned banking, follow-up and patient decisions.

## One arithmetic exception

Across 5,452 clinic-age-year cells, 3,030 had three positive denominators and three decimal percentages. Of these, 3,029 admitted exactly one common whole number of deliveries allowing either tie at ±0.05 percentage points. The remaining under-35 cell in 2023 reports 25.5% of 47 intended retrievals, 23.9% of 46 actual retrievals and 25.5% of 47 transfers. These require **12, 11 and 12** respectively. All 1,133 comparable triples of decimal rates in the [second 2023 CDC table](https://data.cdc.gov/d/cchw-gdwa) agreed with the [summary](https://data.cdc.gov/d/9tjt-seye), including that exception. The two tables share a source. Rounding cannot explain the difference. A definition, linkage or reporting difference remains possible. We excluded the cell. This is a failure of a common-count assumption, with no basis for attributing misconduct.

[Summary acquisition](clinic_path_fetch.py) covers [2020](https://data.cdc.gov/d/4yy2-qa9v), [2021](https://data.cdc.gov/d/24w5-nppr) and 2023. [Audit](clinic_path.py) uses Q301/305/308 and Q303/306/309, excluding suppressed and fraction-formatted rates and the national row. Results report cell counts once per threshold, so sum only one threshold. [Cross-check inputs](clinic_path_verify_fetch.py) and [sensitivity analysis](clinic_path_sensitivity.py) use Q011/015/019. [CDC interpretation guidance](https://www.cdc.gov/art/success-rates/interpret.html) explains the reporting lag, one-year window and limits on clinic comparisons.

[What patients are told about transfer rates](clinic_advice.md)
