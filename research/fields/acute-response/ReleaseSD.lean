namespace ReleaseSD

-- F(1,79). Bounds in thousandths, including half a last printed unit.
-- Even the smallest F gives a partial eta squared above the reported bin.
theorem checklist (f eta : Nat) (hf : 8373415 ≤ f) (he : eta ≤ 955) :
    eta * (f + 79000) < 1000 * f := by
  apply Nat.lt_of_le_of_lt (Nat.mul_le_mul_right (f + 79000) he)
  omega

-- Scores and moments in thousandths. Given the finite sample deviation
-- bound with multiplier 25/4, the maximum and minimum cannot touch.
theorem post (x y : Nat)
    (t : 4*x ≤ 4*16885 + 25*1565)
    (c : 4*59095 ≤ 4*y + 25*3365) :
    x + 11000 < y := by omega

theorem follow (x y : Nat)
    (t : 4*x ≤ 4*9585 + 25*2625)
    (c : 4*59275 ≤ 4*y + 25*3245) :
    x + 12000 < y := by omega
end ReleaseSD
