import Std

-- With only four groups closer to the second point, all change in the
-- sum of distances comes from those four. Natural units may be metres.
theorem gateway_shortening (a b : Nat) :
    a - min a b = a - b := by omega

-- A common route segment of length k to the second point makes a
-- two-point mean indistinguishable from a shifted single distance.
theorem gateway_shared_segment (a b k : Int) :
    (a + (a + k)) - (b + (b + k)) = 2 * (a - b) := by omega
