import Std
namespace ArchaicLink
-- Under an equal ancestral mix the expected A distance is at least
-- half the B distance given nonnegative within-A and within-B ≤ cross.
theorem equalMix (withinA withinB cross : Nat) (h : withinB ≤ cross) :
    withinB + cross ≤ 2*(withinA + cross) := by omega

-- Distances in hundredths of a difference per 10 kb. Under equal mixing,
-- xLow ≥ .50 and xHigh ≤ 1 imply low/high ≤ 1.5. Even the more
-- conservative of the two rounded contrasts would require a correction.
theorem extra (low high adjust : Nat)
    (l : 1989 ≤ low) (h : high ≤ 1124)
    (bound : 2*low ≤ 3*high + 2*adjust) : 303 ≤ adjust := by omega
end ArchaicLink
