import Std
namespace Margins

-- Four changes on the corners of a rectangle. A positive change at
-- one corner forces alternating changes to keep row and column sums.
theorem cycle (a b c d : Int) (top : a+b=0) (left : a+c=0)
    (bottom : c+d=0) : b = -a ∧ c = -a ∧ d = a ∧ b+d = 0 := by omega

-- When only one original cell was fractional, its change p
-- is the only term of uncertain sign among potential increases.
theorem moved (new p : Int) : new + max 0 p = max new (new+p) := by omega

-- An additive row-plus-column score is unchanged by that switch.
theorem score (u v x y : Int) : (u+x)+(v+y) = (u+y)+(v+x) := by omega
end Margins
