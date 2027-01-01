namespace RedBands

-- Express southern and northern retention rates in the same integer units.
-- Even if the south starts with four times as many camps, an exposure
-- ratio greater than eight leaves less than a third of the expected total.
theorem reversal (south north sRate nRate : Nat)
    (pop : south ≤ 4 * north) (pos : 0 < north)
    (rate : 8 * sRate < nRate) :
    3 * (south * sRate) < south * sRate + north * nRate := by
  have h : 2 * (south * sRate) < north * nRate := by
    calc
      _ ≤ 2 * ((4 * north) * sRate) :=
        Nat.mul_le_mul_left 2 (Nat.mul_le_mul_right _ pop)
      _ = north * (8 * sRate) := by
        rw [← Nat.mul_assoc 2, ← Nat.mul_assoc 2, Nat.mul_comm 8 north, Nat.mul_assoc]
      _ < _ := Nat.mul_lt_mul_of_pos_left rate pos
  omega

end RedBands
