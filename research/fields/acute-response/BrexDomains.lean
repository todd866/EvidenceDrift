-- An observed extension change cannot fix the unobserved control change.
-- Scores in tenths on a 0 to 10 impairment scale, lower is better.
theorem extensionAmbiguity (treated : Int) (h : 0 < treated) (k : treated < 100) :
    ∃ a b : Int, 0 ≤ a ∧ a ≤ 100 ∧ 0 ≤ b ∧ b ≤ 100 ∧
      treated - a < 0 ∧ 0 < treated - b := by
  exact ⟨treated+1, treated-1, by omega⟩

theorem pyxisFamily :
    (-43 : Int) - (-70) = 27 ∧ (27 : Int) > -14 ∧ (-62 : Int) < 0 := by
  decide
