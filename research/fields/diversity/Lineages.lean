import Std
namespace Lineages

-- R1 = a*(x-1), R2 = a*(x*x-1). The coefficient identity holds
-- over integer indeterminates. Nonzero denominators are needed for division.
theorem lag_identity (a x : Int) :
    (a*(x-1))^2 = a*(a*(x^2-1) - 2*(a*(x-1))) := by grind

-- Symmetric habitat errors, with integer weights correct c and wrong w.
-- Both cross sums have the common denominator (c+w)^2.
theorem swap (cc ci ic ii c w : Int) :
    (c*w*cc + c*c*ci + w*w*ic + w*c*ii) -
    (w*c*cc + w*w*ci + c*c*ic + c*w*ii) =
    (c-w)*(c+w)*(ci-ic) := by grind

-- R1, R2 rounded outwards in millionths for a faster second interval.
-- A constant-rate inversion returns a value between .15 and .16.
theorem wrong_side (u v : Nat) (a : 518976 ≤ u) (b : u ≤ 518978)
    (c : 2785350 ≤ v) (d : v ≤ 2785352) :
    150000*(v-2*u) < u*u ∧ u*u < 160000*(v-2*u) := by
  have lower := Nat.mul_le_mul a a
  have upper := Nat.mul_le_mul b b
  omega

-- Weights are scaled by n. Subtract the elapsed branch, then the
-- remaining displacement from either baseline is a fraction of the gap.
theorem bridge (c i p q n t : Int) :
    (n*t+p*c+(n-p)*i) - n*(t+i) = p*(c-i) ∧
    n*(t+c) - (n*t+(n-q)*c+q*i) = q*(c-i) := by
  constructor <;> grind

-- If a third reference value lies halfway, twice the weight there
-- reproduces the same mixture with no weight on the coastal source.
theorem halfway (c i g p n : Int) (mid : 2*g = c+i) :
    p*c+(n-p)*i = 2*p*g+(n-2*p)*i := by grind
end Lineages
