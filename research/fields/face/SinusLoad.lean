-- Printed changes in thousandths times nonnegative scenario counts.
theorem cancelPeaks (f c m : Int) :
    (-190*f - 6*c + 100*m) + 2*(-40*f + 3*c - 50*m) = -270*f := by omega

theorem cannotBothRise (f c m : Int) (hf : 0 ≤ f)
    (a : 0 < -190*f - 6*c + 100*m) :
    -40*f + 3*c - 50*m < 0 := by omega

theorem bothNonpositive (f c m : Int) (hf : 0 ≤ f) (hc : 0 ≤ c) (hm : 0 ≤ m)
    (share : 10*(f+c+m) ≤ 29*f) :
    -190*f - 6*c + 100*m ≤ 0 ∧ -40*f + 3*c - 50*m ≤ 0 := by omega

theorem sharpAtMaxilla (f m : Int) (below : 29*f < 10*(f+m)) :
    0 < -190*f + 100*m := by omega
