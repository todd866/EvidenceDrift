namespace HalleFixed

-- Sums of squared positive extensions, in common nonnegative units.
-- In each comparison the same set of bricks is used before and after.
theorem reversal (before after addedBefore addedAfter : Nat)
    (rise : before < after) :
    after + addedAfter < before + addedBefore ↔
    (after - before) + addedAfter < addedBefore := by omega

-- A larger count of favourable signs forces at least that many switches.
theorem minimum_switches (both firstOnly secondOnly : Nat)
    (a : both + firstOnly = 54) (b : both + secondOnly = 179) :
    125 ≤ firstOnly + secondOnly := by omega

end HalleFixed
