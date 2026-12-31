import Std
namespace Morocco

-- Conditional on the spatial groups, weight the five nearby sites
-- together by w and the three distant groups by one each.
theorem majority (w : Nat) : 2*w > w+3 ↔ w > 3 := by omega

-- At a 20 km radius, a second qualifying group changes the threshold.
theorem second (w : Nat) : 2*(w+1) > w+3 ↔ w > 1 := by omega

theorem counts : 12+1+1+2+6 = 22 ∧ 22+3+3+2 = 30 ∧ 22*4 > 30*2 := by decide
end Morocco
