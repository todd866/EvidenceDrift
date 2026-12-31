import Std
namespace Routes

-- Each triple carries two lineage masses and a common coastal weight,
-- all in nonnegative integer units. No rounding of empirical inputs here.
abbrev Branch := Nat × Nat × Nat

def coastA (xs : List Branch) := (xs.map (fun x => x.1 * x.2.2)).sum
def coastB (xs : List Branch) := (xs.map (fun x => x.2.1 * x.2.2)).sum
def excess (xs : List Branch) := (xs.map (fun x => x.1 - x.2.1)).sum

theorem gap_bound (xs : List Branch) (scale : Nat)
    (h : ∀ x ∈ xs, x.2.2 ≤ scale) :
    coastA xs ≤ coastB xs + excess xs * scale := by
  induction xs with
  | nil => simp [coastA, coastB, excess]
  | cons x xs ih =>
    have tail := ih (fun y hy => h y (by simp [hy]))
    have step := Nat.mul_le_mul_right x.2.2
        (show x.1 ≤ x.2.1 + (x.1 - x.2.1) by omega)
    rw [Nat.add_mul] at step
    have cap := Nat.mul_le_mul_left (x.1 - x.2.1) (h x (by simp))
    simp only [coastA, coastB, excess, List.map_cons, List.sum_cons,
      Nat.add_mul] at tail ⊢
    omega

theorem separation (a b budget total target : Nat)
    (gap : a ≤ b + budget) (left : target ≤ a) (right : b + target ≤ total) :
    2 * target ≤ total + budget := by omega
end Routes
