namespace PulseRoles

-- At the first distance let the two signal contributions be x and y.
-- The combined decay multiplier lies between a and b (denominator cleared).
theorem bracket (x y a b : Int) (hx : 0 < x) (hy : 0 < y) (h : a < b) :
    (x+y)*a < x*a+y*b ∧ x*a+y*b < (x+y)*b := by
  have ha := Int.mul_lt_mul_of_pos_left h hx
  have hb := Int.mul_lt_mul_of_pos_left h hy
  simp only [Int.add_mul]
  omega

end PulseRoles
