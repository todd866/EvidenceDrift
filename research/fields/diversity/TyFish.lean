namespace TyFish

theorem fishOutside (cs ns : Nat)
    (row : (cs = 385 ∧ ns = 108) ∨ (cs = 336 ∧ ns = 93)) :
    225 < cs ∧ 80 < ns := by omega

-- Atomic ratios C:S, N:S are scaled by 2, C:N by 20.
-- Every mammalian row implies C:N < 3 even allowing the printed rounding.
theorem mammals (cs ns : Nat)
    (limits : (cs ≤ 1247 ∧ 445 ≤ ns) ∨ (cs ≤ 1175 ∧ 429 ≤ ns) ∨
              (cs ≤ 1279 ∧ 469 ≤ ns) ∨ (cs ≤ 1145 ∧ 417 ≤ ns)) :
    cs < 3 * ns := by omega

theorem incompatible (cs ns cn : Nat) (low : cs < 3 * ns)
    (printed : 63 ≤ cn) : 20 * cs < cn * ns := by
  have h := Nat.mul_le_mul_right ns printed
  omega

-- Nominal sulfur values scaled by 100. No nonempty weighted average
-- of land (greater than 5.45) and fish (5.45) reaches 5.10.
theorem mixing (land fish : Nat) (nonempty : 0 < land + fish) :
    510 * (land + fish) < 545 * land + 545 * fish := by omega
end TyFish
