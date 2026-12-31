import Std
namespace Quadrants
-- For 5000 draws, nearest whole percent permits 25 draws either side.
-- NE and NW are the two quadrants with a positive cost difference.
theorem gap (neH nwH neQ nwQ : Nat)
    (a : neH ≤ 3*50+25) (b : nwH ≤ 5*50+25)
    (c : 52*50 ≤ neQ+25) (d : 36*50 ≤ nwQ+25) :
    neH + nwH + 3900 ≤ neQ + nwQ := by omega

-- Across any coupling, the difference in marginal counts lower-bounds
-- how many draws disagree. No shared random seed is assumed.
theorem discordant (both hOnly qOnly : Nat)
    (h : both+hOnly+3900 ≤ both+qOnly) : 3900 ≤ hOnly+qOnly := by omega

-- At 40k per QALY and 0.005 to 0.015 QALYs, value is 200 to 600 euros.
-- Costs and value in tenths of euros. Inequalities avoid signed subtraction.
theorem decision (v : Int) (lo : 2000 ≤ v) (hi : v ≤ 6000) :
    v < 12814 ∧ -12814 < v ∧ -19126 < v := by omega
end Quadrants
