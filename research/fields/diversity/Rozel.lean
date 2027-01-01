import Std
-- Partition prints by which length measurements were available.
theorem width_fallback (both totalOnly partialOnly neither : Nat)
    (n : both + totalOnly + partialOnly + neither = 105)
    (t : both + totalOnly = 39) (p : both + partialOnly = 21) :
    neither = 45 + both ∧ 45 ≤ neither ∧ neither ≤ 66 := by omega

-- Widths in millimetres, inequalities scaled by ten. At 10% symmetric deviation about a common
-- width, 98 and 137 mm cannot both be accommodated.
theorem width_spread (w : Nat) (small : 9*w ≤ 980)
    (large : 1370 ≤ 11*w) : False := by omega
