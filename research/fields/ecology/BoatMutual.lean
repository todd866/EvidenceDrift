-- Within and reciprocal cross-group ties enter both margins equally.
theorem outwardFloor (withinGroup reciprocal outward inward : Nat)
    (given : withinGroup + reciprocal + outward = 549)
    (received : withinGroup + reciprocal + inward = 343) :
    206 ≤ outward := by omega

-- Add missing reverse reports only to the group's outgoing singles.
theorem robustMean (outward other replies : Nat)
    (floorBound : 206 ≤ outward) (total : outward + other = 1023)
    (budget : replies ≤ 136) :
    25 * other < 292 * (outward - replies) := by omega

theorem boundaryReversal : 292 * (206 - 137 : Nat) ≤ 25 * 817 := by decide
