import Std
-- With equal sampling at the two ends and frequencies (m ± d)/(2m),
-- the within-end variance numerator plus the between-end numerator
-- equals the pooled numerator. Integer scale uses (2m)^2.
theorem variance_parts (m d : Nat) (h : d ≤ m) :
    (m-d)*(m+d) + d*d = m*m := by
  rw [Nat.sub_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm d m]
  have hd : d*d ≤ m*m := Nat.mul_le_mul h h
  omega

example : (50-5)*(50+5)*100 = 99*(50*50) := by decide
