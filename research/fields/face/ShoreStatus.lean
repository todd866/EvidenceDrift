namespace ShoreStatus
-- Scores in units of 0.0001, clearing the denominators of work intensity
-- and the fraction attributed to the change in exposure.
theorem split (unit work part total : Int) :
    60 * unit * total - 108 * work * part - 108 * work * (total - part)
      = (60 * unit - 108 * work) * total := by
  simp only [Int.sub_mul, Int.mul_sub]
  omega

-- Counts scaled by a common denominator for the exchange fraction.
theorem exchange (a b c m n : Int) :
    (n*a + m*(b-a)) + (n*b + m*(a+c-2*b)) + (n*c + m*(b-c))
      = n*(a+b+c) := by
  simp only [Int.mul_sub, Int.mul_add, Int.mul_left_comm m 2]
  omega
end ShoreStatus
