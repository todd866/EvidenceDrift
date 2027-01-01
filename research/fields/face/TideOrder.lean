namespace TideOrder
-- Neutral exchange. Frequencies use a common unit. m is in thousandths.
-- Each next frequency is scaled by 5000 for weights 3:2.
theorem conserve (a b m : Int) :
    3 * (5000*a - 2*(m*(a-b))) + 2 * (5000*b + 3*(m*(a-b))) =
    5000 * (3*a + 2*b) := by omega

-- PEW after 320 steps. Local W frequencies bracketed in millionths.
-- Relative shore recovery of 34% versus 35% of the inland rate.
theorem crossing (a b : Nat)
    (lo : 674954 ≤ a) (hi : a ≤ 674956)
    (lo' : 410011 ≤ b) (hi' : b ≤ 410013) :
    102*a + 200*b < 302*500000 ∧
    105*a + 200*b > 305*500000 ∧
    3*a + 2*b > 5*500000 := by omega
end TideOrder
