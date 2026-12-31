import Std
namespace PonderCost

-- Doubled last-place units, ties included. The three rounding errors
-- can sum to at most 1.5 displayed units under a common estimand.
theorem common (a b d x y : Int)
    (ha : 2*a-1 ≤ x ∧ x ≤ 2*a+1)
    (hb : 2*b-1 ≤ y ∧ y ≤ 2*b+1)
    (hd : 2*d-1 ≤ y-x ∧ y-x ≤ 2*d+1) :
    -1 ≤ b-a-d ∧ b-a-d ≤ 1 := by omega

-- Upper endpoint for r rounded to absolute .03, at most 489 observations.
-- t^2 = r^2 (n-2)/(1-r^2) is below one throughout.
theorem pearson (df : Nat) (h : df ≤ 487) :
    35^2 * df < 1000^2 - 35^2 := by omega
end PonderCost
