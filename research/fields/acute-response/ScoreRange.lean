namespace ScoreRange

-- For a nonnegative bounded raw score x, x² ≤ maximum * x.
theorem secondMoment (u : Nat) (xs : List Nat) (bounded : ∀ x ∈ xs, x ≤ u) :
    (xs.map fun x => x*x).sum ≤ u * xs.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    exact Nat.add_le_add (Nat.mul_le_mul_right x (bounded x (by simp)))
      (ih (fun y hy => bounded y (by simp [hy])))

-- With mean m=S/n, the centred sum of squares is Q-S²/n.
-- This version avoids division by multiplying through by n.
theorem varianceBound (u : Nat) (xs : List Nat) (bounded : ∀ x ∈ xs, x ≤ u) :
    xs.length * (xs.map fun x => x*x).sum - xs.sum * xs.sum ≤
      xs.length * (u * xs.sum) - xs.sum * xs.sum :=
  Nat.sub_le_sub_right (Nat.mul_le_mul_left _ (secondMoment u xs bounded)) _
end ScoreRange
