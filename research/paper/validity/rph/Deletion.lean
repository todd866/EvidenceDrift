namespace Deletion

-- The exposed and unexposed case cells alone contribute 1/a + 1/b
-- to conventional log odds variance. Use an outward variance bound
-- of 28277 per million, supplied separately from the printed interval.
theorem case_floor (a b : Nat) (pa : 0 < a) (_pb : 0 < b)
    (ha : a ≤ 180) (hb : b ≤ 44) :
    28277 * (a*b) < 1000000 * (a+b) := by
  have h1 := Nat.mul_le_mul_left b ha
  have h2 := Nat.mul_le_mul_left a hb
  rw [Nat.mul_comm b a] at h1
  omega

theorem incompatible (a b : Nat) (pa : 0 < a) (pb : 0 < b)
    (ha : a ≤ 180) (hb : b ≤ 44)
    (fit : 1000000 * (a+b) ≤ 28277 * (a*b)) : False :=
  Nat.not_le_of_lt (case_floor a b pa pb ha hb) fit
end Deletion
