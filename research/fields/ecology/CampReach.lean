namespace CampReach

-- Given the observed aggregate counts, no deletion of up to 56
-- qualifying coastal edges can remove all repeated outside pairs.
theorem coastal (internal external removed : Nat)
    (sum : internal + external = 370) (inside : internal ≤ 257)
    (bound : removed ≤ 56) : 57 ≤ external - removed := by omega

-- Even granting every low-weight pair, the top 24 heavy pairs
-- cannot carry all the outside weight.
theorem forest (external heavy light removed : Nat)
    (sum : heavy + light = 8234) (low : light ≤ 1122)
    (top : external ≤ 24 → heavy ≤ 7064) (bound : removed ≤ 22) :
    3 ≤ external - removed := by omega

end CampReach
