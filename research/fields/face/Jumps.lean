import Std
namespace Jumps

-- Half-jump units. Rounding moves each of the four SDs by at most one.
theorem impossibleSD (a b c total : Nat)
    (bound : total ≤ a + b + c)
    (printed :
      (a ≤ 409 ∧ b ≤ 869 ∧ c ≤ 597 ∧ 2101 ≤ total) ∨
      (a ≤ 311 ∧ b ≤ 889 ∧ c ≤ 869 ∧ 2561 ≤ total)) :
    False := by omega

-- If all phase means and the total use the same participants.
theorem impossibleMean (a b c total : Nat) (add : total = a + b + c)
    (ha : 3897 ≤ a) (hb : 4317 ≤ b) (hc : 3529 ≤ c)
    (ht : total ≤ 11717) : False := by omega

-- Twice the rounded gains and the summed half-width bound, in half grams.
theorem swimmer (jump control margin : Nat) (hj : 281 ≤ jump)
    (hc : control ≤ 191) (hm : margin ≤ 74) :
    control + margin + 16 ≤ jump := by omega
end Jumps
