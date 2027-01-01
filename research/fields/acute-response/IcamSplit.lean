import Std

namespace IcamSplit

-- Matrix interpretation over rationals:
-- Q = x' V x, U = c' V x, D = c' V c, for V positive semidefinite.
-- The premise is nonnegativity of (a x - b c)' V (a x - b c).
theorem contrast_bound (Q U D : Rat) (pos : 0 < D)
    (psd : ∀ a b : Rat, 0 ≤ a*a*Q - 2*a*b*U + b*b*D) :
    U*U ≤ D*Q := by
  have h := psd D U
  have factor : D*D*Q - 2*D*U*U + U*U*D = D*(D*Q - U*U) := by grind
  rw [factor] at h
  by_cases bad : D*Q < U*U
  · have hlt := Rat.mul_lt_mul_of_pos_left bad pos
    grind
  · grind

end IcamSplit
