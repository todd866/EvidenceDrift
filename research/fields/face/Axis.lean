import Std
namespace Axis

-- p in ten-thousandths. A rank k passes if p * 41 ≤ 100 * k.
theorem boundary :
    19*41 ≤ 100*13 ∧ 38*41 > 100*14 ∧ 40*41 > 100*15 ∧
    44*41 > 100*16 := by decide

theorem later (k p : Nat) (h : k ≤ 41) (hp : 110 ≤ p) :
    100*k < p*41 := by omega

-- Coordinates increase forwards. P = posterior pole, L = lateral rim,
-- A = anterior pole, U = upper rim. Signed collinear special case.
theorem anatomy (p l a u : Int) :
    u - a = (u - l) + (l - p) - (a - p) := by omega
end Axis
