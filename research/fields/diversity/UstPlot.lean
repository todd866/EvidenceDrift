-- Diploid interior errors in half-hundredths. Check the reported fraction of
-- improvement recovered even allowing independent half-unit rounding.
theorem spread_recovers_over_91_percent
    (single double spread : Nat)
    (hs : 465647 ≤ single) (hd : 375843 ≤ double)
    (hg : spread ≤ 383379) :
    91 * single + 100 * spread < 100 * single + 91 * double := by
  omega
