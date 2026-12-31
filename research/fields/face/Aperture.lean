import Std
namespace Aperture

-- Tenths of a millimetre. At h = 110, compare c + sqrt A with sqrt B
-- using the squared test for a positive c and 0 ≤ z ≤ 350.
def first (c z : Nat) : Bool :=
  let A := 350^2 - z^2
  let B := 470^2 - 110^2
  decide (B < A + c^2 ∨ (B - A - c^2)^2 < 4*c^2*A)

theorem switch : first 74 47 = false ∧ first 114 47 = true ∧
    first 114 77 = false := by decide

-- Errors in sums over three and four specimens in half-mm units.
theorem rounding (a b : Int) (ha : -6 ≤ a ∧ a ≤ 6) (hb : -8 ≤ b ∧ b ≤ 8) :
    let gap24 := 4*(346+a) - 3*(464+b);
    -56 ≤ gap24 ∧ gap24 ≤ 40 := by
  dsimp
  omega
end Aperture
