namespace Tihama

-- Counts or area units under a land-only survey with equal sampling
-- per exposed unit. Cross-multiply to avoid rounding ratios.
theorem exposure (shore inland visibleShore visibleInland : Nat)
    (a : 20 * visibleShore ≤ shore)
    (b : 20 * visibleInland ≥ 13 * inland) :
    13 * visibleShore * inland ≤ visibleInland * shore := by
  calc
    _ = visibleShore * (13 * inland) := by ac_rfl
    _ ≤ visibleShore * (20 * visibleInland) := Nat.mul_le_mul_left _ b
    _ = visibleInland * (20 * visibleShore) := by ac_rfl
    _ ≤ visibleInland * shore := Nat.mul_le_mul_left _ a

end Tihama
