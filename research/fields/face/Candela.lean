import Std
namespace CandelaBrow

-- Correlations in thousandths. x is the magnitude of the negative
-- brow-sex correlation. r and y are signed. Sex-adjusted numerator
-- has sign of 1000*r + x*y.
theorem cheek (r x y : Int) (a : -105 ≤ r) (b : 615 ≤ x) (c : 235 ≤ y) :
    0 < 1000*r+x*y := by
  have h := Int.mul_nonneg (show 0 ≤ x-615 by omega) (show 0 ≤ y-235 by omega)
  simp only [Int.sub_mul, Int.mul_sub] at h
  omega

theorem printed : 1000*(-10 : Int) + 620*80 > 0 ∧
    1000*(-100 : Int) + 620*240 > 0 ∧ 269*15 > (500 : Nat) := by decide
end CandelaBrow
