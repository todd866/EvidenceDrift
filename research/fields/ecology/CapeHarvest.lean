-- Any nonempty blend of unchanged reference rows, weighted by copies.
-- Allow up to 20 Turbo removals in SMONE. Removing Turbo in any
-- reference only lowers its pair share. Odds = pair / remainder.
theorem harvestOdds (a b c d : Nat) (pos : 0 < a+b+c) (loss : d ≤ 20) :
    18 * 22 * (24*a + 45*b + 86*c) <
    5 * (176-d) * (26*a + 23*b + 75*c) := by
  have h : 5 * 156 * (26*a + 23*b + 75*c) ≤
      5 * (176-d) * (26*a + 23*b + 75*c) :=
    Nat.mul_le_mul_right _ (by omega)
  omega

-- At least one percentage point even if SMONE alone loses 144 g.
theorem massGap :
    100 * (148980-14400) * 36221 >
    (100 * 26050 + 36221) * (198730-14400) := by decide
