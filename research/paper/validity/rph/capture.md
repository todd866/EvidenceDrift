# Which registry metric survives losing 49 patients?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcapture.md). Please use public evidence only.

The [Swedish registry validation](https://link.springer.com/article/10.1007/s00068-023-02244-6) checked emergency ledgers for two randomly selected weeks. Of 88 eligible cases, 39 were registered. All 49 omissions were lower-tier responses, with no severe injury or high-level alert reported. The paper explicitly cautions about sample size. These counts belong to the ledger exercise. The separate chart review of 120 patients does not supply its missing cross-tabulation.

Let h be severely injured patients without a high alert and d be all patients without a high alert among the 39. Restoring the missing cases changes two commonly used measures very differently.

| Measure | As recorded | After restoration |
|---|---|---|
| Missed severe cases / all severe cases | h / all severe | Unchanged |
| Missed severe cases / all without high alert | h / d | h / (d + 49) |
| Severe cases / high alerts | Same numerator and denominator | Unchanged |

For positive h, the second observed rate is at least **88/39 ≈ 2.26 times** the restored rate since d ≤ 39. If h is zero both rates are zero whenever defined. The paper does not report h for this exercise. This conditional bound is not an estimate of the actual rate. [Lean](Capture.lean) proves the inequality and checks which ratios retain their inputs. One missed severe patient outside the registry would already change the first ratio if any severe patient had a high alert.

This matters for [the separate activation study](coordination.md). Knowing that a registry captures severe cases cannot by itself validate a metric whose denominator includes non-severe cases. The 49 omissions must not be imported into another cohort.

## A smaller reporting problem

[Replay of Table 1](swe_capture.py) compares the three printed P values with ordinary uncorrected Pearson statistics, treating the displayed groups as independent for reproduction only.

| Characteristic | Printed | χ² | Reference p, 1 df |
|---|---:|---:|---:|
| Male sex | .366 | .366 | .545 |
| Blunt injury | .451 | .451 | .502 |
| ASA ≥ 3 | .275 | .275 | .600 |

All three printed entries equal the test statistics to three decimals. None changes sides of 0.05. The validation sample may overlap the registry comparison group, so these reference p-values should not be treated as repaired independent-sample inference. The denominator effect above has more potential to change a performance assessment.
