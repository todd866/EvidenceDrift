-- A larger count at a lower fraction requires more eligible pairs.
theorem opportunities (a b n m : Nat) (larger : b < a)
    (fraction : a*m < b*n) : m < n := by
  apply Nat.lt_of_not_ge
  intro h
  have hn : n ≤ m := by omega
  have h1 := Nat.mul_le_mul_left b hn
  have h2 := Nat.mul_le_mul_right m (Nat.le_of_lt larger)
  omega

-- Pooled simulation totals from 150 draws per community.
theorem comparisons :
    68*41587 < 11470*297 ∧
    88*27216 < 10483*267 ∧
    195*61900 < 23637*572 ∧
    88*150 > 10483 ∧ 195*150 > 23637 := by decide
