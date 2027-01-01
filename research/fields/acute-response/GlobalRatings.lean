import Std
namespace GlobalRatings

-- s is the absolute sum of doubled values, q the sum of their squares.
-- A mean rounding to 61 implies s >= 11*121.
-- For n = 11, an ordinary sample SD of at least 85.5 implies
-- 11*q - s^2 >= 11*10*171^2. A symmetric bound b gives q <= 11*(2*b)^2.
theorem minimum_limit (s q b : Nat)
    (mean : 11*121 ≤ s)
    (spread : s*s + 11*10*171^2 ≤ 11*q)
    (support : q ≤ 11*((2*b)*(2*b))) : 102 ≤ b := by
  have hs := Nat.mul_le_mul mean mean
  by_cases h : 102 ≤ b
  · exact h
  · have hb : 2*b ≤ 202 := by omega
    have hbb := Nat.mul_le_mul hb hb
    omega
end GlobalRatings
