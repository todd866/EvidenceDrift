-- One common meeting place implies every pair can meet.
-- The two pairs may also use different locations.
theorem pairAccess {Camp Place : Type} (ok : Camp → Place → Prop)
    (all : ∃ p, ∀ c, ok c p) (a b : Camp) :
    ∃ p, ok a p ∧ ok b p := by
  obtain ⟨p,h⟩ := all
  exact ⟨p,h a,h b⟩

theorem separateAccess :
    (∃ p : Bool, p = true) ∧ (∃ p : Bool, p = false) ∧
    ¬ (∃ p : Bool, p = true ∧ p = false) := by decide
