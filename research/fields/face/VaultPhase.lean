namespace VaultPhase

-- When two additive dosage columns coincide, reallocating an integer
-- coefficient between them leaves every linear prediction unchanged.
theorem transfer (x y a b shift : Int) (same : x = y) :
    (a + shift) * x + (b - shift) * y = a * x + b * y := by
  rw [same, Int.add_mul, Int.sub_mul]
  omega

theorem counts : 1342 + 7 + 6 + 3653 = 2 * 2504 ∧
    100 * (7 + 6) < 5008 ∧ 100 * 11 < 2504 := by decide

end VaultPhase
