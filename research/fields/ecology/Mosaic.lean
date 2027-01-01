import Std

private theorem same_sum {a b : List Int} (h : a.Perm b) : a.sum = b.sum := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp only [List.sum_cons, ih]
  | swap => simp only [List.sum_cons]; omega
  | trans _ _ ih ij => exact ih.trans ij

/-- One additional taxon accounts for the entire additive score gap. -/
theorem shared_after_extension {α : Type} (near far : List α) (extra : α)
    (w : α → Int) (h : far.Perm (extra :: near)) :
    (far.map w).sum - (near.map w).sum = w extra := by
  rw [same_sum (h.map w), List.map_cons, List.sum_cons]
  omega
