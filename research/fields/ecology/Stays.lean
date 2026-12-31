import Std
namespace Stays
-- a,b scale the two reference assemblages. Their large pieces sum
-- to 1154*d. The implied retouched count is below 25*d.
theorem ceiling (a b d : Nat) (hd : 0 < d)
    (size : 312*a + 1584*b = 1154*d) :
    5*a + 34*b < 25*d := by omega

-- At least six labels must change in the target alone to enter
-- the interval. This is not a bound for changes to the references.
theorem labels (r : Nat) (h : 1584*r ≤ 34*1154) :
    r + 6 ≤ 30 := by omega
end Stays
