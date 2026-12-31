import Std
namespace Pneuma

-- Width of error intervals can force a weak ranking even when endpoints touch.
theorem touch (a b x y r : Nat) (gap : a + 2*r ≤ b)
    (left : x ≤ a+r) (right : b ≤ y+r) : x ≤ y := by omega

-- Under a strict ranking the minimum agreement count at the narrower
-- setting implies a positive margin, conditional on the computed minimum.
theorem margin (same opposite : Nat) (allPairs : same + opposite = 28)
    (bound : 18 ≤ same) : opposite + 8 ≤ same := by omega

-- The Irhoud / Cro Magnon volume ordering survives symmetric 10% bounds.
theorem volume (i c : Nat) (upper : 10*i ≤ 11*8730)
    (lower : 9*12300 ≤ 10*c) : i < c := by omega
end Pneuma
