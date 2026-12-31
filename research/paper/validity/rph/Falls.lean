/- Age-standardised standing-fall minus other mortality.
   Multiplying by 2549 * 6258727800 clears all denominators. -/
namespace Falls

def contrast (x y z : Int) : Int :=
  31638446100*x + 25040786251*y + 28491599370*z - 5845879015964

theorem crude : 207 * 1426 > 223 * 1123 := by decide

-- One adjacent age comparison and the oldest death count suffice.
theorem reversal (x y z : Int) (total : x+y+z=207)
    (a : 464*x ≤ 299*y) (cap : z ≤ 139) :
    contrast x y z < 0 := by
  unfold contrast
  omega

-- To avoid reversal at least one of two observed-rate declines must
-- reach 4765/138736. The witness below attains the bound.
theorem relax (x y z : Int) (total : x+y+z=207)
    (a : 464*x - 299*y < 4765)
    (d : (174*(164-y) - 450*(139-z))*138736 < 4765*450*174) :
    contrast x y z < 0 := by
  unfold contrast
  by_cases h : y ≤ 57
  · have h1 : x ≤ 46 := by omega
    omega
  by_cases h2 : y ≤ 59
  · have step : x ≤ y - 11 := by omega
    omega
  omega

theorem sharp :
    contrast 47 57 103 > 0 ∧ (464*47 - 299*57 : Int) = 4765 ∧
    (174*(164-57) - 450*(139-103) : Int)*138736 < 4765*450*174 := by
  decide

-- Without shape restrictions the age margins alone allow both signs.
theorem opposite : contrast 127 0 80 > 0 ∧ contrast 0 164 43 < 0 := by
  decide
end Falls
