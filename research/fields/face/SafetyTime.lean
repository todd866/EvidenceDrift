import Std

-- Bayes reversal on a finite table. For a joint cell count c and
-- positive row and column totals r, s, factorisations (r/n)(c/r)
-- and (s/n)(c/s) agree after clearing denominators.
theorem same_cell (c r s : Nat) :
    r * c * s = s * c * r := by
  rw [Nat.mul_comm r c, Nat.mul_comm s c, Nat.mul_assoc, Nat.mul_assoc, Nat.mul_comm r s]

-- With a common variance the difference of squared deviations changes
-- by twice the mean gap per unit increase in the measured outcome.
theorem likelihood_increment (y a b : Int) :
    ((y+1-a)*(y+1-a) - (y+1-b)*(y+1-b)) -
    ((y-a)*(y-a) - (y-b)*(y-b)) = 2*(b-a) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
  omega
