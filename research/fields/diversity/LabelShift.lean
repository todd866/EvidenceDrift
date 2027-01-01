import Std
-- Scaled integers. Rates in both populations are mixtures of the same
-- two stratum rates, with genotype shares x and y out of n.
theorem event_difference (x y n a b : Int) :
    (x*a + (n-x)*b) - (y*a + (n-y)*b) = (x-y)*(a-b) := by
  simp only [Int.sub_mul, Int.mul_sub]
  omega

theorem equal_rates (x y n b : Int) :
    (x*b + (n-x)*b) - (y*b + (n-y)*b) = 0 := by
  rw [event_difference, Int.sub_self, Int.mul_zero]
