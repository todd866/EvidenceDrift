namespace ReportCard

-- All inputs use half-thousandths. c is covariance in squared units.
-- The lower bound follows from the necessary upper covariance limit.
theorem variance_floor (s t c : Int) (h : c ≤ s*t) :
    (t-s)*(t-s) ≤ s*s + t*t - 2*c := by
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_comm t s]
  omega

-- Table 4.1 column 2. Even rounding the coefficients and standard errors
-- in the most favourable directions cannot yield |z| >= 1/2.
theorem no_separation (x y s t c : Int)
    (hx : -405 ≤ x ∧ x ≤ -403) (hy : -401 ≤ y ∧ y ≤ -399)
    (hs : 185 ≤ s ∧ s ≤ 187) (ht : 201 ≤ t ∧ t ≤ 203)
    (h : c ≤ s*t) :
    4*((y-x)*(y-x)) < s*s + t*t - 2*c := by
  have small : (y-x)*(y-x) ≤ 6*6 :=
    Int.mul_le_mul (by omega) (by omega) (by omega) (by omega)
  have big : 14*14 ≤ (t-s)*(t-s) :=
    Int.mul_le_mul (by omega) (by omega) (by omega) (by omega)
  have floor := variance_floor s t c h
  omega

end ReportCard
