-- On the regridded, unmodified surface the modern search had 1277
-- cells of 100 pixels. Anything rounding to 54.968 percent is majority wet.
theorem modernMismatch (wet : Nat)
    (lo : 109935 * 127700 ≤ 200000 * wet)
    (hi : 200000 * wet ≤ 109937 * 127700) :
    wet = 70194 ∧ 2 * wet > 127700 := by omega
