namespace IslandDates

-- Two signals of weights x,y at the first distance, each multiplied by
-- its own decay factor for each further step. Common scale factors cancel.
theorem curvature (x y a b : Int) :
    (x+y)*(x*a*a+y*b*b) - (x*a+y*b)*(x*a+y*b) =
    x*y*(a-b)*(a-b) := by
  grind

theorem positive (x y a b : Int) (hx : 0 < x) (hy : 0 < y) (hab : b < a) :
    (x*a+y*b)*(x*a+y*b) < (x+y)*(x*a*a+y*b*b) := by
  have h : 0 < a-b := by omega
  have p := Int.mul_pos (Int.mul_pos (Int.mul_pos hx hy) h) h
  have e := curvature x y a b
  omega

end IslandDates
