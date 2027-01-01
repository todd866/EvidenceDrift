import Std

-- Three middle bars have combined height 41 pixels. Allow two pixels per
-- bar, width 12 to 16 thousandths and vertical scale 12 to 13 pixels per unit.
theorem middle_area (height width scale : Nat)
    (h : 35 ≤ height ∧ height ≤ 47) (w : 12 ≤ width ∧ width ≤ 16)
    (s : 12 ≤ scale ∧ scale ≤ 13) :
    6 * (1000 * scale) < 228 * (height * width) ∧
    228 * (height * width) < 15 * (1000 * scale) := by
  have lo := Nat.mul_le_mul h.1 w.1
  have hi := Nat.mul_le_mul h.2 w.2
  omega

-- Even a height of six pixels on those same scales corresponds to <2.
theorem last_area (height width scale : Nat)
    (h : height ≤ 6) (w : width ≤ 16) (s : 12 ≤ scale) :
    228 * (height * width) < 2 * (1000 * scale) := by
  have hi := Nat.mul_le_mul h w
  omega
