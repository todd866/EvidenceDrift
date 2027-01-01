import Std
-- Upper envelopes let us discard a block pair. In each exchange,
-- even the best of two locations cannot beat the best of their two bounds.
theorem envelope (x y a b : Nat) (hx : x ≤ a) (hy : y ≤ b) :
    max x y ≤ max a b := by omega

-- Adding a second location with unrestricted bypass cannot reduce
-- the aggregate gross benefit. The fixed cost must be met from that gain.
theorem second (solo pair fee : Nat) (h : solo ≤ pair) :
    solo + fee < pair ↔ fee < pair - solo := by omega
