namespace PlotLinks

-- A statistic computed only from sums cannot distinguish swapped labels.
theorem swap (score : Nat → Nat → Nat) (x y u v a b : Nat) :
    score (a+x+y) (b+u+v) = score (a+y+x) (b+v+u) := by
  congr 1 <;> omega

-- The trial-specific contrast can nevertheless cross a decision threshold.
theorem threshold :
    5 * 38 * 48 > 6 * 20 * 55 ∧ 5 * 137 * 313 < 6 * 143 * 274 := by decide
end PlotLinks
