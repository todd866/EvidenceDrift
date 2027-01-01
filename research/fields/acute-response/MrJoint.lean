import Std

namespace MrJoint

-- A nonnegative gain cannot exceed the distance to the scale ceiling.
theorem headroom (base gain : Nat) (h : base + gain ≤ 6000) :
    gain * gain ≤ (6000 - base) * (6000 - base) := by
  have le : gain ≤ 6000 - base := by omega
  exact Nat.mul_le_mul le le

-- One gain per respondent. The second group excludes everyone in the first.
theorem disjointCosts (xs ys : List (Nat × Nat))
    (h : ∀ p ∈ xs ++ ys, p.1 + p.2 ≤ 6000) :
    (xs.map (fun p => p.2 * p.2)).sum + (ys.map (fun p => p.2 * p.2)).sum ≤
    ((xs ++ ys).map (fun p => (6000 - p.1) * (6000 - p.1))).sum := by
  have aux (zs : List (Nat × Nat)) (hz : ∀ p ∈ zs, p.1 + p.2 ≤ 6000) :
      (zs.map (fun p => p.2 * p.2)).sum ≤
      (zs.map (fun p => (6000 - p.1) * (6000 - p.1))).sum := by
    induction zs with
    | nil => simp
    | cons p tail ih =>
      have ha := hz p (by simp)
      have ht := ih (fun q hq => hz q (List.mem_cons_of_mem p hq))
      simp only [List.map_cons, List.sum_cons]
      exact Nat.add_le_add (headroom _ _ ha) ht
  simpa using aux (xs ++ ys) h

theorem sparing :
    760750000 + 157500000 > 221 * ((6000 - 4437)^2 + 1149^2) := by decide
theorem standard :
    651000000 + 126000000 > 230 * ((6000 - 4587)^2 + 1143^2) := by decide

end MrJoint
