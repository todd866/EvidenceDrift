import Std

-- A model already containing W can exchange the sum W+C for C.
theorem substitute (w c a b : Int) :
    a*w + b*(w+c) = (a+b)*w + b*c := by
  rw [Int.mul_add, Int.add_mul, Int.add_assoc]


-- 1/1000 correlation units, 1/100000 variance units.
theorem calibration :
    (1000 + 2*715 : Nat) = 3*810 ∧
    (4802 : Nat)*1000 = 2*(1000+715)*1400 := by decide

-- After height adjustment, let score S = W+C, Var(W) = v,
-- Cov(W,C) = k. For two outcomes whose (W,C) covariances are
-- (0,-d) and (-d,0), both have Cov(S,Y) = -d. After adding W,
-- v*Cov(S,Y) - Cov(S,W)*Cov(W,Y) has opposite signs.
theorem split_sign (v k d : Int) (hv : 0 < v) (hk : 0 < k) (hd : 0 < d) :
    v*(-d) - (v+k)*0 < 0 ∧ 0 < v*(-d) - (v+k)*(-d) := by
  have a := Int.mul_pos hv hd
  have b := Int.mul_pos hk hd
  simp only [Int.mul_zero, Int.add_mul, Int.mul_neg]
  omega

-- D joint observations have the same records in two worlds. For a rule
-- assigning k of them to A, total hits across both worlds equal D.
theorem equal_records (d k : Nat) (h : k ≤ d) :
    k + (d-k) = d ∧ (2*k ≤ d ∨ 2*(d-k) ≤ d) := by omega
