import Std
namespace Terrace

-- x of thirteen additional pieces assigned to the four earlier layers.
theorem reversal (x : Nat) (hx : x ≤ 13) :
    (34 + x) * 725 < (37 + (13 - x)) * 520 ↔ x ≤ 1 := by omega

-- One independent deposit per early layer under two observation models.
theorem four :
    20 * (520:Nat)^4 < 1245^4 ∧ 20 * (1040:Nat)^4 > 1765^4 := by decide
end Terrace
