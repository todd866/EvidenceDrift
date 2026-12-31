-- Printed placebo event totals reconcile exactly under repeated controls.
theorem repeated :
    1040 + 2 * 176 + 186 = 1578 ∧
    216 + 2 * 38 + 32 = 324 ∧
    35 + 2 * 3 + 3 = 44 := by decide

-- Crude risks only. Neither inequality compares trial-adjusted estimates.
theorem mixedDenominator :
    405 * 1040 < 324 * 1583 ∧
    405 * 1040 > 216 * 1583 ∧
    405 * 1578 > 324 * 1583 := by decide
