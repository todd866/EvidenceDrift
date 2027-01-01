namespace WallBrace
-- Thickness in 1/230 mm steps, area per mm width scaled by 230.
theorem equalArea : 24 * 782 = 24 * 582 + (4600 + 782 - 582) := by decide
-- Ratio of squared stress at equal energy is F²(1+p)/(C+p).
-- Bound the switch using outward enclosures in thousandths for F and C.
theorem quarter (fSquared c n : Int) (hn : 0 < n)
    (hf : 891136*n ≤ fSquared ∧ fSquared ≤ 893025*n)
    (hc : 563*n ≤ c ∧ c ≤ 564*n) :
    3 * fSquared > 1000*(c + 2000*n) ∧
    5 * fSquared < 1000*(c + 4000*n) ∧ fSquared < 1000000*n := by omega
-- Nonnegative edge reactions under a central partition, load at L/4.
theorem edge (r total : Int) (right : 0 ≤ total - 2*r) :
    2*r ≤ total := by omega
end WallBrace
