import Std
namespace Apprentices

-- c, g, i are scaled first derivatives at neutrality after dividing
-- by p₀(1-p₀). Increments are in thousandths. Each output is ten times
-- the next derivative. v is five times the geographic average (40/40/20).
def v (c g i : Int) := 2*c + 2*g + i

theorem recruitment (c g i : Int) :
    let x := c - 20
    let y := g + 26
    let z := i + 4
    let a := 5*x + 4*y + z
    let b := 8*x + y + z
    let d := 2*x + 7*y + z
    let f := 2*x + 2*y + 6*z
    v a a f = v b d f ∧
    v b d f - 10*v c g i = 68 + 2*(c-g) ∧
    b - d = 6*(c-g-46) ∧
    a + a + f = b + d + f := by
  dsimp [v]
  omega

-- The steady role gap in the 80% regime.
theorem gap (d : Int) (fixed : 10*d = 6*(d-46)) :
    d = -69 ∧ 68 + 2*d = -70 := by omega

-- Starting with equal roles, an 80% step creates a gap of -276/10.
-- A 50% step then resets it. Gain in (v/5) multiplied by 500.
theorem cycle : (10*68 + (10*68 - 2*276) : Int) = 808 := by decide
end Apprentices
