import Std

-- Every score in [0,88] is within 44 of the midpoint. The sum of
-- squared deviations about the mean is no larger than about that midpoint.
-- For n >= 2, even the conservative n/(n-1) bound rules out 69.5.
theorem qpr (n fourSSE : Nat) (hn : 2 ≤ n)
    (midpoint : fourSSE ≤ n * (4*44*44)) :
    fourSSE < (n-1) * (139*139) := by omega

-- Holding the GSE means and SDs fixed, a 95% normal CI crosses zero
-- at the two smaller n pairs. Integer units: mean and SD in hundredths.
def excludesZero (n m : Nat) : Prop :=
  220^2*100^2*n*m > 196^2*(672^2*m + 713^2*n)
instance (n m : Nat) : Decidable (excludesZero n m) := by
  unfold excludesZero
  infer_instance
example : excludesZero 114 102 := by decide
example : ¬excludesZero 74 54 := by decide
example : ¬excludesZero 84 50 := by decide
