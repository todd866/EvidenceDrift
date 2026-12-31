-- Twice the residual in hundredths allows three independent half-unit errors.
def fits (a b contrast : Int) : Prop :=
  -3 ≤ 2 * (a - b - contrast) ∧ 2 * (a - b - contrast) ≤ 3

theorem delphinus :
    fits (-604) (-457) (-148) ∧ ¬ fits (-604) (-486) (-148) ∧
    fits (-97) (-74) (-23) ∧ ¬ fits (-97) (-32) (-23) := by
  unfold fits
  decide

-- Extra improvement x (in hundredths) among the unrepresented drug arm.
theorem tipping (x : Int) :
    62 * (-869) + 51 * (-869 - x) < 113 * (-938) ↔ 153 ≤ x := by
  omega
