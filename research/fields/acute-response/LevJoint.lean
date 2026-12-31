-- Conditional on the maximum-coverage reconstruction and a common symptom rule.
-- a and p are additional joint successes among unclassified participants.
theorem tipping (p : Int) :
    282 * 1032 < (134 + p) * 1566 ↔ 52 ≤ p := by omega

theorem noReversalAtEqualOrHigherDrugRate (a p : Int)
    (h : a * 146 ≥ p * 266) (hp : 0 ≤ p) :
    (282 + a) * 1032 > (134 + p) * 1566 := by omega

theorem symptomCeilingAllowsEither :
    134 + 52 ≤ (222 : Int) ∧ 52 ≤ (146 : Int) ∧
    282 * 1032 < (134 + 52 : Int) * 1566 ∧
    282 * 1032 > (134 : Int) * 1566 := by decide
