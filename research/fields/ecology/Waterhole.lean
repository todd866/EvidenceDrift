import Std
namespace Waterhole

-- With three and four bouts, the smallest ordinary doubled exact
-- permutation tail is 2/35. Even that exceeds 1/20.
theorem resolution : 2*20 > 35 := by decide

-- A 24-slot cycle with four visits. Adjacent recovery periods overlap,
-- evenly spaced ones are disjoint through delay 5.
theorem schedule (delay : Nat) (h : delay ≤ 5) :
    (24 - (4 + delay)) - (24 - 4*(1+delay)) = 3*delay := by omega

-- At least 12 of 14 show both directional responses.
theorem overlap (both runOnly shortOnly neither : Nat)
    (n : both + runOnly + shortOnly + neither = 14)
    (a : both + runOnly = 13) (b : both + shortOnly = 13) :
    12 ≤ both := by omega
end Waterhole
