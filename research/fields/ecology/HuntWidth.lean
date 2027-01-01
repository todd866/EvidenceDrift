namespace HuntWidth

-- p and m are reference values, u and v are signed deviations.
-- All quantities use integer ticks, products use squared ticks.
theorem interaction (p m u v : Int) :
    (p+u)*(m+v) = p*m + u*m + p*v + u*v := by
  simp only [Int.add_mul, Int.mul_add]
  omega

-- Equal total expected returns can arise from different components.
theorem equalReturn : (2:Int)*6 = 3*4 ∧ (2:Int) ≠ 3 ∧ (6:Int) ≠ 4 := by
  decide

end HuntWidth
