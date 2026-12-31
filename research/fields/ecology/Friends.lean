import Std
namespace Friends

-- A common baseline and additive effects of each nominator and helper
-- cancel in the aligned minus crossed contrast. All entries use one scale.
theorem cancel (base i j x y ix jy iy jx : Int) :
    (base+i+x+ix) + (base+j+y+jy) - ((base+i+y+iy) + (base+j+x+jx))
      = ix + jy - (iy + jx) := by omega

-- Same denominator within each matched comparison. The raw rate
-- contrast and the matched contrast have opposite signs in the last case.
theorem comparisons :
    13 * 2388 > 3 * 50 * 182 ∧ 959 > 481 ∧
    4 * 1289 > 26 * 71 ∧ 48 < 76 := by decide
end Friends
