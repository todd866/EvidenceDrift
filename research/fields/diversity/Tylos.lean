namespace Tylos

-- For these four observations, the late-period indicator is exactly
-- the Madinat Hamad indicator. Shift effects arbitrarily between them.
theorem confounded (base period site shift late madinat : Int)
    (same : late = madinat) :
    base + period * late + site * madinat =
    base + (period + shift) * late + (site - shift) * madinat := by
  subst madinat
  rw [Int.add_mul, Int.sub_mul]
  omega

end Tylos
