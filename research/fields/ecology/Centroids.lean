import Std
namespace Centroids
-- Counts among 68 flakes. Both one-sided changes and source switches
-- must be charged before calling agreement at the named-region level.
theorem overlap (both lost gained neither switches : Nat)
    (n : both + lost + gained + neither = 68)
    (old : both + lost = 18) (new : both + gained = 19)
    (drop : lost = 1) (sw : switches = 3) :
    both = 17 ∧ both + neither = 65 ∧
    both - switches + neither = 62 ∧ both + lost + gained = 20 := by omega
end Centroids
