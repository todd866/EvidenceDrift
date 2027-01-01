-- If the sole intermediary must attend three strictly ordered meetings,
-- two distinct attendance windows cannot suffice.
theorem twoVisits (a b x y z : Nat)
    (hx : x = a ∨ x = b) (hy : y = a ∨ y = b) (hz : z = a ∨ z = b)
    (xy : x < y) (yz : y < z) : False := by
  omega
