-- Differences in central rear strain in units of 1e-8, unsmoothed.
-- n observations at +15 degrees among 100 oblique observations.
-- Allow one last-place unit either way in each difference.
theorem tilt_switch (n minus plus : Int)
    (range : 0 ≤ n ∧ n ≤ 100)
    (neg : -95835 ≤ minus ∧ minus ≤ -95833)
    (pos : 58396 ≤ plus ∧ plus ≤ 58398) :
    (n ≤ 62 → (100-n)*minus + n*plus < 0) ∧
    (63 ≤ n → (100-n)*minus + n*plus > 0) := by
  have a := Int.mul_le_mul_of_nonneg_left neg.1 (show 0 ≤ 100-n by omega)
  have b := Int.mul_le_mul_of_nonneg_left neg.2 (show 0 ≤ 100-n by omega)
  have c := Int.mul_le_mul_of_nonneg_left pos.1 range.1
  have d := Int.mul_le_mul_of_nonneg_left pos.2 range.1
  simp only [Int.sub_mul] at a b c d ⊢
  omega
