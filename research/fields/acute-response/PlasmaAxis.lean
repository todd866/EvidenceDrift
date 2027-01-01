import Std
namespace PlasmaAxis

-- AUC = (2*wins + ties)/(2*cases*controls), with half credit per tie.
-- Closed endpoints admit either tie-breaking rule at the rounding boundaries.
def Displays (digits den num : Nat) : Prop :=
  (2 * digits - 1) * den ≤ 20000 * num ∧
  20000 * num ≤ (2 * digits + 1) * den

theorem noPlasma (wins ties : Nat) :
    ¬ Displays 9032 (2*48*33) (2*wins+ties) := by
  unfold Displays
  omega

-- One compatible rank order: 108 cases beat all controls, one beats
-- 46 controls, and the remaining 11 cases beat none.
example : Displays 9032 (2*120*120) (2*(108*120+46)) := by
  simp [Displays]

-- 0.903 (three decimals) by itself does fit the plasma denominators.
example : 1805*(2*48*33) ≤ 2000*(2*1430) ∧
    2000*(2*1430) ≤ 1807*(2*48*33) := by decide
end PlasmaAxis
