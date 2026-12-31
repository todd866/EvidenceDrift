import Std
namespace Social

-- Within a fixed universe of k relationship categories, assume each
-- reported conflict requires contact in that recall window.
structure State (k : Nat) where
  conflict : Nat
  contact : Nat
  symptom : Nat
  householdHelpers : Nat
  active : conflict ≤ contact
  capacity : contact ≤ k

def observe {k} (s : State k) := (s.conflict, s.symptom, s.householdHelpers)

-- Every integer inside these bounds is realizable, with no restrictions
-- on symptom scores or household helpers beyond their type.
theorem sharp (k c s h a : Nat) :
    (∃ x : State k, observe x = (c,s,h) ∧ x.contact = a) ↔ c ≤ a ∧ a ≤ k := by
  constructor
  · rintro ⟨x, hx, ha⟩
    simp [observe] at hx
    rw [← ha, ← hx.1]
    exact ⟨x.active, x.capacity⟩
  · rintro ⟨lo, hi⟩
    exact ⟨⟨c,a,s,h,lo,hi⟩, rfl, rfl⟩

-- Same starting state, same observations at both visits. Even one spare
-- category allows opposite directions of contact change after conflict falls.
theorem opposite (k c d s t h j : Nat) (less : d < c) (room : c < k) :
    ∃ start up down : State k, observe start = (c,s,h) ∧
      observe up = (d,t,j) ∧ observe down = observe up ∧
      down.contact < start.contact ∧ start.contact < up.contact := by
  exact ⟨⟨c,c,s,h,by omega,by omega⟩, ⟨d,c+1,t,j,by omega,by omega⟩,
    ⟨d,d,t,j,by omega,by omega⟩, rfl, rfl, rfl, less, Nat.lt_succ_self c⟩

-- At saturation expansion is impossible. Maintaining contact is still possible.
theorem saturated {k} (x y : State k) (h : x.conflict = k) :
    y.contact ≤ x.contact := by
  have hx := x.active
  have hy := y.capacity
  omega
end Social
