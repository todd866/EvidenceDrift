import Std
namespace Feuds

-- n is the frequent-offence group size, x and z are duel-positive
-- counts in that group and the rest. Four negatives are fixed in the rest.
theorem reversal_requires_all (n x z : Nat) (hn : 19 ≤ n) (hu : n ≤ 21)
    (hx : 13 ≤ x) (hz : z + 4 ≤ 34 - n)
    (rev : x * (34 - n) ≤ z * n) :
    z + 4 = 34 - n ∧ x ≤ 14 := by
  have cases : n = 19 ∨ n = 20 ∨ n = 21 := by omega
  rcases cases with h|h|h <;> subst n <;> simp at rev <;> omega

-- Missing joint outcomes already take their most adverse values.
-- Allow additional changes to the status of up to four whole records.
theorem regional_joint (a b editsN editsC : Nat)
    (north : 13 ≤ a + editsN) (cal : b ≤ 14 + editsC)
    (budget : editsN + editsC ≤ 4) : 55*a > 34*b := by omega

example : 55 * (13 - 5) < 34 * 14 := by decide
end Feuds
