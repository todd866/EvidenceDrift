namespace Ascertainment

-- x of n missed. Append d previously absent missed patients.
theorem better_search (x n d : Nat) (h : x < n) (k : 0 < d) :
    x * (n+d) < (x+d) * n := by
  rw [Nat.mul_add, Nat.add_mul]
  exact Nat.add_lt_add_left (by rw [Nat.mul_comm d]; exact Nat.mul_lt_mul_of_pos_right h k) _

-- Direction of the apparent change depends on the reporting panel.
theorem reversal :
    233*1102 < 264*1025 ∧ 208*904 > 185*946 ∧
    185*906 > 177*904 ∧ 223*936 > 194*988 := by decide

-- Old and new annual panels versus their intersection.
theorem panels :
    226+38 = 264 ∧ 1013+89 = 1102 ∧ 224+5 = 229 ∧ 1032+10 = 1042 ∧
    224*1013 < 226*1032 ∧ 216*971 > 207*1002 := by decide

-- Additional missing cases in 2024 only. Allow reclassification as well.
theorem tipping (absent reclassified : Nat) :
    (224+absent+reclassified)*1013 ≥ 226*(1032+absent) ↔
      787*absent + 1013*reclassified ≥ 6320 := by omega

theorem first_absent (d : Nat) :
    (224+d)*1013 ≥ 226*(1032+d) ↔ d ≥ 9 := by omega

-- Unrestricted mix outside the reported hospitals, within registered cases.
theorem full_range (k : Nat) (h : k ≤ 288) :
    229 ≤ 229+k ∧ 229+k ≤ 517 := by omega
end Ascertainment
