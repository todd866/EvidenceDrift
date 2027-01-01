import Std
-- Years before present. The same collection cannot precede C20's
-- formation, and C19 is at least 41,400 years old in the printed range.
theorem tor_fawaz_lag (c19 c20 collection : Nat)
    (old : c19 ≥ 41400) (young : c20 ≤ 41100) (order : collection ≤ c20) :
    300 ≤ c19 - collection := by omega

-- Taking the older published assay range for C20 allows a common age.
theorem tor_fawaz_overlap :
    ∃ t : Nat, (41300 ≤ t ∧ t ≤ 42200) ∧ (41400 ≤ t ∧ t ≤ 42300) ∧
      (41800 ≤ t ∧ t ≤ 42600) := by
  exact ⟨42000, by decide⟩
