namespace ClinicOrder

-- Two rates with a common numerator within each clinic, positive denominators.
-- x/i > y/j and x/t < y/u imply t/i > u/j.
theorem reversal (x y i j t u : Nat) (hx : 0 < x) (hi : 0 < i)
    (ht : 0 < t) (a : x*j > y*i) (b : x*u < y*t) : t*j > u*i := by
  have c := Nat.mul_lt_mul_of_pos_right b hi
  have d := Nat.mul_lt_mul_of_pos_right a ht
  apply (Nat.mul_lt_mul_left hx).mp
  calc
    x*(u*i) = x*u*i := by ac_rfl
    _ < y*t*i := c
    _ = y*i*t := by ac_rfl
    _ < x*j*t := d
    _ = x*(t*j) := by ac_rfl
end ClinicOrder
