-- Twelve trials on eleven sounds give one double. Count half units of response.
-- If the double has r escapes it contributes r half units instead of 2*r.
-- Two removed sounds cost at most four half units. For predator sounds each
-- escape contributes at most one unit to the sum of per-sound fractions.
theorem retainedLower (singles r lost retained : Nat)
    (total : singles + r = 7) (two : r ≤ 2) (cap : lost ≤ 4)
    (balance : retained + lost = 2*singles + r) :
    8 ≤ retained ∧ 36*retained ≥ 18*7 + 18*9 := by omega
-- The second inequality clears denominators in retained/18 - 2/8 ≥ 7/36.
