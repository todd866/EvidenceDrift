import Std
namespace Antler

-- First and second positives are 80 and 77 of 396.
-- Expected discordance multiplied by n² has this numerator.
def expected : Nat := 80 * 319 + 316 * 77

theorem agreement : (expected - 396 * (15 + 18)) * 103 = 76 * expected := by
  decide

-- For overlap d the discordant count is 157 - 2*d.
-- No integer table with these margins puts kappa even in the closed
-- rounding band [.835,.845]. Integer form uses 1 - kappa.
theorem incompatible (d : Nat) (limit : d ≤ 77) :
    ¬ (155 * expected ≤ 1000 * 396 * (157 - 2*d) ∧
       1000 * 396 * (157 - 2*d) ≤ 165 * expected) := by
  unfold expected
  omega

-- D and M are counts of recorded events removed for a narrower endpoint.
theorem reversal (D M : Nat) (hd : D ≤ 135) (hm : M ≤ 92) :
    ((135 - D) * 238 ≤ (92 - M) * 240) ↔
    135 * 238 - 92 * 240 + 240 * M ≤ 238 * D := by
  omega

theorem minimum (D : Nat) (hd : D ≤ 135) :
    ((135 - D) * 238 ≤ 92 * 240) ↔ 43 ≤ D := by
  omega

-- a,b are event counts in the non-SSRI group in each arm.
theorem ssriBounds (a b : Nat) (ha : a ≤ 8) (hb : b ≤ 9) :
    127 * 229 - 92 * 232 ≤ (135 - a) * 229 - (92 - b) * 232 ∧
    (135 - a) * 229 - (92 - b) * 232 ≤ 135 * 229 - 83 * 232 ∧
    (92 - b) * 232 < (135 - a) * 229 := by
  omega

theorem ssriReversal (a b D : Nat) (ha : a ≤ 8) (hb : b ≤ 9) :
    (D < 34 → (92 - b) * 232 < (135 - a - D) * 229) ∧
    (51 ≤ D → (135 - a - D) * 229 ≤ (92 - b) * 232) := by
  omega
#print axioms agreement
#print axioms incompatible
#print axioms reversal
#print axioms minimum
#print axioms ssriBounds
#print axioms ssriReversal
end Antler

namespace Antler
-- The secondary definition gives 204 cases in 477. Allow the absent
-- participant to be in either group. If rates reverse, at least 102
-- of the secondary cases must be in maintenance, versus 92 originally.
theorem secondary (m : Nat) (h : m ≤ 204)
    (rev : (204 - m) * 237 ≤ m * 240) : 102 ≤ m := by omega

-- Lower bound on risk difference if all secondary cases are primary cases.
-- Use the largest discontinuation and smallest maintenance denominator.
theorem nested (m : Nat) (h : m ≤ 92) :
    112 * 237 - 92 * 240 ≤ (204 - m) * 237 - m * 240 ∧
    m * 240 < (204 - m) * 237 := by omega
#print axioms secondary
#print axioms nested
end Antler
