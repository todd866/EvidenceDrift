import Std
namespace Carried
-- An arbitrary common multiplier on the central class. Holding its
-- combined archaeological total fixed makes it constant over allocations.
theorem cancel_weight (w x y total : Nat) (h : x + y = total) :
    w^x * w^y = w^total := by rw [← Nat.pow_add, h]

-- Least favourable central/large comparison across the two reference
-- codings and up to five extra Taforalt fragments. Denominators cleared.
theorem residual (d g r : Nat) (hd : 18 ≤ d) (hg : g ≤ 11) (hr : r ≤ 3) :
    3 * g * 49 * r * 10 < 2 * d * 107 * 13 := by
  have bound : g * r ≤ 11 * 3 := Nat.mul_le_mul hg hr
  have eq : 3 * g * 49 * r * 10 = (g * r) * (3 * 49 * 10) := by
    ac_rfl
  rw [eq]
  omega
end Carried
