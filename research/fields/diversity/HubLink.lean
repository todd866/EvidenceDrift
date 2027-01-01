namespace HubLink

-- With no clipping, a change d in basal share and a fall h in
-- western share satisfy h*(east-west) = d*(east-basal).
theorem amplification (d h gap span : Nat)
    (wide : 2*gap < span) (increase : 0 < d)
    (balance : h*gap = d*span) : 2*d < h := by
  have step := Nat.mul_lt_mul_of_pos_left wide increase
  rw [← balance, ← Nat.mul_assoc, Nat.mul_comm d 2] at step
  exact Nat.lt_of_mul_lt_mul_right step

end HubLink
