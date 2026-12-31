import Std
namespace Hides

-- Count k-element subsets of ranks 1..n with sum at most b.
-- Either omit n, or use it and spend n units of the remaining budget.
def ways : Nat → Nat → Nat → Nat
  | _, 0, _ => 1
  | 0, _+1, _ => 0
  | n+1, k+1, b => ways n (k+1) b +
      if n+1 ≤ b then ways n k (b-(n+1)) else 0

example : ways 14 7 38 = 125 := by native_decide
example : ways 13 6 31 = 118 := by native_decide
example : ways 12 5 25 = 106 := by native_decide

-- The two-sided question is outside this calculation. Check the
-- change in the one-direction tail using only cross-products.
example : 125*20 < 3432 ∧ 118*20 > 1716 ∧ 106*20 > 792 := by decide
-- Micrometres. Moving each endpoint by at most 120 mm can change
-- one pair distance by 240 mm, assuming the triangle inequality.
theorem separated (near far : Int) (a : near ≤ 505000 + 240000)
    (b : 986900 - 240000 ≤ far) : near < far := by omega

end Hides
