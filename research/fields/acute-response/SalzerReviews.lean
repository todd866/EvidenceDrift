import Std

-- Thousandths. Even allowing rounding of both published figures,
-- a control dispersion printed 1.48 cannot yield SD 10.68 by sqrt(50).
theorem control_conversion_impossible (sd se : Nat)
    (a : 10675 ≤ sd) (b : se ≤ 1485)
    (h : sd^2 = 50 * se^2) : False := by
  have lo := Nat.pow_le_pow_left a 2
  have hi := Nat.pow_le_pow_left b 2
  omega

-- Hundredths of g. Even rounding outwards at both ends, zero is
-- inside each of the two published functional intervals.
example : (-2 : Int) + 1 ≤ 0 ∧ 0 < (18 : Int) - 1 ∧
    (-1 : Int) + 1 ≤ 0 ∧ 0 < (13 : Int) - 1 := by decide
