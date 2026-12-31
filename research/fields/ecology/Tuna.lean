import Std
namespace Tuna

-- The two measures order the first two Square B phases differently.
theorem reversal : 72 * 282 < 218 * 104 ∧ 26 * 89 > 41 * 53 := by decide

-- Common fraction a/d among indeterminate remains in Square C.
theorem sameRate (a d : Nat) (positive : 0 < d) :
    (30*d + 398*a)*13860 > (776*d + 11439*a)*476 := by omega

-- New family assignments from the two indeterminate pools.
theorem switch (p h : Nat) :
    (776+h)*476 > (30+p)*13860 ↔ 46424 + 13860*p < 476*h := by omega

theorem first (h : Nat) :
    (776+h)*476 > 30*13860 ↔ 98 ≤ h := by omega

end Tuna
