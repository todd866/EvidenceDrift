import Std
namespace SdsClaim
-- Among 12 unpaired symptom tests, two crossed and ten did not.
-- x,y count hypothetical disability crossings in these two strata.
theorem bounds (x y : Nat) (hx : x ≤ 2) (hy : y ≤ 10) :
    7 ≤ 7 + (2-x) ∧ 7 + (2-x) ≤ 9 ∧
    1 ≤ 1+y ∧ 1+y ≤ 11 ∧
    19+x + (7+(2-x)) = 28 ∧
    19+x + (7+(2-x)) + (1+y) + (32+(10-y)) = 71 := by omega

theorem orderingCanChange :
    7 + (2-0 : Nat) > 1+0 ∧ 7 + (2-2 : Nat) < 1+10 := by decide
end SdsClaim
