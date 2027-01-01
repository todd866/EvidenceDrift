import Std

namespace VoteBudget

-- All rates and the threshold use a common positive integer scale.
structure Bin where
  capacity : Nat
  chosen : Nat
  rate : Nat
  feasible : chosen ≤ capacity

theorem threshold (xs : List Bin) (t : Nat) :
    (xs.map (fun c => c.chosen * c.rate)).sum ≤
    (xs.map Bin.chosen).sum * t +
    (xs.map (fun c => c.capacity * (c.rate - t))).sum := by
  induction xs with
  | nil => simp
  | cons c xs ih =>
    have hc : c.chosen * c.rate ≤ c.chosen * t + c.capacity * (c.rate - t) := by
      calc
        _ ≤ c.chosen * (t + (c.rate - t)) := Nat.mul_le_mul_left _ (by omega)
        _ = c.chosen * t + c.chosen * (c.rate - t) := Nat.mul_add _ _ _
        _ ≤ _ := Nat.add_le_add_left (Nat.mul_le_mul_right _ c.feasible) _
    simp only [List.map_cons, List.sum_cons, Nat.add_mul]
    omega

end VoteBudget
