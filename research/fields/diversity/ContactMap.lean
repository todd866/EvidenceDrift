import Std

-- If two legs obey the rate cap, their endpoints obey the pair bound.
theorem pair_cap (d x y a b r : Nat)
    (triangle : d ≤ x + y) (u : x ≤ r*a) (v : y ≤ r*b) :
    d ≤ r*(a+b) := by
  rw [Nat.mul_add]
  omega

-- Years before present. Moving the common split towards the present
-- shortens the available time on each descendant branch.
theorem split_shift (s t c v : Nat) (hc : c ≤ s) (hv : v ≤ s) (h : s ≤ t) :
    (t-c)+(t-v) = (s-c)+(s-v)+2*(t-s) := by omega
