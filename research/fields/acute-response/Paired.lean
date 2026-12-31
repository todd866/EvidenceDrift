import Std

-- Counts for both visits, early only, late only and neither.
def compatible (n e l b : Nat) : Prop :=
  ∃ x y z : Nat, b + x = e ∧ b + y = l ∧ b + x + y + z = n

theorem sharp (n e l b : Nat) :
    compatible n e l b ↔ e + l ≤ n + b ∧ b ≤ e ∧ b ≤ l := by
  constructor
  · rintro ⟨x,y,z,hx,hy,hz⟩
    omega
  · intro h
    exact ⟨e-b,l-b,n+b-e-l,by omega,by omega,by omega⟩

-- Nonnegative empirical covariance is an added restriction.
theorem sharp_pos (n e l b : Nat) :
    compatible n e l b ∧ e*l ≤ n*b ↔
    e+l ≤ n+b ∧ b ≤ e ∧ b ≤ l ∧ e*l ≤ n*b := by
  rw [sharp]
  simp only [and_assoc]
