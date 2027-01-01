-- If two end-energy readings each differ from an estimate by at
-- most e, a separation greater than 2e preserves their order.
theorem energyOrder (a b x y e : Int)
    (lo : a - e ≤ x) (hi : y ≤ b + e) (gap : b + 2*e < a) :
    y < x := by omega
