-- Suppose the only unresolved difference is one additional successful pair.
-- At most one extra marker can then match its strongest discovery region.
theorem one_extra_pair (top extra : Nat) (observed : top = 14)
    (bound : extra ≤ 1) : 2 * (top + extra) ≤ 30 := by omega

-- At least five anywhere successes can lack a strongest-region match.
theorem same_region_gap (anywhere strongest : Nat)
    (a : anywhere = 20) (s : strongest ≤ 15) :
    5 ≤ anywhere - strongest := by omega
