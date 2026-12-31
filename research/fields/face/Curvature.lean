import Std
namespace Curvature

-- With two equal-area sites on one row, compare a weighted advance
-- to their average without dividing integers.
theorem spread (p q w z : Int) :
    2*(p*w+q*z)-(p+q)*(w+z) = (p-q)*(w-z) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  omega

-- Finite gains rounded to thousandths. Uniform, shape-index
-- heritability and a vertical strip centred on the eye.
theorem compare : 2939 < 4617 ∧ 4617 < 6139 ∧
    1402 < 1903 ∧ 1903 < 4935 := by decide
end Curvature
