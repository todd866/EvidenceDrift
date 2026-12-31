namespace EarlyCourse

theorem tads_rank :
    25 * 18 < 14 * 40 ∧ 25 * 111 > 14 * 107 := by decide

-- g and c count additional relapse-free classifications among six unassessed.
-- Cross multiply risk differences by 166 * 168.
theorem tordia_range (g c : Nat) (hg : g ≤ 5) (hc : c ≤ 1) :
    66 * 168 - 58 * 166 ≤ (66+g) * 168 - (57+c) * 166 ∧
    (66+g) * 168 - (57+c) * 166 ≤ 71 * 168 - 57 * 166 ∧
    (57+c) * 166 < (66+g) * 168 := by
  omega

end EarlyCourse
