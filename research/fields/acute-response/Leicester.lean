import Std
namespace Leicester
-- All 18 uncompleted courses can be accounted for in total, but not by arm.
theorem total : 53+42 = 43+34+6+10+2 := by decide
theorem incompatible (extraReal extraSham : Nat)
    (_real : 43+6+extraReal = 53) (sham : 34+10+extraSham = 42) : False := by omega

-- Two timed stopping rules may disagree even if an early stop always
-- implies eventual recovery. Late recoveries remain unconstrained.
theorem bothDirections :
    11*34 > 2*43 ∧ 11*34 < (2+7)*43 ∧ 2+7 ≤ 34 := by decide
end Leicester
