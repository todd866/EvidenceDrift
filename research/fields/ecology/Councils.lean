import Std
namespace Councils

-- An earlier function must appear whenever the later one appears.
theorem crossing (d p : Nat) (defenceOnly punishmentOnly removed : Nat)
    (dp : d ≤ p → punishmentOnly ≤ removed)
    (pd : p ≤ d → defenceOnly ≤ removed) :
    min defenceOnly punishmentOnly ≤ removed := by omega

-- Even if all unscored southern records had frequent raids.
theorem matched_gap (north south : Nat) (hn : 15 ≤ north) (hs : south ≤ 3) :
    33 ≤ north * 8 - south * 29 := by omega

end Councils
