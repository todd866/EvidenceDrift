namespace NileSplit

-- Distances in years before present under a single split tree.
-- In any such tree, a path through Gumuz bounds the missing pair.
theorem gumuz_bound (ew eg wg r : Nat)
    (tree : ew ≤ max eg wg)
    (e : eg ≤ 16000 + r) (w : wg ≤ 21000 + r)
    (old : 55000 ≤ ew) : 34000 ≤ r := by omega

-- The Yoruba-CEU pair must be no older than the older of the two
-- comparisons via Egypt. This already forces the 9.5 ka bound.
theorem minimum_shift (yc ey ec r : Nat)
    (tree : yc ≤ max ey ec)
    (y : 75000 ≤ yc + r) (a : ey ≤ 21000 + r) (b : ec ≤ 56000 + r) :
    9500 ≤ r := by omega

end NileSplit
