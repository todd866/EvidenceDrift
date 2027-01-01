-- Rounding to 33 percent among 102 allele copies.
theorem copies (k : Nat) (lo : 65*102 ≤ 200*k) (hi : 200*k < 67*102) :
    k = 34 := by omega

-- d divers, x copies in divers. If at most 10% elsewhere,
-- the gap x/(2d) - (34-x)/(2(51-d)) exceeds 45 percentage points.
theorem largeGap (d x : Nat) (lo : 20 ≤ d) (hi : d ≤ 27)
    (other : 10*(34-x) ≤ 2*(51-d)) (cap : x ≤ 34) :
    100 * (51*x - 34*d) > 90*d*(51-d) := by
  have cases : d=20 ∨ d=21 ∨ d=22 ∨ d=23 ∨ d=24 ∨ d=25 ∨ d=26 ∨ d=27 := by omega
  rcases cases with h|h|h|h|h|h|h|h <;> subst d <;> omega
