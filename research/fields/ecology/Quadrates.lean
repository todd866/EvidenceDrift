import Std
namespace Quadrates

-- Disjoint memberships for Table 20. u allows points in no interval.
theorem distinctPoints (a ad adj dj j js s u : Nat)
    (arrow : a + ad + adj = 9)
    (dart : ad + adj + dj = 7)
    (javelin : adj + dj + j + js = 7)
    (stab : js + s = 14)
    (sample : a + ad + adj + dj + j + js + s + 8 + 1 + u = 35) :
    let onlyR := a + ad + adj + dj + j
    onlyR + u = 12 ∧ 9 ≤ onlyR ∧ onlyR + js ≤ 16 ∧
    7 ≤ ad + adj + dj + js ∧
    (u = 0 → js ≤ 4 ∧ ad + adj + dj + js ≤ 11) := by
  dsimp
  omega

theorem pooled (extra : Nat) (available : extra ≤ 9) :
    200 * 326 < 10 * (6527 + extra) ∧ 10 * (6527 + extra) < 201 * 326 := by
  omega
end Quadrates
