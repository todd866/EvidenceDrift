-- If all matched estimates move down by at most half a household
-- and unmatched ones up by at most half, coverage remains over 85%.
-- Unit is tenths of a household.
theorem weightedReach (seen missed : Nat)
    (s : 10970 ≤ seen + 19*5) (m : missed ≤ 1628 + 42*5) :
    85*(seen+missed) < 100*seen := by omega

-- At least half the estimated households outside the three
-- northern regions match exactly when the Bethel weight is at
-- least the other unmatched mass minus the other matched mass.
theorem marginalDestination (weight : Nat) :
    2*(480+weight) ≥ 480+weight+1628 ↔ 1148 ≤ weight := by omega
