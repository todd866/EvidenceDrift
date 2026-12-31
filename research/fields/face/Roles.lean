-- Suppose contribution from A remains 1/10. Frequencies in millionths.
-- Even fixing A at 100%, the other nine tenths can keep the mean below half.
theorem minority_cap (a b : Nat) (cap : a ≤ 1000000) (low : b ≤ 444444) :
    a + 9 * b < 10 * 500000 := by omega

-- In units of one ten-thousandth, base risk is 100, added risk 300 and
-- protection offsets 3/10. Moving cost share from .1 to .5 changes
-- B's cost from 100 to 500/9. B's benefit is exactly 40.
-- It remains below cost in both. At .9 cost share B's cost is 100/9.
theorem role_B_slope :
    40 < 100 ∧ 9*40 < 500 ∧ 100 < 9*40 := by decide
