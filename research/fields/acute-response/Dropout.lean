import Std
-- Within the same population and observation period, each withdrawal
-- either is or is not attributed to an adverse effect.
def coherent (total side : Nat) := ∃ other : Nat, total = side + other
theorem test (total side : Nat) : coherent total side ↔ side ≤ total := by
  constructor
  · rintro ⟨k,h⟩; omega
  · intro h; exact ⟨total-side,by omega⟩
example : ¬ coherent 0 1 := by rw [test]; decide
example : coherent 1 1 ∧ coherent 0 0 := by simp [test]
