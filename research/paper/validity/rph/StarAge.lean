namespace StarAge

-- Integers in tenths of a percent. All counts are on the published ITT scale.
def rounded (x n r : Nat) := (2*r-1)*n ≤ 2000*x ∧ 2000*x < (2*r+1)*n

theorem control {n m y z : Nat} (hn : n+m=331) (hy : y+z=144)
    (a : 54 ≤ y) (b : 89 ≤ z)
    (o : rounded y n 357) (u : rounded z m 503) :
    n=154 ∧ m=177 ∧ y=55 ∧ z=89 := by
  unfold rounded at *
  omega

theorem tested {n m y z : Nat} (hn : n+m=330) (hy : y+z=138)
    (a : 62 ≤ y) (b : 75 ≤ z)
    (o : rounded y n 411) (u : rounded z m 425) :
    n=151 ∧ m=179 ∧ y=62 ∧ z=76 := by
  unfold rounded at *
  have h : z = 75 ∨ z = 76 := by omega
  rcases h with h|h <;> subst z <;> omega

-- Minimum overlap is 17429 on the 151 * 154 scale.
-- A single additional control success reverses the sign of the lower limit.
theorem fragile : 62*154 - 9*151 = 54*151 + 35 ∧
    62*154 - 9*151 + 116 = 55*151 := by decide
end StarAge
