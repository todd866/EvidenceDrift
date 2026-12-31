import Std

namespace ClinicSelection

-- Complete the observed clinic counts to any rational population share
-- a/(a+b) strictly between 0 and 1, with unspecified non-attendance.
theorem completion (cases other a b : Nat) (ha : 0 < a) (hb : 0 < b) :
    ∃ k : Nat, 0 < k ∧ cases ≤ k*a ∧ other ≤ k*b := by
  let k := cases + other + 1
  refine ⟨k, by unfold k; omega, ?_, ?_⟩
  · exact Nat.le_trans (by show cases ≤ k; unfold k; omega)
      (Nat.le_mul_of_pos_right k ha)
  · exact Nat.le_trans (by show other ≤ k; unfold k; omega)
      (Nat.le_mul_of_pos_right k hb)

-- Same 267 consultations among 4810, same hypothetical population size.
example : 267 ≤ 500 ∧ 4810 - 267 ≤ 9500 ∧
          267 ≤ 3000 ∧ 4810 - 267 ≤ 7000 := by decide
end ClinicSelection
