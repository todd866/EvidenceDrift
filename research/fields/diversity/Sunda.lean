import Std
namespace Sunda

-- Compare fractions lost by cross multiplication.
theorem greaterIslandLoss : 63490 * 80285 < 63316 * 106491 := by decide

-- During 12–9 ka the change in Ne/area is greater on the mainland.
theorem fasterMainland :
    (32028 * 72084) * (12635 * 57259) <
    (29724 * 67824) * (25205 * 54894) := by decide

-- Even the absolute level remains higher on the islands at both endpoints.
theorem levels :
    25205 * 67824 > 12635 * 72084 ∧
    32028 * 57259 > 29724 * 54894 := by decide

-- With probabilities 4/5 and 3/5, x' - x = (10x - 12x²)/25.
-- x = n/d with n positive. Compare the scaled gain with zero.
theorem learning (n d : Nat) (hn : 0 < n) :
    n * (12*n) < n * (10*d) ↔ 6*n < 5*d := by
  rw [Nat.mul_lt_mul_left hn]
  omega
end Sunda
