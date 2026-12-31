import Std

-- Table 1 vs Table 3. Under a common cohort, every partition must
-- yield the same number of men.
example : 92 + 45 ≠ 57 + 98 ∧ 57 + 98 = 155 := by decide

-- Tenths, allowing half a tenth of rounding in the total and both groups.
-- A pooled mean of 3.7 is impossible even with arbitrary nonempty groups.
theorem manic_mean (n m total : Nat) (nonempty : n+m > 0)
    (pooled : 365 * (n+m) ≤ total)
    (partition : total ≤ 215*n + 335*m) : False := by omega

-- The coercive-measure group cannot have the larger reported ladder mean.
theorem ladder_order (yes no : Nat) (y : yes ≤ 695) (n : 765 ≤ no) :
    yes < no := by omega

-- Nonnegative odds with a positive denominator cannot produce -0.2.
theorem ratio_sign (num den : Int) (n : 0 ≤ num) (d : 0 < den) :
    10*num ≠ -2*den := by omega
