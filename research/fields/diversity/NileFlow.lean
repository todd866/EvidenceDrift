namespace NileFlow

-- At a common denominator, a lead among types seen at all alongside
-- a deficit in the frequent tail requires a larger lead among rare types.
theorem rare_lead (en eh sn sh : Nat)
    (seen : sn + sh < en + eh) (tail : eh < sh) :
    sn + (sh - eh) < en := by omega

-- A change uniformly increasing sharing at every cutoff cannot make
-- an initially larger high-frequency tail smaller than the other panel's.
theorem tail_conflict (e s gain : Nat) (lead : s ≤ e) : ¬ e + gain < s := by omega

end NileFlow
