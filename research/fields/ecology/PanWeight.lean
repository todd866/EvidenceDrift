-- Clear the denominators of the contact surplus and weighted contrast.
theorem contactSurplus (f m a b : Int) :
    a*(f+m)-f*(a+b) = a*m-b*f := by grind

theorem balancedWeight (f m : Int) :
    4*f*m ≤ (f+m)^2 := by
  have h : 0 ≤ (f-m)*(f-m) := by
    by_cases h : 0 ≤ f-m
    · exact Int.mul_nonneg h h
    · have h2 := Int.mul_nonneg (show 0 ≤ m-f by omega) (show 0 ≤ m-f by omega)
      grind
  grind
