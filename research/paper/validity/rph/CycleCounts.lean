namespace CycleCounts

-- The first cycle supplies distinct cases. Later events need not do so.
theorem anyGrade (a b : Nat) (loA : 12 ≤ a) (hiA : a ≤ 24)
    (loB : 39 ≤ b) (hiB : b ≤ 56) :
    a * 266 < b * 253 := by omega

-- Severe counts 4 + 2 and 3 + 2. r and s count repeat events.
def lower (r s : Nat) : Prop := (6-r)*266 < (5-s)*253

theorem opposite : lower 2 0 ∧ (5-2)*253 < (6-0)*266 := by
  unfold lower
  decide

theorem repeats_required (r s : Nat) (h : lower r s) : 0 < r := by
  unfold lower at h
  omega

-- For 0..3 severe episodes per person, k²−k is bounded
-- between 2 and 3 times the number beyond the first.
theorem repeats (k : Nat) (hk : k ≤ 3) :
    k + 2*(k-1) ≤ k*k ∧ k*k ≤ k + 3*(k-1) := by
  have : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 := by omega
  rcases this with h | h | h | h <;> subst k <;> decide

end CycleCounts
