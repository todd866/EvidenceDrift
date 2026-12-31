namespace Members

-- Restriction is valid only if the event tally follows the same filter.
def events {α : Type} (p : α → Bool) (xs : List α) : Nat :=
  (xs.filter p).length

theorem partition {α : Type} (outcome keep : α → Bool) (xs : List α) :
    events outcome xs = events outcome (xs.filter keep) +
      events outcome (xs.filter (fun x => !(keep x))) := by
  unfold events
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    cases h : keep x <;> cases e : outcome x <;>
      simp [List.filter, h, e] at ih ⊢ <;> omega

theorem reuse_iff {α : Type} (outcome keep : α → Bool) (xs : List α) :
    events outcome xs = events outcome (xs.filter keep) ↔
      events outcome (xs.filter (fun x => !(keep x))) = 0 := by
  have h := partition outcome keep xs
  omega

-- 4/91 is 4.3956... percent. Nearest hundredth cannot give 4.39.
theorem nearest_impossible (x : Nat) :
    ¬ (877 * 91 ≤ 20000*x ∧ 20000*x < 879 * 91) := by omega

-- Truncation instead. Check existence and uniqueness separately.
def truncates (x y : Nat) : Prop :=
  439 * 91 ≤ 10000*x ∧ 10000*x < 440 * 91 ∧
  1000 * 70 ≤ 10000*y ∧ 10000*y < 1001 * 70

theorem respondents (x y : Nat) :
    truncates x y ↔ x = 4 ∧ y = 7 := by
  unfold truncates
  omega

end Members
