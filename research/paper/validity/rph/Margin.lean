namespace Margin

-- Every nonempty finite list has a least member.
theorem least (xs : List Int) (h : xs ≠ []) :
    ∃ m ∈ xs, ∀ x ∈ xs, m ≤ x := by
  induction xs with
  | nil => contradiction
  | cons a xs ih =>
    by_cases e : xs = []
    · subst xs
      exact ⟨a, by simp, by simp⟩
    obtain ⟨m,hm,low⟩ := ih e
    by_cases am : a ≤ m
    · refine ⟨a, by simp, ?_⟩
      intro x hx
      rcases List.mem_cons.mp hx with rfl | hx
      · exact Int.le_refl _
      · exact Int.le_trans am (low x hx)
    · refine ⟨m, by simp [hm], ?_⟩
      intro x hx
      rcases List.mem_cons.mp hx with rfl | hx
      · omega
      · exact low x hx

-- Sliding the left edge to a retained estimate preserves every covered
-- occurrence, including repeats. Empty windows cannot improve coverage.
theorem anchor (xs : List Int) (left width : Int)
    (h : ∃ x ∈ xs, left ≤ x ∧ x ≤ left + width) :
    ∃ m ∈ xs, ∀ x ∈ xs, left ≤ x → x ≤ left + width →
      m ≤ x ∧ x ≤ m + width := by
  let ys := xs.filter (fun x => decide (left ≤ x ∧ x ≤ left + width))
  have mem (x : Int) : x ∈ ys ↔ x ∈ xs ∧ left ≤ x ∧ x ≤ left + width := by
    simp [ys]
  obtain ⟨z,hz,hc⟩ := h
  have hz' := (mem z).mpr ⟨hz,hc⟩
  obtain ⟨m,hm,low⟩ := least ys (by intro e; rw [e] at hz'; contradiction)
  obtain ⟨mx,ml,_⟩ := (mem m).mp hm
  exact ⟨m,mx,fun x hx l r => ⟨low x ((mem x).mpr ⟨hx,l,r⟩),by omega⟩⟩

end Margin
