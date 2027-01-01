namespace Surdud

-- With ages in ka before present, the upper sediment must be younger.
-- If the initial component estimates are both within r of their
-- respective true ages, one needs at least 16 ka tolerance.
theorem inversion (upper lower r : Int)
    (a : 54 - r ≤ upper) (b : lower ≤ 22 + r)
    (ordered : upper ≤ lower) : 16 ≤ r := by omega

-- The two final point brackets share dates even without error.
theorem shared (t : Int) (a : 54 ≤ t) (b : t ≤ 56) :
    52 ≤ t ∧ t ≤ 56 := by omega

end Surdud
