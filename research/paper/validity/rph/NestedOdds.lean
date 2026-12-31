namespace NestedOdds

-- A and B are pooled numerator and denominator on a shared positive grid.
-- Cross-product inequalities encode the outer rounding endpoints.
theorem stronger (a b c d : Int) (hb : b > 0)
    (full : 200 * (a+c) ≥ 239 * (b+d))
    (part : 200 * a ≤ 215 * b) : 200 * c > 239 * d := by omega

-- Each sum may shift by a grid unit u times the unit-scale drift.
theorem robust (a b c d x y u : Int) (hb : 24*b > 439*u)
    (full : 200 * (a+c+x) ≥ 239 * (b+d+y))
    (part : 200*a ≤ 215*b) (hx : x ≤ u) (hy : -u ≤ y) :
    200*c > 239*d := by omega

end NestedOdds
