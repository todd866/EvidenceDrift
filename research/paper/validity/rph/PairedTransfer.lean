namespace PairedTransfer

-- With unchanged positive event counts, RR after selection is larger iff
-- the control arm retains a greater fraction of its assigned participants.
theorem shift (a b n m u v : Nat) (ha : 0 < a) (hb : 0 < b) :
    (a*v)*(b*n) > (a*m)*(b*u) ↔ v*n > m*u := by
  have h : 0 < a*b := Nat.mul_pos ha hb
  rw [show (a*v)*(b*n) = a*b*(v*n) by ac_rfl,
      show (a*m)*(b*u) = a*b*(m*u) by ac_rfl]
  exact Nat.mul_lt_mul_left h

end PairedTransfer
