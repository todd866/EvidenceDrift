namespace ShoreChain

-- With 24 hosts, each singleton is counted in 23 pairs and the
-- empty set in all 276 pairs. Units can be integer probability weights.
theorem recover (z one two many : Int) :
    (z + one + two + many) - (276*z + 23*one + two)
      + 22*(24*z + one) - 253*z = many := by omega

-- At equal prior counts, histories with at least one dry site
-- contain more redraw histories if their all-lost count is lower.
theorem representation (n a b : Nat) (h : b < a) (hn : a ≤ n) :
    n - a < n - b := by omega

end ShoreChain
