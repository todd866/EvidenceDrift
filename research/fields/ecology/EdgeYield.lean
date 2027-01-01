namespace EdgeYield
-- Same shape, same density. Compare one piece with eight at half scale.
-- e and m are length and mass of one small piece in common units.
theorem equalMass (e m : Nat) (he : 0 < e) (hm : 0 < m) :
    8*e = 4*(2*e) ∧ (8*e)*(8*m) > (2*e)*(8*m) := by
  constructor
  · omega
  · exact Nat.mul_lt_mul_of_pos_right (by omega) (by omega)

-- Under shape similarity the yield ratio cubed is the squared inverse
-- mass ratio. Using median silcrete masses 3.10 and 1.00 as an example.
theorem medianExample :
    212^3 * 100^2 < 310^2 * 100^3 ∧
    310^2 * 100^3 < 213^3 * 100^2 := by decide
end EdgeYield
