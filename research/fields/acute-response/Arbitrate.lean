import Std

namespace Arbitration

structure Cell where
  yes : Nat
  no : Nat

def errors (c : Cell) (vote : Bool) := if vote then c.no else c.yes
def lower (c : Cell) := min c.yes c.no

theorem bound {α : Type} (xs : List α) (count : α → Cell) (pick : α → Bool) :
    (xs.map (fun k => lower (count k))).sum ≤ (xs.map (fun c => errors (count c) (pick c))).sum := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons c cs ih =>
    simp only [List.map_cons, List.sum_cons]
    apply Nat.add_le_add _ ih
    cases pick c
    · exact Nat.min_le_left _ _
    · exact Nat.min_le_right _ _

theorem attained (c : Cell) : errors c (decide (c.no ≤ c.yes)) = lower c := by
  by_cases h : c.no ≤ c.yes
  · simp [errors, lower, h, Nat.min_eq_right h]
  · simp [errors, lower, h, Nat.min_eq_left (Nat.le_of_not_ge h)]

theorem clash {α : Type} (f : α → Bool) (a b : α) (u v : Bool)
    (same : a = b) (different : u ≠ v) : f a ≠ u ∨ f b ≠ v := by
  subst b
  by_cases h : f a = u
  · exact Or.inr (fun e => different (h.symm.trans e))
  · exact Or.inl h

end Arbitration
