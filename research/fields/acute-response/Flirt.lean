import Std
namespace Flirt

-- An inclusive count of equally likely assignments gives p = k / n.
-- Rounding to .031 requires 61/2000 ≤ k/n ≤ 63/2000 (endpoints allowed).
theorem grid35 (k : Nat) : ¬ (61 * 35 ≤ 2000 * k ∧ 2000 * k ≤ 63 * 35) := by
  omega

-- Even a subset of the 35 assignments cannot work except at denominator 32.
theorem smallGrid (k n : Nat) (hn : 0 < n) (cap : n ≤ 35)
    (lo : 61 * n ≤ 2000 * k) (hi : 2000 * k ≤ 63 * n) :
    n = 32 ∧ k = 1 := by
  have h : k = 1 := by omega
  omega

end Flirt
