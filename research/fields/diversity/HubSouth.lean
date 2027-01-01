namespace HubSouth

-- For two centred standardised distance vectors the sign of the
-- correlation gap is the sign of a dot product (nonconstant outcome).
-- Hold the first n-1 terms fixed. For scaled integer inputs, moving
-- the final outcome above a tie favours the first site if its final
-- standardised distance is greater.
theorem crossing (fixed coefficient tie y : Int)
    (equal : fixed + coefficient * tie = 0)
    (positive : 0 < coefficient) (above : tie < y) :
    0 < fixed + coefficient * y := by
  have h := Int.mul_lt_mul_of_pos_left above positive
  omega

end HubSouth
