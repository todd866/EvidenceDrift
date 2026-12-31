import Std
namespace Bajau

-- Units of 10^-9. Conditional on the outward-rounded numerical envelope.
-- 154 is safe throughout it. 158 is too many even at its lower end.
theorem family (p k : Nat) (lo : 317264 ≤ p) (hi : p ≤ 324118) :
    (k ≤ 154 → k*p < 50000000) ∧ (158 ≤ k → 50000000 < k*p) := by
  constructor
  · intro h
    exact Nat.lt_of_le_of_lt (Nat.mul_le_mul h hi) (by decide)
  · intro h
    exact Nat.lt_of_lt_of_le (by decide : 50000000 < 158*317264) (Nat.mul_le_mul h lo)

end Bajau
