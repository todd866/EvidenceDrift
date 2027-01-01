import Std

-- Distances in metres. Two displacements of at most 500 m in the
-- adverse directions still leave 800 m given a gap of at least 1800 m.
theorem shoreOrder (fr pt fr' pt' : Nat)
    (gap : pt + 1800 ≤ fr) (f : fr ≤ fr' + 500) (p : pt' ≤ pt + 500) :
    pt' + 800 ≤ fr' := by omega
